param(
    [ValidatePattern('^[a-z0-9][a-z0-9-]*$')]
    [string]$NetworkName = "testing-tor-repro",

    [string]$Subnet = "10.6.0.0/16"
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

function Invoke-Docker {
    param(
        [Parameter(Mandatory = $true)]
        [string[]]$Arguments
    )

    $output = & docker @Arguments

    if ($LASTEXITCODE -ne 0) {
        throw "Falha no Docker: $($Arguments -join ' ')"
    }

    return $output
}

Write-Host "=== Inicializacao da infraestrutura Tor ==="
Write-Host "Rede: $NetworkName"
Write-Host "Sub-rede: $Subnet"

# Confirmar disponibilidade do Docker
Invoke-Docker -Arguments @(
    "info", "--format", "{{.ServerVersion}}"
) | Out-Null

# Proteger a infraestrutura experimental original
if ($NetworkName -eq "testing-tor") {
    throw "A infraestrutura original esta protegida."
}

# Identificar redes existentes
$networks = @(
    Invoke-Docker -Arguments @(
        "network", "ls", "--format", "{{.Name}}"
    )
)

# Criar a rede apenas se ainda nao existir
if ($networks -notcontains $NetworkName) {

    Invoke-Docker -Arguments @(
        "network", "create",
        "--driver", "bridge",
        "--internal",
        "--subnet", $Subnet,
        $NetworkName
    ) | Out-Null

    Write-Host "[CRIADA] Rede $NetworkName"

} else {
    Write-Host "[EXISTENTE] Rede $NetworkName"
}

# Validar as propriedades da rede
$networkInfo = Invoke-Docker -Arguments @(
    "network", "inspect", $NetworkName
) | Out-String | ConvertFrom-Json

$network = @($networkInfo)[0]

$subnets = @(
    $network.IPAM.Config |
        ForEach-Object { $_.Subnet }
)

if ($network.Driver -ne "bridge" -or
    -not $network.Internal -or
    $network.EnableIPv6 -or
    $subnets.Count -ne 1 -or
    $subnets[0] -ne $Subnet) {

    throw "A rede existente possui uma configuracao incompativel."
}

Write-Host "[VALIDADA] Configuracao da rede"

# Componentes que necessitam de armazenamento persistente
$nodes = @(
    "da1",
    "da2",
    "da3",
    "guard1",
    "middle1",
    "exit1",
    "client1"
)

$existingVolumes = @(
    Invoke-Docker -Arguments @(
        "volume", "ls", "--format", "{{.Name}}"
    )
)

# Criar os volumes em falta
foreach ($node in $nodes) {

    $volumeName = "$NetworkName-$node-data"

    if ($existingVolumes -notcontains $volumeName) {

        Invoke-Docker -Arguments @(
            "volume", "create",
            "--driver", "local",
            $volumeName
        ) | Out-Null

        Write-Host "[CRIADO] Volume $volumeName"

    } else {
        Write-Host "[EXISTENTE] Volume $volumeName"
    }

    $driver = Invoke-Docker -Arguments @(
        "volume", "inspect",
        "--format", "{{.Driver}}",
        $volumeName
    )

    if ($driver -ne "local") {
        throw "Driver incompativel no volume $volumeName"
    }
}

Write-Host ""
Write-Host "Infraestrutura inicializada com sucesso."
Write-Host "Rede validada: $NetworkName"
Write-Host "Volumes validados: $($nodes.Count)"
