#!/bin/bash
# Prepare package for Windows EXE building
# This creates a complete package that can be built on Windows

echo "========================================"
echo "Preparing Anagha Solutions Email Client"
echo "for Windows EXE Building"
echo "========================================"
echo ""

PACKAGE_NAME="Anagha_Solutions_Email_Client_Build"
PACKAGE_DIR="$HOME/Desktop/${PACKAGE_NAME}"

# Create package directory on Desktop
mkdir -p "${PACKAGE_DIR}"

echo "Step 1: Copying application files..."
cp app.py "${PACKAGE_DIR}/"
cp -r templates "${PACKAGE_DIR}/"
cp requirements.txt "${PACKAGE_DIR}/"
cp build_exe.spec "${PACKAGE_DIR}/"
cp build_anagha_exe.bat "${PACKAGE_DIR}/"
cp README.md "${PACKAGE_DIR}/"
cp DISTRIBUTION_README.md "${PACKAGE_DIR}/"
cp BUILD_INSTRUCTIONS.md "${PACKAGE_DIR}/"
cp sample_contacts.csv "${PACKAGE_DIR}/"
cp QUICK_START.md "${PACKAGE_DIR}/" 2>/dev/null || true

echo "Step 2: Creating Windows build instructions..."
cat > "${PACKAGE_DIR}/BUILD_EXE_INSTRUCTIONS.txt" << 'EOF'
========================================
Anagha Solutions Email Client
Windows EXE Build Instructions
========================================

QUICK BUILD:
------------
1. Double-click: build_anagha_exe.bat
2. Wait for build to complete (5-10 minutes)
3. Find EXE in: dist\Anagha Solutions Email Client.exe

REQUIREMENTS:
-------------
- Windows 10/11
- Python 3.8 or higher installed
- Internet connection (for downloading dependencies)

BUILD PROCESS:
--------------
1. Installs all required Python packages
2. Uses PyInstaller to create standalone EXE
3. EXE includes Python runtime (no Python needed on target machines)
4. File size: ~100-200MB

DISTRIBUTION:
-------------
After building, copy the EXE file to:
- USB drive
- Network share
- Email as attachment
- Cloud storage

The EXE is self-contained and can run on any Windows 10/11 machine.

TROUBLESHOOTING:
---------------
- If build fails: Check Python is installed and in PATH
- If EXE doesn't run: Install Visual C++ Redistributable
- Windows Defender warning: Normal for unsigned executables

For detailed instructions, see BUILD_INSTRUCTIONS.md
EOF

echo "Step 3: Creating README for end users..."
cat > "${PACKAGE_DIR}/USER_README.txt" << 'EOF'
========================================
Anagha Solutions Email Client
User Guide
========================================

INSTALLATION:
------------
No installation required! Just double-click:
"Anagha Solutions Email Client.exe"

FIRST RUN:
----------
1. Double-click the EXE file
2. Wait for application to start (10-20 seconds)
3. Open your web browser
4. Go to: http://localhost:5000

SMTP SETTINGS (Pre-configured):
-------------------------------
- Server: mail.anaghasafar.com
- Port: 465 (SSL)
- Username: info@anaghasafar.com
- Password: (stored securely, encrypted)

To change settings, go to "⚙️ SMTP Settings" tab.

USAGE:
------
1. Import Data: Upload CSV/Excel file with email addresses
2. Compose Email: Create HTML template with variables like {{name}}
3. Send Emails: Start sending (minimum 120 seconds between emails)

IMPORTANT:
----------
- Minimum delay: 120 seconds (2 minutes) between emails
- This is enforced to prevent spam detection
- Cannot be reduced

FOLDERS CREATED:
---------------
The application creates these folders automatically:
- uploads/ - Place your CSV/Excel files here
- logs/ - Email sending logs
- config/ - SMTP settings (encrypted)

SUPPORT:
--------
For issues, check the logs folder for error details.
EOF

echo "Step 4: Creating version info..."
cat > "${PACKAGE_DIR}/VERSION.txt" << 'EOF'
Anagha Solutions Email Client
Version: 1.0
Build Date: 2024
Minimum Delay: 120 seconds
Platform: Windows 10/11
EOF

echo ""
echo "========================================"
echo "Package Prepared Successfully!"
echo "========================================"
echo ""
echo "Package location: ${PACKAGE_DIR}"
echo ""
echo "Next Steps:"
echo "1. Transfer this folder to a Windows machine"
echo "2. Open the folder on Windows"
echo "3. Double-click: build_anagha_exe.bat"
echo "4. Wait for build to complete"
echo "5. Find EXE in: dist\Anagha Solutions Email Client.exe"
echo ""
echo "The EXE can then be distributed to other Windows devices."
echo ""

