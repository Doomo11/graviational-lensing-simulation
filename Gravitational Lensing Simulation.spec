# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['learning.py'],
    pathex=[],
    binaries=[],
    datas=[('stars.jpg', '.'), ('DejaVuSans.ttf', '.')],
    hiddenimports=['pygame_widgets'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='Gravitational Lensing Simulation',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='Gravitational Lensing Simulation',
)
app = BUNDLE(
    coll,
    name='Gravitational Lensing Simulation.app',
    icon=None,
    bundle_identifier=None,
)
