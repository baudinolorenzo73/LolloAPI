@echo off
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 (
 echo Installa Python 3.11 o superiore con Python Launcher da python.org.
 pause
 exit /b 1
)
py -3 desktop\server.py
pause
