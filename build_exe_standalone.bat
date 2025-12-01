@echo off
REM ========================================
REM Anagha Solutions Email Client
REM STANDALONE EXE Builder (Enhanced)
REM This creates a truly standalone EXE
REM ========================================

setlocal enabledelayedexpansion

echo.
echo ========================================
echo Anagha Solutions Email Client
echo Building STANDALONE Windows Executable
echo ========================================
echo.
echo This will create an EXE that works on
echo ANY Windows device WITHOUT Python!
echo.
pause

REM ========================================
REM STEP 1: Check Python
REM ========================================
echo.
echo [STEP 1/8] Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed!
    echo.
    echo Please install Python 3.8 or higher from:
    echo https://www.python.org/downloads/
    echo.
    echo IMPORTANT: Check "Add Python to PATH" during installation
    echo.
    pause
    exit /b 1
)

for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VER=%%i
echo [OK] Python !PYTHON_VER! found
echo.

REM ========================================
REM STEP 2: Clean Previous Builds
REM ========================================
echo [STEP 2/8] Cleaning previous builds...
if exist "build" (
    echo   Removing build directory...
    rmdir /s /q build
)
if exist "dist" (
    echo   Removing dist directory...
    rmdir /s /q dist
)
if exist "__pycache__" (
    echo   Removing cache...
    rmdir /s /q __pycache__
)
echo [OK] Cleaned
echo.

REM ========================================
REM STEP 3: Create Virtual Environment
REM ========================================
echo [STEP 3/8] Setting up virtual environment...
if exist "venv" (
    echo   Removing old virtual environment...
    rmdir /s /q venv
)

echo   Creating new virtual environment...
python -m venv venv
if errorlevel 1 (
    echo [ERROR] Failed to create virtual environment
    pause
    exit /b 1
)
echo [OK] Virtual environment created
echo.

REM ========================================
REM STEP 4: Activate Virtual Environment
REM ========================================
echo [STEP 4/8] Activating virtual environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo [ERROR] Failed to activate virtual environment
    pause
    exit /b 1
)
echo [OK] Activated
echo.

REM ========================================
REM STEP 5: Upgrade Tools
REM ========================================
echo [STEP 5/8] Upgrading build tools...
python -m pip install --upgrade pip setuptools wheel --quiet
if errorlevel 1 (
    echo [WARNING] Failed to upgrade tools, continuing...
)
echo [OK] Tools upgraded
echo.

REM ========================================
REM STEP 6: Install Dependencies
REM ========================================
echo [STEP 6/8] Installing dependencies...
echo   This may take 3-5 minutes...
echo.
python -m pip install -q Flask==3.0.0
python -m pip install -q flask-cors==4.0.0
python -m pip install -q pandas==2.1.3
python -m pip install -q openpyxl==3.1.2
python -m pip install -q cryptography==41.0.7
python -m pip install -q python-dotenv==1.0.0
python -m pip install -q Werkzeug==3.0.1
python -m pip install -q pyinstaller==6.3.0

if errorlevel 1 (
    echo [ERROR] Failed to install dependencies
    echo.
    echo Try: pip install -r requirements.txt
    pause
    exit /b 1
)
echo [OK] All dependencies installed
echo.

REM ========================================
REM STEP 7: Verify Installation
REM ========================================
echo [STEP 7/8] Verifying installation...
python -c "import flask, pandas, openpyxl, cryptography, pyinstaller; print('All modules OK')" >nul 2>&1
if errorlevel 1 (
    echo [WARNING] Some modules may be missing, but continuing...
) else (
    echo [OK] All required modules verified
)
echo.

REM ========================================
REM STEP 8: Build EXE
REM ========================================
echo [STEP 8/8] Building standalone EXE...
echo.
echo ========================================
echo This will take 5-10 minutes...
echo Please be patient!
echo ========================================
echo.

pyinstaller --clean --noconfirm --log-level=WARN build_exe.spec

if errorlevel 1 (
    echo.
    echo [ERROR] Build failed!
    echo.
    echo Common solutions:
    echo 1. Check error messages above
    echo 2. Ensure all dependencies installed
    echo 3. Try: pip install --upgrade pyinstaller
    echo 4. Check disk space (need ~500MB)
    echo 5. Temporarily disable antivirus
    echo.
    pause
    exit /b 1
)

echo.
echo ========================================
echo Build Complete!
echo ========================================
echo.

REM ========================================
REM Verify EXE Created
REM ========================================
if exist "dist\Anagha Solutions Email Client.exe" (
    echo [SUCCESS] EXE file created!
    echo.
    echo Location: dist\Anagha Solutions Email Client.exe
    echo.
    
    REM Get file size
    for %%A in ("dist\Anagha Solutions Email Client.exe") do (
        set SIZE=%%~zA
        set /a SIZE_MB=!SIZE! / 1048576
        echo File size: ~!SIZE_MB! MB
    )
    echo.
    
    echo ========================================
    echo ✅ STANDALONE EXE READY!
    echo ========================================
    echo.
    echo This EXE works on ANY Windows 10/11 device
    echo WITHOUT requiring:
    echo   ❌ Python installation
    echo   ❌ requirements.txt
    echo   ❌ Any dependencies
    echo   ❌ Configuration files
    echo.
    echo Just copy the EXE and run it!
    echo.
    
) else (
    echo [ERROR] EXE file was not created
    echo.
    echo Check the error messages above
    echo Review TROUBLESHOOTING_EXE.md for help
    echo.
)

echo Press any key to exit...
pause >nul

