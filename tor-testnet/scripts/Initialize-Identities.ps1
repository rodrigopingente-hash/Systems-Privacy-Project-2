param(
    [ValidateSet('testing-tor-repro')]
    [string]$NetworkName = 'testing-tor-repro',
    [ValidateSet('10.6.1')]
    [string]$AddressPrefix = '10.6.1',
    [string]$Image = 'testing-tor:latest'
)
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
function Invoke-Docker {
    param([string[]]$Arguments)
    $output = & docker @Arguments
    if ($LASTEXITCODE -ne 0) {
        throw "Falha no Docker: $($Arguments -join ' ')"
    }
    return $output
}
$root = Split-Path -Parent $PSScriptRoot
$helper = Join-Path $PSScriptRoot 'initialize-authority.sh'
if (-not (Test-Path -LiteralPath $helper -PathType Leaf)) { throw 'Script Bash inexistente.' }
Invoke-Docker -Arguments @('image','inspect',$Image) | Out-Null
$network = @(Invoke-Docker -Arguments @('network','inspect',$NetworkName) | Out-String | ConvertFrom-Json)[0]
$subnets = @($network.IPAM.Config | ForEach-Object { $_.Subnet })
if ($network.Driver -ne 'bridge' -or -not $network.Internal -or $network.EnableIPv6 -or $subnets.Count -ne 1 -or $subnets[0] -ne '10.6.0.0/16') { throw 'Rede incompativel.' }
$attached = Invoke-Docker -Arguments @('network','inspect',$NetworkName,'--format','{{len .Containers}}')
if ($attached -ne '0') { throw 'A rede de reconstrucao tem contentores ligados.' }
Invoke-Docker -Arguments @('run','--rm','--pull','never','--network','none','--mount',"type=bind,source=$helper,target=/script.sh,readonly",$Image,'bash','-n','/script.sh') | Out-Null
$nodes = @('da1','da2','da3','guard1','middle1','exit1','client1')
# Validar todos os volumes antes de escrever.
foreach ($node in $nodes) {
    $volume = "$NetworkName-$node-data"
    $driver = Invoke-Docker -Arguments @('volume','inspect','--format','{{.Driver}}',$volume)
    if ($driver -ne 'local') { throw "Volume incompativel: $volume" }
    $running = @(Invoke-Docker -Arguments @('ps','--filter',"volume=$volume",'--format','{{.Names}}'))
    if ($running.Count -gt 0) { throw "Volume em utilizacao: $volume" }
}
# Preparar permissoes dos volumes.
foreach ($node in $nodes) {
    $volume = "$NetworkName-$node-data"
    $mount = "type=volume,source=$volume,target=/var/lib/tor/.tor"
    Invoke-Docker -Arguments @('run','--rm','--pull','never','--network','none','--mount',$mount,$Image,'chown','debian-tor:debian-tor','/var/lib/tor/.tor') | Out-Null
    Invoke-Docker -Arguments @('run','--rm','--pull','never','--network','none','--mount',$mount,$Image,'chmod','700','/var/lib/tor/.tor') | Out-Null
    Write-Host "[PREPARADO] $volume"
}
$authorities = @()
# Gerar ou reutilizar as tres autoridades.
foreach ($i in 1..3) {
    $node = "da$i"
    $address = "$AddressPrefix.$(9 + $i)"
    $volume = "$NetworkName-$node-data"
    $output = @(Invoke-Docker -Arguments @('run','--rm','--pull','never','--network','none','--user','debian-tor','--mount',"type=volume,source=$volume,target=/var/lib/tor/.tor",'--mount',"type=bind,source=$helper,target=/initialize-authority.sh,readonly",$Image,'bash','/initialize-authority.sh',$node,$address))
    $output | ForEach-Object { Write-Host $_ }
    $lines = @($output | Where-Object { $_ -match '^DirAuthority ' })
    if ($lines.Count -ne 1) { throw "Declaracao DirAuthority invalida: $node" }
    $pattern = '^DirAuthority ' + $node + ' orport=9001 no-v2 v3ident=[A-Fa-f0-9]{40} ' + [regex]::Escape($address) + ':80 [A-Fa-f0-9]{40}$'
    if ($lines[0] -notmatch $pattern) { throw "Formato invalido: $node" }
    $authorities += $lines[0]
}
# Confirmar que as identidades sao distintas.
$v3idents = @($authorities | ForEach-Object { ($_ -split ' ')[4] -replace '^v3ident=', '' } | Sort-Object -Unique)
$fingerprints = @($authorities | ForEach-Object { ($_ -split ' ')[-1] } | Sort-Object -Unique)
if ($v3idents.Count -ne 3 -or $fingerprints.Count -ne 3) { throw 'Identidades duplicadas.' }
$destination = Join-Path (Join-Path $root 'generated') $NetworkName
New-Item -ItemType Directory -Force -Path $destination | Out-Null
$file = Join-Path $destination 'authorities.conf'
[System.IO.File]::WriteAllText($file, ($authorities -join [char]10) + [char]10, [System.Text.Encoding]::ASCII)
Write-Host 'Identidades inicializadas com sucesso.'
Write-Host "Autoridades validadas: $($authorities.Count)"
Write-Host "Configuracao publica: $file"
