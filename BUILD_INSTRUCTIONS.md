# Building Executable Package

This guide explains how to create an executable (.exe) file for Windows so you can use the SMTP Bulk Email Client on other devices without installing Python.

## Prerequisites

- Windows 10/11 (for building Windows EXE)
- Python 3.8 or higher installed
- Internet connection (for downloading dependencies)

## Method 1: Build on Windows (Recommended)

### Step 1: Install Dependencies

Open Command Prompt or PowerShell in the project directory and run:

```cmd
pip install -r requirements.txt
```

### Step 2: Build the EXE

Run the build script:

```cmd
build_windows.bat
```

Or manually:

```cmd
pyinstaller --clean --noconfirm build_exe.spec
```

### Step 3: Find Your EXE

After building, your executable will be in:
```
dist\SMTP_Bulk_Email_Client.exe
```

## Method 2: Build on macOS/Linux (Cross-Compilation)

To build a Windows EXE on macOS/Linux, you have these options:

### Option A: Use a Windows VM
1. Install Windows in a virtual machine (VirtualBox, VMware, etc.)
2. Follow Method 1 instructions inside the VM

### Option B: Create Portable Python Package
Instead of an EXE, create a portable package that includes Python:

```bash
# Create portable package script
./create_portable_package.sh
```

## Distribution

### What to Include

When distributing the EXE to other devices, you can include:

1. **SMTP_Bulk_Email_Client.exe** - The main executable
2. **README.md** - User instructions
3. **sample_contacts.csv** - Example file format

### First Run

When users run the EXE for the first time, it will automatically create:
- `uploads/` - Folder for CSV/Excel files
- `logs/` - Folder for email logs
- `config/` - Folder for SMTP settings (encrypted)

### System Requirements

The EXE will work on:
- Windows 10 or later
- No Python installation required
- Internet connection for sending emails

## Troubleshooting

### "Windows Defender blocked the file"
- This is normal for unsigned executables
- Click "More info" → "Run anyway"
- Or add an exception in Windows Defender

### "Missing DLL" errors
- Install Microsoft Visual C++ Redistributable:
  https://aka.ms/vs/17/release/vc_redist.x64.exe

### Large file size
- The EXE includes Python and all dependencies (~100-200MB)
- This is normal for PyInstaller executables

## Alternative: Portable Package

If EXE creation is problematic, you can create a portable package:

1. Include Python runtime
2. Include all dependencies
3. Include a launcher script
4. Users run: `python app.py`

This is easier to create but requires users to have Python installed.

## Notes

- The EXE is self-contained - no installation needed
- Settings and logs are stored in the same folder as the EXE
- The application runs on port 5000 by default
- Minimum delay between emails is enforced at 120 seconds (2 minutes)

