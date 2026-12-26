# -*- mode: python ; coding: utf-8 -*-
"""One-folder Windows build of FeedPilot FBS.

Run from this directory (or via build_windows.bat):
    pyinstaller --noconfirm FeedPilotFBS.spec
"""
import os

from PyInstaller.utils.hooks import collect_all, collect_data_files

SPEC_DIR = os.path.abspath(SPECPATH)
# Build from a private copy so desktop_wb_fbs/ stays untouched.
ROOT = os.path.abspath(
    os.environ.get("FEEDPILOT_BUILD_ROOT")
    or os.path.join(SPEC_DIR, "_build_src")
)
ICON = os.path.join(SPEC_DIR, "FeedPilotFBS.ico")

datas = [
    (os.path.join(ROOT, "app", "assets"), os.path.join("app", "assets")),
]
binaries = []
hiddenimports = [
    "PyQt5.QtPrintSupport",
    "PyQt5.QtSerialPort",
    "PyQt5.QtWebEngineWidgets",
    "PyQt5.QtWebEngineCore",
    "PyQt5.QtWebEngine",
    "PyQt5.QtNetwork",
    "PyQt5.sip",
    "certifi",
    "tzdata",
    "backports.zoneinfo",
    "fitz",
    "pymupdf",
]

for pkg in ("pymupdf", "fitz", "certifi"):
    pkg_datas, pkg_binaries, pkg_hidden = collect_all(pkg)
    datas += pkg_datas
    binaries += pkg_binaries
    hiddenimports += pkg_hidden

datas += collect_data_files("tzdata")

a = Analysis(
    [os.path.join(ROOT, "run.py")],
    pathex=[ROOT],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=["tkinter", "matplotlib", "numpy.tests"],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=None,
    noarchive=False,
)
pyz = PYZ(a.pure, a.zipped_data, cipher=None)
exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="FeedPilot FBS",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,
    disable_windowed_traceback=False,
    icon=ICON if os.path.isfile(ICON) else None,
)
coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=False,
    upx_exclude=[],
    name="FeedPilot FBS",
)
