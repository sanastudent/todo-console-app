# Kill process using port 3001
# Usage: powershell -ExecutionPolicy Bypass -File kill-port.ps1
# Enhanced version with better error handling and fallback methods

$port = 3003

Write-Host "Searching for process on port $port..." -ForegroundColor Yellow

try {
    # Method 1: Try Get-NetTCPConnection (works on Windows 8+)
    $connection = Get-NetTCPConnection -LocalPort $port -ErrorAction SilentlyContinue

    if ($connection) {
        $processId = $connection.OwningProcess
        $processName = (Get-Process -Id $processId -ErrorAction SilentlyContinue).ProcessName

        Write-Host "Found process: $processName (PID: $processId)" -ForegroundColor Cyan
        Write-Host "Killing process..." -ForegroundColor Red

        # Try Stop-Process first
        try {
            Stop-Process -Id $processId -Force -ErrorAction Stop
            Write-Host "Successfully killed process $processId on port $port" -ForegroundColor Green
        } catch {
            Write-Host "Warning: Stop-Process failed. Trying taskkill..." -ForegroundColor Yellow

            # Fallback to taskkill
            try {
                $result = & taskkill /F /PID $processId 2>&1
                if ($LASTEXITCODE -eq 0) {
                    Write-Host "Successfully killed process $processId using taskkill" -ForegroundColor Green
                } else {
                    Write-Host "Warning: taskkill returned exit code $LASTEXITCODE" -ForegroundColor Yellow
                    Write-Host "Process might still be running or require administrator privileges" -ForegroundColor Yellow
                }
            } catch {
                Write-Host "Error: Could not kill process with taskkill: $_" -ForegroundColor Red
            }
        }

        # Wait a moment for port to be released
        Start-Sleep -Seconds 2

        # Verify port is free
        $checkConnection = Get-NetTCPConnection -LocalPort $port -ErrorAction SilentlyContinue
        if ($checkConnection) {
            Write-Host "Warning: Port $port still in use by PID $($checkConnection.OwningProcess)" -ForegroundColor Yellow
            Write-Host "You may need to run this script as Administrator" -ForegroundColor Yellow
        } else {
            Write-Host "Port $port is now free" -ForegroundColor Green
        }
    } else {
        Write-Host "No process found on port $port - port is free" -ForegroundColor Green
    }
} catch {
    # Fallback: Try using netstat if Get-NetTCPConnection fails
    Write-Host "Get-NetTCPConnection failed, trying netstat..." -ForegroundColor Yellow

    try {
        $netstatOutput = netstat -ano | Select-String ":$port.*LISTENING"

        if ($netstatOutput) {
            # Extract PID from netstat output
            $line = $netstatOutput -split '\n' | Select-Object -First 1
            $processId = ($line -split '\s+')[-1]

            if ($processId -and $processId -match '^\d+$') {
                Write-Host "Found process with PID: $processId" -ForegroundColor Cyan

                try {
                    Stop-Process -Id $processId -Force -ErrorAction Stop
                    Write-Host "Successfully killed process $processId" -ForegroundColor Green
                } catch {
                    # Try taskkill as final fallback
                    & taskkill /F /PID $processId 2>&1 | Out-Null
                    if ($LASTEXITCODE -eq 0) {
                        Write-Host "Successfully killed process $processId using taskkill" -ForegroundColor Green
                    } else {
                        Write-Host "Error: Could not kill process. Please run as Administrator" -ForegroundColor Red
                        exit 1
                    }
                }

                Start-Sleep -Seconds 1
                Write-Host "Port $port should now be free" -ForegroundColor Green
            } else {
                Write-Host "Could not extract valid PID from netstat output" -ForegroundColor Red
                exit 1
            }
        } else {
            Write-Host "No process found on port $port - port is free" -ForegroundColor Green
        }
    } catch {
        Write-Host "Error: $_" -ForegroundColor Red
        exit 1
    }
}

Write-Host ""
Write-Host "You can now run: npm run dev" -ForegroundColor Cyan
