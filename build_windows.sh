#!/bin/bash
# Build Windows EXE for SMTP Bulk Email Client (using Wine or cross-compilation)

echo "========================================"
echo "Building SMTP Bulk Email Client EXE"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    exit 1
fi

echo "Step 1: Installing/Updating dependencies..."
pip3 install -q -r requirements.txt
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    exit 1
fi

echo ""
echo "Step 2: Creating build directories..."
mkdir -p build dist

echo ""
echo "Step 3: Building EXE with PyInstaller..."
echo "Note: For Windows EXE, you need to run this on Windows or use Wine"
echo ""

# Check if we're on Windows (Cygwin/Git Bash)
if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "cygwin" ]]; then
    pyinstaller --clean --noconfirm build_exe.spec
    if [ $? -ne 0 ]; then
        echo "ERROR: PyInstaller build failed"
        exit 1
    fi
    echo ""
    echo "========================================"
    echo "Build Complete!"
    echo "========================================"
    echo ""
    echo "Your EXE file is located in: dist/SMTP_Bulk_Email_Client.exe"
else
    echo "WARNING: This script is designed for Windows."
    echo "To build Windows EXE on macOS/Linux, you need to:"
    echo "1. Use a Windows machine, OR"
    echo "2. Use Wine with Python for Windows, OR"
    echo "3. Use a Windows VM"
    echo ""
    echo "Alternatively, you can create a portable Python package instead."
fi

