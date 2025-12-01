# EXE Troubleshooting Guide

## ❌ Problem: EXE asks for requirements.txt and Python 3.8+

This means the EXE is **not truly standalone**. Here's how to fix it:

### Solution 1: Rebuild with Correct Configuration

1. **Delete old build files**:
   ```cmd
   rmdir /s /q build
   rmdir /s /q dist
   rmdir /s /q __pycache__
   del *.spec
   ```

2. **Reinstall PyInstaller**:
   ```cmd
   pip uninstall pyinstaller
   pip install pyinstaller==6.3.0
   ```

3. **Rebuild using the spec file**:
   ```cmd
   pyinstaller --clean --noconfirm build_exe.spec
   ```

### Solution 2: Check PyInstaller Configuration

The `build_exe.spec` file must include:
- ✅ All hidden imports
- ✅ All data files (templates/)
- ✅ Proper excludes
- ✅ Console=False (windowed app)

### Solution 3: Verify Dependencies

Run this to check if all dependencies are installed:
```cmd
pip list | findstr "Flask pandas openpyxl cryptography pyinstaller"
```

All should be listed. If any are missing:
```cmd
pip install -r requirements.txt
```

### Solution 4: Build with Verbose Output

To see what's missing:
```cmd
pyinstaller --clean --noconfirm --log-level=DEBUG build_exe.spec
```

Check the output for missing modules.

## ✅ Verification: Is EXE Standalone?

Test on a **clean Windows machine** (no Python installed):
1. Copy EXE to the machine
2. Double-click
3. If it runs → ✅ Standalone
4. If it asks for Python → ❌ Not standalone (rebuild needed)

## 🔧 Common Issues

### Issue: "ModuleNotFoundError"
**Cause**: Missing hidden import
**Fix**: Add to `hiddenimports` in `build_exe.spec`

### Issue: "Template not found"
**Cause**: Templates not bundled
**Fix**: Ensure `datas=[('templates', 'templates')]` in spec

### Issue: "DLL not found"
**Cause**: Missing system DLLs
**Fix**: Install Visual C++ Redistributable

### Issue: Large file size
**Normal**: 100-200MB is expected (includes Python runtime)

## 📋 Complete Rebuild Steps

```cmd
REM 1. Clean everything
rmdir /s /q build dist __pycache__
del *.spec

REM 2. Fresh virtual environment
rmdir /s /q venv
python -m venv venv
venv\Scripts\activate

REM 3. Install everything
pip install --upgrade pip
pip install -r requirements.txt

REM 4. Build
pyinstaller --clean --noconfirm build_exe.spec

REM 5. Test
dist\Anagha Solutions Email Client.exe
```

## ✅ Success Indicators

After building, the EXE should:
- ✅ Run without Python installed
- ✅ Not ask for requirements.txt
- ✅ Not ask for any dependencies
- ✅ Create folders automatically (uploads/, logs/, config/)
- ✅ Open browser automatically or show URL

If any of these fail, rebuild using the steps above.

