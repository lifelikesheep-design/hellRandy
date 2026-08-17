@echo off
REM ============================================================
REM start_bot.bat
REM Sets up the virtual environment (first run only) and starts
REM the Discord bot. Double-click this file (or a shortcut to it)
REM to run the bot.
REM ============================================================

cd /d "%~dp0"

if not exist venv (
    echo Creating virtual environment for the first time...
    python -m venv venv
    if errorlevel 1 (
        echo.
        echo ERROR: Could not create the virtual environment.
        echo Make sure Python is installed and added to PATH.
        pause
        exit /b 1
    )
)

call venv\Scripts\activate.bat

echo Installing/updating required packages...
pip install -r requirements.txt --quiet



echo.
echo Starting the bot... (press Ctrl+C in this window to stop it)
echo.
python boty.py

pause
