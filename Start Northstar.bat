@echo off

cd /d "%~dp0"

start "Northstar local job service" /min py -3 server.py

timeout /t 2 /nobreak >nul

start "" "http://127.0.0.1:8765/"


