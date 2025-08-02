@echo off
REM Sticky Note Launcher - Silent Mode
REM This batch file starts the sticky note application without showing CMD window

REM Change to the directory where the script is located
cd /d "%~dp0"

REM Launch the sticky note application silently using pythonw (no console window)
if exist "sticky_notepad.py" (
    start /min pythonw sticky_notepad.py
) else (
    REM Fallback - show error briefly
    echo Error: sticky_notepad.py not found
    timeout /t 2 >nul
)