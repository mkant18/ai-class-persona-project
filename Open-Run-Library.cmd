@echo off
setlocal
cd /d "%~dp0"
set "RUN_LIBRARY_OUTPUT=.chamber-runtime\run-library\reader-%RANDOM%-%RANDOM%"
python -m scripts.run_library_web --output "%RUN_LIBRARY_OUTPUT%"
if errorlevel 1 exit /b 1
start "" "%CD%\%RUN_LIBRARY_OUTPUT%\index.html"
