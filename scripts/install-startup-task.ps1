#Requires -RunAsAdministrator
# Register IMW dev server to start automatically at logon

$ErrorActionPreference = "Stop"
$TaskName = "IMW Dev Sandbox Server"
$ScriptPath = "I:\IT users\Gary Ghag\Notebook\Business Intelligence & Projects\IMW Web\scripts\start-dev-server.ps1"

$action = New-ScheduledTaskAction -Execute "powershell.exe" -Argument "-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File `"$ScriptPath`""
$trigger = New-ScheduledTaskTrigger -AtLogOn
$settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable
$principal = New-ScheduledTaskPrincipal -UserId "$env:USERDOMAIN\$env:USERNAME" -LogonType Interactive -RunLevel Limited

Register-ScheduledTask -TaskName $TaskName -Action $action -Trigger $trigger -Settings $settings -Principal $principal -Force | Out-Null

Write-Host "Scheduled task '$TaskName' registered — server will start at logon." -ForegroundColor Green
