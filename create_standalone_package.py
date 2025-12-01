#!/usr/bin/env python3
"""
Create a standalone package that includes everything needed
for building the EXE on Windows
"""

import os
import shutil
import json
from datetime import datetime

PACKAGE_NAME = "Anagha_Solutions_Email_Client_Build"
SOURCE_DIR = os.path.dirname(os.path.abspath(__file__))
TARGET_DIR = os.path.join(os.path.expanduser("~"), "Desktop", PACKAGE_NAME)

def ensure_directory(path):
    """Create directory if it doesn't exist"""
    os.makedirs(path, exist_ok=True)

def copy_file(src, dst):
    """Copy a file"""
    try:
        shutil.copy2(src, dst)
        return True
    except Exception as e:
        print(f"  ⚠️  Warning: Could not copy {src}: {e}")
        return False

def copy_directory(src, dst):
    """Copy a directory"""
    try:
        if os.path.exists(dst):
            shutil.rmtree(dst)
        shutil.copytree(src, dst)
        return True
    except Exception as e:
        print(f"  ⚠️  Warning: Could not copy {src}: {e}")
        return False

def main():
    print("=" * 60)
    print("📦 Creating Standalone EXE Build Package")
    print("=" * 60)
    print()
    
    # Create target directory
    print(f"📁 Creating package directory: {TARGET_DIR}")
    ensure_directory(TARGET_DIR)
    ensure_directory(os.path.join(TARGET_DIR, "templates"))
    
    # Files to copy
    files_to_copy = [
        "app.py",
        "requirements.txt",
        "build_exe.spec",
        "build_anagha_exe.bat",
        "README.md",
        "DISTRIBUTION_README.md",
        "BUILD_INSTRUCTIONS.md",
        "sample_contacts.csv",
    ]
    
    # Directories to copy
    dirs_to_copy = [
        "templates",
    ]
    
    print("\n📋 Copying files...")
    copied_count = 0
    
    for file in files_to_copy:
        src = os.path.join(SOURCE_DIR, file)
        dst = os.path.join(TARGET_DIR, file)
        if os.path.exists(src):
            if copy_file(src, dst):
                print(f"  ✅ {file}")
                copied_count += 1
        else:
            print(f"  ⚠️  {file} (not found)")
    
    print("\n📁 Copying directories...")
    for dir_name in dirs_to_copy:
        src = os.path.join(SOURCE_DIR, dir_name)
        dst = os.path.join(TARGET_DIR, dir_name)
        if os.path.exists(src):
            if copy_directory(src, dst):
                print(f"  ✅ {dir_name}/")
                copied_count += 1
        else:
            print(f"  ⚠️  {dir_name}/ (not found)")
    
    # Create comprehensive README
    print("\n📝 Creating package documentation...")
    readme_content = f"""# Anagha Solutions Email Client - EXE Build Package

## 📦 Package Information

- **Created**: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
- **Version**: 1.0
- **Platform**: Windows 10/11

## 🚀 Quick Start

### Step 1: Requirements
- Windows 10 or 11
- Python 3.8 or higher
- Internet connection (for downloading dependencies)

### Step 2: Build the EXE

1. **Double-click**: `build_anagha_exe.bat`
2. **Wait**: 5-10 minutes for the build to complete
3. **Find EXE**: `dist\\Anagha Solutions Email Client.exe`

### Step 3: Distribute

Copy the EXE file to any Windows device. No Python installation needed!

## 📋 What's Included

- ✅ All source code
- ✅ Beautiful UI templates
- ✅ Build configuration
- ✅ Dependencies list
- ✅ Sample CSV file
- ✅ Complete documentation

## 🔧 Build Process

The build script will:
1. Check Python installation
2. Create virtual environment
3. Install all dependencies
4. Build standalone EXE with PyInstaller
5. Create executable (~100-200MB)

## ⚙️ Features

- 📧 Import CSV/Excel files
- ✏️ Add emails manually
- ⚙️ SMTP configuration
- 📝 Compose HTML email templates
- 📎 Upload attachments (PDF, Word, Images)
- 📤 Send bulk emails (120s minimum delay)
- 📊 View and export logs

## 🛠️ Troubleshooting

### Build Fails
- Ensure Python 3.8+ is installed
- Check internet connection
- Temporarily disable antivirus
- Free up disk space (need ~500MB)

### EXE Doesn't Run
- Install Visual C++ Redistributable
- Check Windows Defender (may block unsigned EXE)
- Run as Administrator if needed

### Missing Dependencies
- Run: `pip install -r requirements.txt`
- Then rebuild: `build_anagha_exe.bat`

## 📞 Support

For issues:
1. Check BUILD_INSTRUCTIONS.md
2. Review error messages
3. Verify all files are present

## 📝 Notes

- EXE is self-contained (no Python needed on target devices)
- First run creates: uploads/, logs/, config/ folders
- SMTP settings are encrypted and stored locally
- Minimum 120 seconds delay between emails (enforced)

---
**Package created**: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
"""
    
    with open(os.path.join(TARGET_DIR, "PACKAGE_README.txt"), "w", encoding="utf-8") as f:
        f.write(readme_content)
    print("  ✅ PACKAGE_README.txt")
    
    # Create version file
    version_info = {
        "version": "1.0",
        "build_date": datetime.now().isoformat(),
        "features": [
            "CSV/Excel import",
            "Manual email entry",
            "SMTP configuration",
            "HTML email templates",
            "File attachments",
            "Bulk email sending",
            "Comprehensive logging"
        ],
        "minimum_delay": "120 seconds",
        "platform": "Windows 10/11"
    }
    
    with open(os.path.join(TARGET_DIR, "VERSION.json"), "w", encoding="utf-8") as f:
        json.dump(version_info, f, indent=2)
    print("  ✅ VERSION.json")
    
    # Create quick start guide
    quick_start = """QUICK START GUIDE
==================

1. BUILD THE EXE:
   - Double-click: build_anagha_exe.bat
   - Wait 5-10 minutes
   - Find EXE in: dist\\Anagha Solutions Email Client.exe

2. USE THE EXE:
   - Copy EXE to any Windows device
   - Double-click to run
   - Open browser: http://localhost:8080

3. CONFIGURE:
   - Go to SMTP Settings tab
   - Enter your email server details
   - Test connection

4. SEND EMAILS:
   - Import CSV/Excel or add emails manually
   - Compose email template
   - Upload attachments (optional)
   - Start sending

That's it! No Python needed on target devices.
"""
    
    with open(os.path.join(TARGET_DIR, "QUICK_START.txt"), "w", encoding="utf-8") as f:
        f.write(quick_start)
    print("  ✅ QUICK_START.txt")
    
    print()
    print("=" * 60)
    print("✅ Package Created Successfully!")
    print("=" * 60)
    print()
    print(f"📦 Location: {TARGET_DIR}")
    print(f"📊 Files copied: {copied_count}")
    print()
    print("🚀 Next Steps:")
    print("   1. Transfer this folder to a Windows machine")
    print("   2. Double-click: build_anagha_exe.bat")
    print("   3. Wait for build to complete")
    print("   4. Distribute the EXE file")
    print()
    print("=" * 60)

if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()

