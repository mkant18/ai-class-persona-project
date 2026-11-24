@echo off
setlocal
cd /d "%~dp0"
python -m scripts.chamber_web --open
if errorlevel 1 pause
