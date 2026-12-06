# SPDX-License-Identifier: AGPL-3.0-or-later
# Run in PowerShell on the intended Windows Docker Desktop host.
param([Parameter(Mandatory=$true)][string]$Domain,
      [string]$InstallDirectory = "$HOME\vertex-messenger-server")
$ErrorActionPreference = 'Stop'
if ($Domain -notmatch '^[A-Za-z0-9][A-Za-z0-9.-]*$' -or $Domain -eq 'chat.example.com') { throw 'Enter the actual host name or IPv4 address.' }
if (Test-Path $InstallDirectory) { throw 'Install directory already exists. Refusing to overwrite an instance.' }
docker info --format '{{.OSType}}'
if ($LASTEXITCODE -ne 0) { throw 'Start Docker Desktop first.' }
$os = docker info --format '{{.OSType}}'
if ($os -ne 'linux') { throw 'Switch Docker Desktop to Linux containers.' }
docker compose version
if ($LASTEXITCODE -ne 0) { throw 'Docker Compose is required.' }
$base = 'https://github.com/fluxerapp/fluxer/releases/download/fluxer-release%402026.1205.194543/'
$hash = @{'compose.yaml'='a35fd5f83f4e7cb94e4263751756368ef6f7507dcaee5608c54a2494e8b24267';'fluxer.env'='db0d299c1a4761501b6ca7179c19be52c0f0fae9eb0959e86a458f3b6522de52'}
New-Item -ItemType Directory -Path $InstallDirectory | Out-Null
foreach ($file in $hash.Keys) {
  $dest = Join-Path $InstallDirectory $file
  Invoke-WebRequest -UseBasicParsing -Uri ($base+$file) -OutFile $dest
  if ((Get-FileHash $dest -Algorithm SHA256).Hash.ToLowerInvariant() -ne $hash[$file]) { throw "Checksum mismatch: $file" }
}
$envFile = Join-Path $InstallDirectory 'fluxer.env'
$composeFile = Join-Path $InstallDirectory 'compose.yaml'
$envText = [IO.File]::ReadAllText($envFile)
if ([regex]::Matches($envText,'(?m)^FLUXER_DOMAIN=.*$').Count -ne 1) { throw 'Unexpected environment template.' }
$envText = [regex]::Replace($envText,'(?m)^FLUXER_DOMAIN=.*$',"FLUXER_DOMAIN=$Domain")
$utf8 = New-Object System.Text.UTF8Encoding($false)
[IO.File]::WriteAllText($envFile,$envText,$utf8)
$compose = [IO.File]::ReadAllText($composeFile)
$compose = "name: vertex-messenger`n"+$compose.Replace('name: fluxer-data','name: vertex-messenger-data')
[IO.File]::WriteAllText($composeFile,$compose,$utf8)
Push-Location $InstallDirectory
try {
  docker compose config --quiet
  if ($LASTEXITCODE -ne 0) { throw 'Invalid Compose configuration.' }
  docker compose pull
  if ($LASTEXITCODE -ne 0) { throw 'Image pull failed.' }
  docker compose up -d
  if ($LASTEXITCODE -ne 0) { throw 'Container startup failed.' }
  docker compose ps
  Write-Host "After the container is healthy, run: docker compose exec fluxer fluxerd setup-token"
  Write-Host "Open https://$Domain and create your first administrator. Keep the token private."
} finally { Pop-Location }
