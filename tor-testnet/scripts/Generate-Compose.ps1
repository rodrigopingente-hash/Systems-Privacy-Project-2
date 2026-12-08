param([ValidateSet('testing-tor-repro')][string]$NetworkName = 'testing-tor-repro')
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$destination = Join-Path (Join-Path $root 'generated') $NetworkName
$nodes = [ordered]@{ da1=10; da2=11; da3=12; guard1=20; middle1=21; exit1=30; client1=60 }
$nginx = 'nginx@sha256:6a3df739b6312289e87d70947d900669c1b3087474ece5814b9c01bbf2e6dde3'
foreach ($node in $nodes.Keys) {
    if (-not (Test-Path -LiteralPath (Join-Path $destination "config/$node.torrc") -PathType Leaf)) { throw "Configuracao inexistente: $node" }
}
$lines = @('name: testing-tor-repro','services:')
foreach ($node in $nodes.Keys) {
    $ip = "10.6.1.$($nodes[$node])"
    $lines += @("  ${node}:", '    image: testing-tor:latest', "    container_name: repro-$node", '    user: debian-tor', '    command: ["tor", "-f", "/etc/tor/torrc", "--DataDirectory", "/var/lib/tor/.tor"]', '    volumes:', "      - ./config/${node}.torrc:/etc/tor/torrc:ro", "      - ${node}-data:/var/lib/tor/.tor", '    networks:', '      testing-tor-repro:', "        ipv4_address: $ip")
}
$lines += @('  webserver:', "    image: $nginx", '    container_name: repro-webserver', '    networks:', '      testing-tor-repro:', '        ipv4_address: 10.6.1.50', 'networks:', '  testing-tor-repro:', '    external: true', '    name: testing-tor-repro', 'volumes:')
foreach ($node in $nodes.Keys) {
    $lines += @("  ${node}-data:", '    external: true', "    name: $NetworkName-$node-data")
}
$file = Join-Path $destination 'compose.yaml'
[System.IO.File]::WriteAllText($file, ($lines -join [char]10) + [char]10, [System.Text.Encoding]::ASCII)
Write-Host "[GERADO] $file"
& docker compose -f $file config --quiet
if ($LASTEXITCODE -ne 0) { throw 'Configuracao Compose invalida.' }
Write-Host 'Configuracao Compose validada.'
