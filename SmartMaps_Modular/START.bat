@echo off
setlocal
cd /d "%~dp0"
title SmartMaps Launcher
where node >nul 2>nul
if errorlevel 1 (
  echo Node.js was not found. Install Node.js LTS from https://nodejs.org/ and try again.
  pause
  exit /b 1
)
where npm >nul 2>nul
if errorlevel 1 (
  echo npm was not found. Reinstall Node.js LTS with npm included.
  pause
  exit /b 1
)
if not exist node_modules (
  echo Installing dependencies. This may take a few minutes on the first run...
  call npm install
  if errorlevel 1 goto failed
)
echo Starting the SmartMaps development server...
start "SmartMaps Server" /D "%~dp0" cmd /k "npm run dev"
echo Waiting for the server at http://127.0.0.1:5173 ...
for /L %%i in (1,1,30) do (
  curl -fsS http://127.0.0.1:5173/ >nul 2>nul
  if not errorlevel 1 goto ready
  timeout /t 1 /nobreak >nul
)
echo The server did not become ready. Check the SmartMaps Server terminal window.
pause
exit /b 1
:ready
echo SmartMaps is ready. Opening the browser...
start "" http://127.0.0.1:5173/
echo Keep the SmartMaps Server window open while using the application.
echo Close that server window or press Ctrl+C there to stop the app.
pause
exit /b 0
:failed
echo Dependency installation failed. Check your internet connection and npm output.
pause
exit /b 1
