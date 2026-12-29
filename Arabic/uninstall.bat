@echo off
set "P2=D:\SteamLibrary\steamapps\common\Portal 2"
if not "%~1"=="" set "P2=%~1"
rmdir /s /q "%P2%\portal2_dlc3" && echo Arabic mod folder removed.
if exist "%P2%\update\resource\basemodui_tu_english.txt.bak_ar" (
  move /y "%P2%\update\resource\basemodui_tu_english.txt.bak_ar" "%P2%\update\resource\basemodui_tu_english.txt" >nul && echo Restored original update menu text.
)
pause
