@echo off
title Portal 2 - Split-Screen
for /f "tokens=2*" %%a in ('reg query "HKCU\Software\Valve\Steam" /v SteamExe') do set "STEAM=%%b"
echo.
echo   ===== Portal 2 - Offline Split-Screen =====
echo   [1] Co-op hub, side by side   (recommended)
echo   [2] Co-op hub, top / bottom
echo   [3] Start from calibration course
echo.
set /p c=  Choose 1-3: 
set "CFG=splitscreen"
if "%c%"=="2" set "CFG=ss_topbottom"
if "%c%"=="3" set "CFG=ss_start"
echo   Connect 2 controllers before the game starts.
start "" "%STEAM%" -applaunch 620 -novid +exec %CFG%
