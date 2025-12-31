# Port Cleanup Scripts - Fix "Port Already in Use" Error

## Problem Solved

If you see this error:
```
Error: listen EADDRINUSE: address already in use :::3001
```

These scripts will fix it instantly!

## 🚀 Quick Solutions

### Option 1: Double-click the Batch File (Easiest)
```
Double-click: kill-port.bat
```
- Opens automatically
- Kills process on port 3001
- Shows colorful status messages
- Press any key to close

### Option 2: Use npm Script (Recommended)
```bash
npm run kill-port
```
- Kills port 3001
- Clean and simple

### Option 3: Use Safe Dev Script (Auto-cleanup)
```bash
npm run dev:safe
```
- Automatically kills port 3001 first
- Then starts Next.js server
- No manual cleanup needed!

### Option 4: Manual PowerShell
```powershell
powershell -ExecutionPolicy Bypass -File kill-port.ps1
```

## 📋 Available npm Scripts

```json
{
  "kill-port": "Kill process on port 3001",
  "dev": "Start server on port 3001 (may fail if port in use)",
  "dev:safe": "Kill port 3001 then start server (RECOMMENDED)",
  "dev:open": "Kill port, start server, and open browser"
}
```

## 🔧 How It Works

The `kill-port.ps1` script:
1. Searches for any process using port 3001
2. Finds the Process ID (PID)
3. Kills that process forcefully
4. Waits 1 second for port to be released
5. Verifies port is now free
6. Shows success message

## ✅ Expected Output

When successful, you'll see:
```
Searching for process on port 3001...
Found process: node (PID: 12345)
Killing process...
Successfully killed process 12345 on port 3001
Port 3001 is now free

You can now run: npm run dev
```

If port is already free:
```
Searching for process on port 3001...
No process found on port 3001 - port is free

You can now run: npm run dev
```

## 🆘 Troubleshooting

### PowerShell Execution Policy Error
If you get an execution policy error, run:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Or use the batch file instead - it bypasses the policy automatically!

### Port Still Shows as In Use
1. Wait a few seconds for Windows to release the port
2. Run the script again
3. If problem persists, restart your terminal

### Permission Denied
- Run terminal as Administrator
- Or use the batch file with "Run as Administrator"

## 🎯 Best Practice for Hackathon

Always use:
```bash
npm run dev:safe
```

This ensures:
- ✅ Port is always clean before starting
- ✅ No manual intervention needed
- ✅ Works every time, even if you forgot to stop the previous server
- ✅ Faster development workflow

## 📝 Files Created

- `kill-port.ps1` - PowerShell script (main logic)
- `kill-port.bat` - Windows batch wrapper (double-click friendly)
- `package.json` - Updated with new npm scripts

## 🚨 Important Notes

- Only kills processes on port 3001
- Safe to run multiple times
- Won't affect other applications
- Works on Windows only (PowerShell required)

## Alternative: Use Different Port

If you prefer to use a different port instead:
```bash
# In package.json, change:
"dev": "next dev -p 3002"

# Or run directly:
next dev -p 3002
```

Then update `kill-port.ps1` line 4:
```powershell
$port = 3002
```
