# Pong

A classic two-player Pong game in Python with a retro look. All text uses a built-in 5×7 bitmap font (no external font files). Only the window icon is an external asset.

## Setup

```bash
pip install -r requirements.txt
```

## Run

```bash
python main.py
```

## Build executable (Windows)

To package the game as a single `.exe`:

```bash
pip install -r requirements.txt -r requirements-build.txt
python -m PyInstaller pong.spec
```
(Use `pyinstaller pong.spec` if the `pyinstaller` command is on your PATH.)

The executable is created in the `dist` folder as `dist\Pong.exe`. Copy it anywhere and run it; no Python or pygame install needed.

**Requirements:** `icon.ico` must be in the project folder when you run `pyinstaller pong.spec` (used for the window icon).

**Smaller builds:** The spec file excludes unused standard-library modules to keep the exe around ~11 MB. For additional reduction, install [UPX](https://upx.github.io) and add it to your PATH before building; PyInstaller will then compress the embedded binaries.

## Controls

- **Player 1 (left paddle):** W - up, S - down
- **Player 2 (right paddle):** Up arrow - up, Down arrow - down
- **Serve ball:** Space (when ball is stationary)
- **Fullscreen:** F11 (Escape to exit)
- **Resize:** Drag the window edge (window is resizable)

## License

MIT License — see [LICENSE](LICENSE) for details.
