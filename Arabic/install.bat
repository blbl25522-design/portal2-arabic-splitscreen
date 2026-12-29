@echo off
rem usage: install.bat ["path to Portal 2"]
echo Building and installing the Arabic mod (portal2_dlc3)...
python -m pip install -q -r "%~dp0requirements.txt"
python -I "%~dp0tools\build.py" %1
pause
