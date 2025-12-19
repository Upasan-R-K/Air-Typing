@echo off
echo ========================================
echo      Air Typing Application
echo ========================================
echo.

if not exist "venv311\Scripts\activate.bat" (
    echo ERROR: Virtual environment not found!
    echo Please run setup.bat first.
    echo.
    pause
    exit /b 1
)

call venv311\Scripts\activate.bat
python air_typing.py

pause
