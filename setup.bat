@echo off
echo ========================================
echo   Air Typing Setup with Python 3.11
echo ========================================
echo.

echo Checking for Python 3.11...
py -3.11 --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python 3.11 not found!
    echo.
    echo Please install Python 3.11 from:
    echo https://www.python.org/downloads/
    echo.
    echo Make sure to check "Add Python to PATH" during installation.
    pause
    exit /b 1
)

echo Python 3.11 found!
echo.

echo Creating virtual environment...
py -3.11 -m venv venv311

echo.
echo Activating virtual environment...
call venv311\Scripts\activate.bat

echo.
echo Installing dependencies...
python -m pip install --upgrade pip
pip install opencv-python mediapipe pyautogui numpy

echo.
echo ========================================
echo   Setup Complete!
echo ========================================
echo.
echo To run the app:
echo   1. Double-click run.bat
echo   OR
echo   2. Run: venv311\Scripts\activate
echo      Then: python air_typing.py
echo.
pause
