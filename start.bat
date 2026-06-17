@echo off
title Daily Note
cd /d "%~dp0"

echo ================================================
echo           Daily Note Assistant
echo ================================================
echo.

python --version >nul 2>&1
if errorlevel 1 (
    echo  [ERROR] Python not found.
    echo.
    echo  Please install Python 3 first:
    echo      winget install Python.Python.3.13
    echo.
    pause
    exit /b 1
)

python create_daily_note.py

for /f %%d in ('python -c "import datetime; print(datetime.date.today())"') do set TODAY=%%d
set NOTEFILE=notes\%TODAY%.txt

if exist "%NOTEFILE%" (
    echo.
    echo  Opening note file...
    start "" "%NOTEFILE%"
)

echo.
pause