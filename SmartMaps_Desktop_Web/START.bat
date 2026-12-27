@echo off
setlocal
cd /d "%~dp0"
title SmartMaps Desktop Web v2.1

where node >nul 2>nul
if errorlevel 1 (
  echo Node.js LTS was not found.
  echo Install it free from https://nodejs.org/ and run START.bat again.
  pause
  exit /b 1
)

if not exist "node_modules\vite\bin\vite.js" (
  echo Installing SmartMaps dependencies. This is normally needed only once...
  call npm install --no-audit --no-fund
  if errorlevel 1 (
    echo Dependency installation failed. Check your internet connection and retry.
    pause
    exit /b 1
  )
)

echo Starting SmartMaps local web server...
start "SmartMaps server" /D "%~dp0" cmd /k npm run dev

echo Waiting for the website to become ready...
for /L %%i in (1,1,30) do (
  powershell -NoProfile -Command "try { Invoke-WebRequest -UseBasicParsing http://127.0.0.1:5173 -TimeoutSec 2 ^| Out-Null; exit 0 } catch { exit 1 }" >nul 2>nul
  if not errorlevel 1 goto READY
  timeout /t 1 /nobreak >nul
)

echo The server did not respond yet. Check the SmartMaps server window for errors.
pause
exit /b 1

:READY
start "" http://127.0.0.1:5173
echo SmartMaps is running. Keep the server window open while using it.
exit /b 0
