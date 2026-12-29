@echo off
rem usage: install.bat ["path to Portal 2"]
set "P2=D:\SteamLibrary\steamapps\common\Portal 2"
if not "%~1"=="" set "P2=%~1"
if not exist "%P2%\portal2.exe" (echo Portal 2 not found at %P2% - run: install.bat "C:\path\to\Portal 2" & pause & exit /b 1)
copy /Y "%~dp0cfg\*.cfg" "%P2%\portal2\cfg\" >nul
copy /Y "%~dp0Portal2_SplitScreen.bat" "%P2%\" >nul
echo Installed. Run Portal2_SplitScreen.bat from the Portal 2 folder.
pause
