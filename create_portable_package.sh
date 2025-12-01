#!/bin/bash
# Create a portable package that can be distributed (includes Python runtime instructions)

echo "========================================"
echo "Creating Portable Package"
echo "========================================"
echo ""

PACKAGE_NAME="SMTP_Bulk_Email_Client_Portable"
PACKAGE_DIR="dist/${PACKAGE_NAME}"

# Create package directory
mkdir -p "${PACKAGE_DIR}"

echo "Step 1: Copying application files..."
cp app.py "${PACKAGE_DIR}/"
cp -r templates "${PACKAGE_DIR}/"
cp requirements.txt "${PACKAGE_DIR}/"
cp README.md "${PACKAGE_DIR}/"
cp sample_contacts.csv "${PACKAGE_DIR}/"
cp QUICK_START.md "${PACKAGE_DIR}/" 2>/dev/null || true

echo "Step 2: Creating startup scripts..."

# Windows batch file
cat > "${PACKAGE_DIR}/START.bat" << 'EOF'
@echo off
echo Starting SMTP Bulk Email Client...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed!
    echo.
    echo Please install Python 3.8 or higher from:
    echo https://www.python.org/downloads/
    echo.
    pause
    exit /b 1
)

REM Install dependencies if needed
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
    call venv\Scripts\activate.bat
    pip install -q -r requirements.txt
) else (
    call venv\Scripts\activate.bat
)

REM Create necessary directories
if not exist "uploads" mkdir uploads
if not exist "logs" mkdir logs
if not exist "config" mkdir config

REM Start the application
python app.py

pause
EOF

# macOS/Linux shell script
cat > "${PACKAGE_DIR}/START.sh" << 'EOF'
#!/bin/bash
echo "Starting SMTP Bulk Email Client..."
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed!"
    echo ""
    echo "Please install Python 3.8 or higher from:"
    echo "https://www.python.org/downloads/"
    exit 1
fi

# Install dependencies if needed
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    source venv/bin/activate
    pip install -q -r requirements.txt
else
    source venv/bin/activate
fi

# Create necessary directories
mkdir -p uploads logs config

# Start the application
python3 app.py
EOF

chmod +x "${PACKAGE_DIR}/START.sh"

echo "Step 3: Creating README for package..."
cat > "${PACKAGE_DIR}/PACKAGE_README.txt" << 'EOF'
SMTP Bulk Email Client - Portable Package
==========================================

QUICK START:
-----------
Windows: Double-click START.bat
macOS/Linux: Run ./START.sh in terminal

REQUIREMENTS:
------------
- Python 3.8 or higher
- Internet connection

FIRST TIME SETUP:
----------------
1. Run START.bat (Windows) or START.sh (macOS/Linux)
2. The application will install dependencies automatically
3. Open browser to http://localhost:5000

USAGE:
------
1. Import CSV/Excel file with email data
2. Configure SMTP settings
3. Compose email template
4. Start sending (minimum 120 seconds between emails)

FOLDERS CREATED:
---------------
- uploads/ - Place your CSV/Excel files here
- logs/ - Email sending logs
- config/ - SMTP settings (encrypted)

For detailed instructions, see README.md
EOF

echo ""
echo "========================================"
echo "Package Created Successfully!"
echo "========================================"
echo ""
echo "Package location: ${PACKAGE_DIR}/"
echo ""
echo "To distribute:"
echo "1. Zip the entire ${PACKAGE_NAME} folder"
echo "2. Share the zip file"
echo "3. Recipients extract and run START.bat or START.sh"
echo ""

