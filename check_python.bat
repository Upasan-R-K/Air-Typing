@echo off
echo ========================================
echo   Checking Python Installations
echo ========================================
echo.

echo Checking Python 3.14...
python --version
echo.

echo Checking Python 3.11...
py -3.11 --version 2>nul
if errorlevel 1 (
    echo Python 3.11 NOT FOUND
    echo.
    echo Please install Python 3.11 from:
    echo https://www.python.org/downloads/
    echo.
    echo Make sure to check "Add Python to PATH"
) else (
    echo Python 3.11 FOUND - Ready to go!
)

echo.
echo ========================================
pause
