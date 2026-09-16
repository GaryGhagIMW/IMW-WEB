#Requires -RunAsAdministrator
# Sets up IIS reverse proxy: http://imw666 -> http://localhost:3080
# Run once as Administrator on IMW666

$ErrorActionPreference = "Stop"
$SiteName = "IMW-Dev-Sandbox"
$HostHeader = "imw666"
$BackendPort = 3080

Write-Host "IMW Dev Sandbox — IIS Reverse Proxy Setup" -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan

# Enable ARR proxy if available
& "$env:windir\system32\inetsrv\appcmd.exe" list config -section:system.webServer/proxy 2>$null
if ($LASTEXITCODE -ne 0) {
    Write-Host "Installing URL Rewrite and ARR may be required." -ForegroundColor Yellow
    Write-Host "Alternative: use http://imw666:3080 directly (no IIS needed)." -ForegroundColor Yellow
}

$sitePath = "I:\IT users\Gary Ghag\Notebook\Business Intelligence & Projects\IMW Web\dev-site"
New-Item -ItemType Directory -Force -Path $sitePath | Out-Null

# web.config for reverse proxy
@'
<?xml version="1.0" encoding="UTF-8"?>
<configuration>
  <system.webServer>
    <rewrite>
      <rules>
        <rule name="IMW Dev Proxy" stopProcessing="true">
          <match url="(.*)" />
          <action type="Rewrite" url="http://localhost:3080/{R:1}" />
        </rule>
      </rules>
    </rewrite>
  </system.webServer>
</configuration>
'@ | Set-Content -Path (Join-Path $sitePath "web.config") -Encoding UTF8

# Create or update IIS site
& "$env:windir\system32\inetsrv\appcmd.exe" list site "$SiteName" 2>$null
if ($LASTEXITCODE -ne 0) {
    & "$env:windir\system32\inetsrv\appcmd.exe" add site /name:"$SiteName" /physicalPath:"$sitePath" /bindings:"http/*:80:$HostHeader"
    Write-Host "Created IIS site: $SiteName" -ForegroundColor Green
} else {
    & "$env:windir\system32\inetsrv\appcmd.exe" set site "$SiteName" /physicalPath:"$sitePath"
    Write-Host "Updated IIS site: $SiteName" -ForegroundColor Green
}

# Firewall
New-NetFirewallRule -DisplayName "IMW Dev Sandbox ($BackendPort)" -Direction Inbound -Protocol TCP -LocalPort $BackendPort -Action Allow -Profile Domain,Private -ErrorAction SilentlyContinue | Out-Null

Write-Host ""
Write-Host "Done. Ensure Node server is running:" -ForegroundColor Green
Write-Host "  .\scripts\start-dev-server.ps1" -ForegroundColor White
Write-Host ""
Write-Host "Then visit:" -ForegroundColor Green
Write-Host "  http://imw666" -ForegroundColor White
Write-Host "  http://imw666:3080" -ForegroundColor White
Write-Host "  http://IMW666.enrginc.com:3080" -ForegroundColor White
