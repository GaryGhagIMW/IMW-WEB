# Start IMW Dev Sandbox Server
# Run as Administrator if you need firewall rule creation

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $PSScriptRoot
$ServerDir = Join-Path $RepoRoot "server"
$Port = 3080

Write-Host ""
Write-Host "  IMW Industries — Starting Dev Sandbox" -ForegroundColor Cyan
Write-Host "  ======================================" -ForegroundColor Cyan
Write-Host ""

# Check if port is already in use
$existing = Get-NetTCPConnection -LocalPort $Port -ErrorAction SilentlyContinue
if ($existing) {
    Write-Host "  Port $Port is already in use. Server may already be running." -ForegroundColor Yellow
    Write-Host "  Visit: http://localhost:$Port" -ForegroundColor Green
    Write-Host "  Visit: http://IMW666.enrginc.com:$Port" -ForegroundColor Green
    exit 0
}

# Ensure firewall rule exists (requires admin)
$fwRule = Get-NetFirewallRule -DisplayName "IMW Dev Sandbox ($Port)" -ErrorAction SilentlyContinue
if (-not $fwRule) {
    try {
        New-NetFirewallRule -DisplayName "IMW Dev Sandbox ($Port)" `
            -Direction Inbound -Protocol TCP -LocalPort $Port `
            -Action Allow -Profile Domain,Private | Out-Null
        Write-Host "  Firewall rule created for port $Port" -ForegroundColor Green
    } catch {
        Write-Host "  Could not create firewall rule (run as Admin if needed)" -ForegroundColor Yellow
    }
}

# Install dependencies if needed
if (-not (Test-Path (Join-Path $ServerDir "node_modules"))) {
    Write-Host "  Installing server dependencies..." -ForegroundColor Yellow
    Push-Location $ServerDir
    npm install --silent
    Pop-Location
}

Write-Host "  Starting server on port $Port..." -ForegroundColor Green
Write-Host ""
Write-Host "  Local:    http://localhost:$Port" -ForegroundColor White
Write-Host "  Network:  http://IMW666.enrginc.com:$Port" -ForegroundColor White
Write-Host ""
Write-Host "  Press Ctrl+C to stop" -ForegroundColor DarkGray
Write-Host ""

Push-Location $ServerDir
node server.js
