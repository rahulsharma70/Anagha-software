# -*- mode: python ; coding: utf-8 -*-
# PyInstaller spec file for Anagha Solutions Email Client
# This creates a standalone EXE that doesn't require Python

import os
from PyInstaller.utils.hooks import collect_data_files, collect_submodules

block_cipher = None

# Collect all data files
datas = [
    ('templates', 'templates'),
]

# Collect hidden imports for all dependencies
hiddenimports = [
    # Flask and web server
    'flask',
    'flask_cors',
    'werkzeug',
    'werkzeug.serving',
    'werkzeug.utils',
    
    # Data processing
    'pandas',
    'pandas._libs.tslibs.timedeltas',
    'pandas._libs.tslibs.nattype',
    'pandas._libs.tslibs.np_datetime',
    'pandas._libs.skiplist',
    'openpyxl',
    'openpyxl.cell._writer',
    
    # Cryptography
    'cryptography',
    'cryptography.fernet',
    'cryptography.hazmat',
    'cryptography.hazmat.primitives',
    'cryptography.hazmat.backends',
    'cryptography.hazmat.backends.openssl',
    
    # Email
    'email',
    'email.mime',
    'email.mime.text',
    'email.mime.multipart',
    'email.mime.base',
    'email.encoders',
    'smtplib',
    'ssl',
    
    # Standard library
    'threading',
    'datetime',
    'json',
    'os',
    'sys',
    'socket',
    'time',
    're',
    'base64',
    'io',
    'csv',
    'urllib',
    'urllib.parse',
]

# Collect data files from packages
try:
    pandas_datas = collect_data_files('pandas')
    datas.extend(pandas_datas)
except:
    pass

try:
    openpyxl_datas = collect_data_files('openpyxl')
    datas.extend(openpyxl_datas)
except:
    pass

a = Analysis(
    ['app.py'],
    pathex=[],
    binaries=[],
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        'matplotlib',
        'numpy.distutils',
        'scipy',
        'PIL',
        'tkinter',
    ],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='Anagha Solutions Email Client',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,  # Windowed application (no console window)
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=None,
    version_file=None,
)
