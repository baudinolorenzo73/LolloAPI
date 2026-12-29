@echo off
setlocal
set "DIR=%LOCALAPPDATA%\LolloAPI"
if not exist "%DIR%" mkdir "%DIR%"
if not exist "%DIR%\open.env" copy "%~dp0desktop\open.env.example" "%DIR%\open.env" >nul
notepad "%DIR%\open.env"
