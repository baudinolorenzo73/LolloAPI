@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 (
 echo Installa Python con Python Launcher.
 pause
 exit /b 1
)
py -3 -m venv .build-venv || goto fail
.build-venv\Scripts\python.exe -m pip install pyinstaller || goto fail
.build-venv\Scripts\python.exe -m PyInstaller --noconfirm --clean --onefile --name LolloAPI --add-data "index.html;." --add-data "app.js;." --add-data "core.js;." --add-data "studio.js;." --add-data "style.css;." --add-data "sw.js;." --add-data "manifest.webmanifest;." --add-data "assets;assets" --add-data "data;data" desktop\server.py || goto fail
echo EXE creato in dist\LolloAPI.exe
pause
exit /b 0
:fail
echo Compilazione non riuscita.
pause
exit /b 1
