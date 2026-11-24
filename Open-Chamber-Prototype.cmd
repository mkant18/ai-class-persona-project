@echo off
setlocal
cd /d "%~dp0"
python prototype/server.py --port 0 --open
