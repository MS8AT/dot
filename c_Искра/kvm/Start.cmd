@echo off
setlocal
pushd "%~dp0" || exit /b 1
python -IBX utf8 panel.py
if errorlevel 1 pause
popd
endlocal
