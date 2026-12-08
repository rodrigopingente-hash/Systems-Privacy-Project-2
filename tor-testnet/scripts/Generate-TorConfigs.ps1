param()
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$destination = Join-Path $root 'generated/testing-tor-repro'
$authorities = @(Get-Content -LiteralPath (Join-Path $destination 'authorities.conf'))
if ($authorities.Count -ne 3) { throw 'Esperadas tres autoridades.' }
for ($i = 1; $i -le 3; $i++) {
    $address = [regex]::Escape("10.6.1.$(9 + $i)")
    $pattern = '^DirAuthority da' + $i + ' orport=9001 no-v2 v3ident=[A-Fa-f0-9]{40} ' + $address + ':80 [A-Fa-f0-9]{40}$'
    if ($authorities[$i-1] -notmatch $pattern) { throw "Autoridade invalida: da$i" }
}
$authorityText = $authorities -join "`n"
$nodes = @(
    @{Name='da1'; Address='10.6.1.10'; Type='authority'},
    @{Name='da2'; Address='10.6.1.11'; Type='authority'},
    @{Name='da3'; Address='10.6.1.12'; Type='authority'},
    @{Name='guard1'; Address='10.6.1.20'; Type='relay'},
    @{Name='middle1'; Address='10.6.1.21'; Type='relay'},
    @{Name='exit1'; Address='10.6.1.30'; Type='relay'},
    @{Name='client1'; Address='10.6.1.60'; Type='client'}
)
$configDir = Join-Path $destination 'config'
New-Item -ItemType Directory -Force -Path $configDir | Out-Null
foreach ($node in $nodes) {
    $template = Join-Path (Join-Path $root 'templates') ($node.Type + '.torrc.template')
    $content = [IO.File]::ReadAllText($template)
    $content = $content.Replace("`r`n", "`n").Replace("`r", "`n")
    $exitRelay = '0'
    $exitPolicy = ''
    if ($node.Name -eq 'exit1') { $exitRelay = '1'; $exitPolicy = 'ExitPolicy accept *:*' }
    $content = $content.Replace('{{NICKNAME}}', $node.Name).Replace('{{ADDRESS}}', $node.Address).Replace('{{AUTHORITIES}}', $authorityText).Replace('{{EXIT_RELAY}}', $exitRelay).Replace('{{EXIT_POLICY}}', $exitPolicy)
    if ($content -match '\{\{[^}]+\}\}') { throw "Placeholder por resolver: $($node.Name)" }
    $file = Join-Path $configDir ($node.Name + '.torrc')
    [IO.File]::WriteAllText($file, $content.TrimEnd() + "`n", [Text.Encoding]::ASCII)
    Write-Host "[GERADO] $file"
}
Write-Host 'Sete configuracoes geradas.'
