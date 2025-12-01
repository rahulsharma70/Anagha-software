@echo off
REM ========================================
REM Anagha Solutions Email Client
REM EXE Builder for Windows
REM ========================================
echo.
echo ========================================
echo Anagha Solutions Email Client
echo Building Standalone Windows Executable
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH
    echo.
    echo Please install Python 3.8 or higher from:
    echo https://www.python.org/downloads/
    echo.
    echo Make sure to check "Add Python to PATH" during installation
    echo.
    pause
    exit /b 1
)

echo [1/5] Checking Python version...
python --version
echo.

REM Check Python version (must be 3.8+)
for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo Python version: %PYTHON_VERSION%
echo.

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    echo [2/5] Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo [ERROR] Failed to create virtual environment
        pause
        exit /b 1
    )
    echo [OK] Virtual environment created
) else (
    echo [2/5] Virtual environment already exists
)
echo.

REM Activate virtual environment
echo [3/5] Activating virtual environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo [ERROR] Failed to activate virtual environment
    pause
    exit /b 1
)
echo [OK] Virtual environment activated
echo.

REM Upgrade pip
echo [4/5] Upgrading pip...
python -m pip install --upgrade pip --quiet
echo [OK] Pip upgraded
echo.

REM Install dependencies
echo [5/5] Installing dependencies...
echo This may take a few minutes...
echo.
python -m pip install -q --upgrade setuptools wheel
python -m pip install -q -r requirements.txt
if errorlevel 1 (
    echo [ERROR] Failed to install dependencies
    echo.
    echo Please check your internet connection and try again
    pause
    exit /b 1
)
echo [OK] Dependencies installed
echo.

REM Create build directories
if not exist "build" mkdir build
if not exist "dist" mkdir dist
echo.

REM Clean previous builds
echo [6/6] Cleaning previous builds...
if exist "build\Anagha Solutions Email Client" rmdir /s /q "build\Anagha Solutions Email Client"
if exist "dist\Anagha Solutions Email Client.exe" del /q "dist\Anagha Solutions Email Client.exe"
echo [OK] Cleaned
echo.

REM Build EXE
echo ========================================
echo Building EXE with PyInstaller...
echo This will take 5-10 minutes...
echo ========================================
echo.

pyinstaller --clean --noconfirm build_exe.spec
if errorlevel 1 (
    echo.
    echo [ERROR] PyInstaller build failed
    echo.
    echo Common issues:
    echo 1. Missing dependencies - run: pip install -r requirements.txt
    echo 2. Antivirus blocking - temporarily disable antivirus
    echo 3. Insufficient disk space - free up space
    echo.
    pause
    exit /b 1
)

echo.
echo ========================================
echo Build Complete!
echo ========================================
echo.

REM Check if EXE was created
if exist "dist\Anagha Solutions Email Client.exe" (
    echo [SUCCESS] EXE file created successfully!
    echo.
    echo Location: dist\Anagha Solutions Email Client.exe
    echo.
    
    REM Get file size
    for %%A in ("dist\Anagha Solutions Email Client.exe") do set SIZE=%%~zA
    set /a SIZE_MB=%SIZE% / 1048576
    echo File size: ~%SIZE_MB% MB
    echo.
    
    echo ========================================
    echo Distribution Instructions
    echo ========================================
    echo.
    echo 1. Copy the EXE file to any Windows 10/11 device
    echo 2. Double-click to run (no installation needed)
    echo 3. The application will create these folders:
    echo    - uploads\ (for CSV/Excel files)
    echo    - logs\ (for email logs)
    echo    - config\ (for SMTP settings)
    echo.
    echo Note: First run may take 10-20 seconds to start
    echo.
) else (
    echo [ERROR] EXE file was not created
    echo Please check the error messages above
    echo.
)

echo Press any key to exit...
pause >nul
