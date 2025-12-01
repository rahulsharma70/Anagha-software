@echo off
REM Build Windows EXE for SMTP Bulk Email Client

echo ========================================
echo Building SMTP Bulk Email Client EXE
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    pause
    exit /b 1
)

echo Step 1: Installing/Updating dependencies...
pip install -q -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo Step 2: Creating build directories...
if not exist "build" mkdir build
if not exist "dist" mkdir dist

echo.
echo Step 3: Building EXE with PyInstaller...
pyinstaller --clean --noconfirm build_exe.spec
if errorlevel 1 (
    echo ERROR: PyInstaller build failed
    pause
    exit /b 1
)

echo.
echo ========================================
echo Build Complete!
echo ========================================
echo.
echo Your EXE file is located in: dist\SMTP_Bulk_Email_Client.exe
echo.
echo You can now copy this EXE to other Windows devices.
echo.
echo Note: The first time you run the EXE, it will create:
echo   - uploads\ (for CSV/Excel files)
echo   - logs\ (for email logs)
echo   - config\ (for SMTP settings)
echo.
pause

