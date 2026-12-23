<div align="center">
  <img src="docs/assets/luminous-prohibited.png" width="160" alt="Luminous Prohibited logo — slate void bunny">

  # Luminous Prohibited

  **Bring your legal PC copy of *euphoria* to PlayStation Portable (PSP), PPSSPP, Windows, and Linux.**

  Built on the **Luminous Series** C++/SDL2 visual novel runtime — **100% pure Python YU-RIS `YPF v474` / `YSTB` converter**, zero Mono, zero `ffmpeg`, zero copyrighted game assets included.
</div>

---

## Screenshots

| Opening Scene (*Prohibited Slate*) |
| :---: |
| ![Gameplay](docs/screenshots/gameplay-prohibited.png) |

---

## What is this?

The PC release of *euphoria* runs on **YU-RIS v474** with unencrypted `.ypf` (`YPF\0`) archives containing standard `.png` images, `.ogg` audio, and zlib-compressed `.ybn` (`YSTB`) scripts. **Luminous Prohibited** converts your local PC copy into a compact **`~1.1 GB`** PSP/PC-ready pack in **~80 seconds**:

- **453 story scenes** compiled directly from `bn.ypf` → `scripts/*.lrvn` (**`34,098` English dialogue lines**)
- **1,749 backgrounds & Event CGs** from `cg.ypf` (resized cleanly to `480×272`)
- **765 character sprites** from `cg.ypf` (transparent RGBA, bottom-aligned to `272 px`)
- **21 BGM & 211 SFX tracks** from `sn.ypf` / `se.ypf` (copied directly as standard `.ogg`; `bgm01..14` mapped to `m01..14`, `835` BGM cues)
- **9,446 voice lines** from `vo.ypf` → single fast `voice.pak` (`LRPK v1`), powering **`9,929` voiced dialogue cues**
- **Prohibited Slate** obsidian & ice-cyan aesthetic with matching **Luminous Series** `PIC1.PNG` & `ICON0.PNG`
- Full engine features: **36 save slots** (exact flag & line restoration), backlog with voice replay, auto-mode, skip mode, CG gallery & wallpaper export, soundtrack player & WAV export, control remapping, and crash logging.

## Quick Setup (GUI Installer)

Download the latest release from [GitHub Releases](https://github.com/nikita-crt/LuminousProhibited/releases):

- **Windows:** extract `LuminousProhibited-Windows-and-PSP.zip` and run **`LuminousProhibitedSetup.exe`** (`LuminousProhibited.exe` and `EBOOT.PBP` included!).
- **Linux:** download **`LuminousProhibitedSetup-x86_64.AppImage`**, mark it executable (`chmod +x LuminousProhibitedSetup-x86_64.AppImage`), and launch it. **Bundles `EBOOT.PBP` inside** and auto-installs both `data/` and `EBOOT.PBP`!
- **PSP / PPSSPP:** select your **euphoria** PC folder (containing `pac/`), click **Detect PSP** (auto-targets `PSP/GAME/LuminousProhibited`), and click **Convert & Prepare**.

## Building from Source

```bash
mkdir -p build
g++ -std=c++17 -O2 -Wall -Wextra -Isrc \
  src/main.cpp src/museum.cpp src/music_player.cpp src/pak_archive.cpp \
  src/soft_ui.cpp src/theme.cpp src/vn_engine.cpp \
  $(pkg-config --cflags --libs sdl2 SDL2_ttf SDL2_image SDL2_mixer vorbisfile vorbis ogg) \
  -lz -pthread -lm -o build/LuminousProhibited
```

### Converting Your Legal Copy (CLI)

```bash
python3 tools/build_euphoria_data.py \
  --game-dir "/path/to/Euphoria" \
  --work "/path/to/work_dir"
```

## License

MIT License (`LICENSE`). Zero copyrighted game assets are included, bundled, or uploaded.
