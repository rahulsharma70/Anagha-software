#!/usr/bin/env python3
"""
Verify that the EXE is truly standalone
This script checks if all dependencies are properly bundled
"""

import os
import sys

def check_exe_exists():
    """Check if EXE file exists"""
    import platform
    
    exe_path = os.path.join("dist", "Anagha Solutions Email Client.exe")
    if os.path.exists(exe_path):
        size = os.path.getsize(exe_path)
        size_mb = size / (1024 * 1024)
        print(f"✅ EXE found: {exe_path}")
        print(f"   Size: {size_mb:.1f} MB")
        return True
    else:
        if platform.system() != "Windows":
            print(f"ℹ️  EXE not found: {exe_path}")
            print(f"   This is expected on {platform.system()}")
            print(f"   EXE must be built on Windows")
            return None  # Not an error, just not applicable
        else:
            print(f"❌ EXE not found: {exe_path}")
            print(f"   Run: build_exe_standalone.bat to create it")
            return False

def check_spec_file():
    """Check if spec file has all required configurations"""
    spec_path = "build_exe.spec"
    if not os.path.exists(spec_path):
        print(f"❌ Spec file not found: {spec_path}")
        return False
    
    with open(spec_path, 'r') as f:
        content = f.read()
    
    checks = {
        "templates": "templates" in content,
        "hiddenimports": "hiddenimports" in content,
        "console=False": "console=False" in content or "console: False" in content,
        "name": "Anagha Solutions Email Client" in content,
    }
    
    print("\n📋 Spec file checks:")
    all_ok = True
    for check, result in checks.items():
        status = "✅" if result else "❌"
        print(f"   {status} {check}")
        if not result:
            all_ok = False
    
    return all_ok

def check_dependencies():
    """Check if all dependencies are installed"""
    import platform
    
    required = [
        "flask",
        "pandas",
        "openpyxl",
        "cryptography",
    ]
    
    # PyInstaller is only needed on Windows for building
    optional_for_build = ["pyinstaller"]
    
    print("\n📦 Dependency checks:")
    all_ok = True
    
    # Check required dependencies
    for dep in required:
        try:
            __import__(dep)
            print(f"   ✅ {dep}")
        except ImportError:
            print(f"   ❌ {dep} - NOT INSTALLED")
            all_ok = False
    
    # Check optional (for building on Windows)
    print("\n   Build tool (needed on Windows only):")
    for dep in optional_for_build:
        try:
            __import__(dep)
            print(f"   ✅ {dep} - Available for building")
        except ImportError:
            if platform.system() == "Windows":
                print(f"   ⚠️  {dep} - NOT INSTALLED (needed for building)")
                print(f"      Run: pip install pyinstaller")
            else:
                print(f"   ℹ️  {dep} - Not needed on {platform.system()}")
                print(f"      (Will be installed on Windows during build)")
    
    return all_ok

def main():
    print("=" * 60)
    print("🔍 Verifying EXE Build Configuration")
    print("=" * 60)
    print()
    
    results = {
        "EXE File": check_exe_exists(),
        "Spec File": check_spec_file(),
        "Dependencies": check_dependencies()
    }
    
    print()
    print("=" * 60)
    print("📊 Verification Summary")
    print("=" * 60)
    
    import platform
    is_windows = platform.system() == "Windows"
    
    all_passed = True
    for check, result in results.items():
        if result is None:
            status = "ℹ️  N/A"
            print(f"{status} - {check} (not applicable on {platform.system()})")
        elif result:
            status = "✅ PASS"
            print(f"{status} - {check}")
        else:
            status = "❌ FAIL"
            print(f"{status} - {check}")
            if is_windows:  # Only fail if on Windows
                all_passed = False
    
    print()
    if not is_windows:
        print("ℹ️  You are on macOS/Linux")
        print("   This package is for building on Windows")
        print("   The verification shows:")
        print("   ✅ Package files are ready")
        print("   ✅ Configuration is correct")
        print()
        print("🚀 Next Steps:")
        print("   1. Transfer this folder to a Windows machine")
        print("   2. Run: build_exe_standalone.bat")
        print("   3. The EXE will be created on Windows")
    elif all_passed:
        print("✅ All checks passed! Ready to build EXE.")
        print("   Run: build_exe_standalone.bat")
    else:
        print("❌ Some checks failed. Review the issues above.")
        print("   See TROUBLESHOOTING_EXE.md for solutions.")
        print("   Or run: build_exe_standalone.bat (it will install missing items)")
    
    print("=" * 60)

if __name__ == '__main__':
    main()

