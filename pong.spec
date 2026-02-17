# PyInstaller spec for Pong
# Build: python -m PyInstaller pong.spec
# For smaller exe: install UPX (https://upx.github.io) and ensure it's on PATH.

block_cipher = None

# Exclude stdlib modules not needed by pygame/pong (reduces bundle size)
EXCLUDES = [
    'tkinter', '_tkinter',
    'unittest', 'test', 'tests', 'doctest', 'pydoc', 'pydoc_data', 'lib2to3',
    'email', 'html', 'http', 'xml', 'xmlrpc',
    'setuptools', 'pip', 'ensurepip', 'venv', 'idlelib', 'distutils',
    'multiprocessing', 'concurrent',
    'sqlite3', 'argparse', 'asyncio',
    'smtpd', 'telnetlib', 'webbrowser', 'ftplib', 'imaplib', 'nntplib', 'poplib', 'smtplib',
    'gettext', 'getpass', 'pdb', 'cProfile', 'profile', 'tabnanny',
    'difflib', 'fileinput', 'symtable',
    'tabulate', 'calendar', 'wave', 'chunk', 'colorsys', 'mimetypes',
    'pickletools', 'quopri', 'uu', 'xdrlib', 'base64', 'binascii', 'secrets', 'hmac', 'hashlib',
    'csv', 'configparser', 'json', 'logging', 'tracemalloc',
    'wsgiref', 'urllib', 'socketserver', 'ssl', 'ipaddress', 'plistlib', 'msilib',
    'curses',
]

a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=[],
    datas=[],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=EXCLUDES,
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
    name='Pong',
    debug=False,
    bootloader_ignore_signals=False,
    strip=True,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,  # No console window for a game
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon='icon.ico',
)
