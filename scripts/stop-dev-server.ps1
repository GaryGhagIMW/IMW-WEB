$Port = 3080
$connections = Get-NetTCPConnection -LocalPort $Port -ErrorAction SilentlyContinue
if ($connections) {
    $connections | ForEach-Object {
        $proc = Get-Process -Id $_.OwningProcess -ErrorAction SilentlyContinue
        if ($proc -and $proc.ProcessName -eq "node") {
            Stop-Process -Id $proc.Id -Force
            Write-Host "Stopped IMW dev server (PID $($proc.Id))" -ForegroundColor Green
        }
    }
} else {
    Write-Host "No server running on port $Port" -ForegroundColor Yellow
}
