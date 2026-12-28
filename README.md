![Wild2Recomp: an adventurer glides over green hills, next to a smiling old handheld console](docs/banner.jpg)

# Wild2Recomp

A static recompilation project that runs the **NS2 Edition** of *BOTW* on a jailbroken PS5, from your own copy of the game.

> **Status: beta.** On one PS5 I played the opening area from the start. Later parts, up to the final boss and the credits, were only tried with a completed save file. **Nobody has played it from beginning to end yet**, and there are still bugs. Only game version **1.9.0 with DLC v3** has been tested.

**[Download](https://github.com/MochiKernel/Wild2Recomp/releases)**, then follow [Install](#install). Your PS5 builds the game from your own copy, without a computer.

## No game files here

This repository contains only my own code, scripts and artwork. It does **not** contain the game, its code, its assets, keys, or a ready-to-run `eboot.bin`. Please do not ask for them.

You bring your own dump, and your own PS5 or computer builds the game from it. Everything made by the build (`/data/mochi/botw/` on the PS5; `work/`, `eboot.bin` and `image.bin` on a computer) is derived from the game: **keep it to yourself and do not upload it.**

This is an unofficial fan project. It is not affiliated with or endorsed by Nintendo or Sony.

## What it adds

- Picture output at 1440p (2560x1440)
- In-game menu (**L3 + R3**): stats, Shrine and Korok radar, notes, settings
- Options for weapon durability, stamina, rune and champion cooldowns, fog, and a 30 fps limit
- DualSense haptics, bow tension on R2, and gyro aiming
- PS5 pop-up notifications for 35 custom milestones (see [TROPHY.md](TROPHY.md)); these are not real PSN trophies
- PS5 on-screen keyboard for naming horses

Settings are saved on the console and can be changed while playing. Fog needs a game restart.

Your saves and settings are in `/data/wild2recomp/user` on the PS5. They are outside the game's folder, so updating or removing the game does not touch them. **Coming from version 0.1.0?** Copy `/data/homebrew/PPSA99300/user` to `/data/wild2recomp/user`, move your game file from `/data/perounce` to `/data/wild2recomp`, and remove the old game once your saves load. The options in the in-game menu start again from the defaults.

### The in-game menu

Captured on a PS5.

| Stats | Radar |
|---|---|
| ![Stats tab: play time, places visited, Shrines and Koroks](docs/menu-stats.jpg) | ![Radar tab: nearest Shrines and Koroks around Link](docs/menu-radar.jpg) |

| Notes | Settings |
|---|---|
| ![Notes tab: short texts about places already visited](docs/menu-notes.jpg) | ![Settings tab: durability, stamina, cooldowns, fog, FPS limit and radar](docs/menu-settings.jpg) |

## Known issues

- In a new game, the first room can show for less than a second, without its floor, before the opening scene starts
- Frame rate is not a steady 60 fps. It moves around, and heavy fights are often near 30 fps
- The camera rune does not show target names
- Sound and picture can be slightly out of sync in some memories
- Thin dark lines can appear on the ground near Link
- The online Zelda Notes service does not work; the offline menu opens instead

## Install

The PS5 builds the game itself. You don't need a computer for that, only a way to copy files to the console.

You need a jailbroken PS5 (tested on firmware 13.60 with ShadowMountPlus) and your own decrypted `.nup` dump of game version **1.9.0**. The dump must hold the game, its update and the Switch 2 Edition data in one file. The Expansion Pass (DLC) is optional.

1. Download `PPSA99330.zip` (the game's app) from the [Releases page](https://github.com/MochiKernel/Wild2Recomp/releases) and [`PPSA99436.zip`](https://github.com/MochiKernel/MochiBuilder/releases/download/v0.2.0-beta/PPSA99436.zip) (**Mochi Builder** 0.2.0 or newer).
2. Unzip both and copy the two folders to `/data/homebrew/` on the PS5.
3. Copy your `.nup` file to `/data/mochi/`. If an earlier version left it in `/data/wild2recomp/`, it can stay there.
4. Open **Mochi Builder**, choose the game with up and down on the D-pad, and press ✕. It takes about 14 minutes. Keep the app open until it is finished.
5. Close Mochi Builder and open **Wild2Recomp**.

If something is missing, the game's app says what it is. Keep the `.nup` file: the game reads its pictures, sounds and levels from it.

An update of the game's app needs a new build only when the part that is built has changed. Mochi Builder shows "Built already" if there is nothing to do.

**Coming from a version you built on a computer?** Replace the old `PPSA99330` folder with the new one. Your saves stay.

If the game does not appear on the home screen and ShadowMountPlus says "Register failed", restart the PS5, jailbreak it again and wait a minute.

## Building on a computer instead

You don't need this to play. It makes the game as one large program, as the first releases did.

On a Mac you need **Apple Silicon**, about **5 GB of free space**, and your own decrypted `.nup` dump of game version 1.9.0.

1. Download **Source code (zip)** from the [Releases page](https://github.com/MochiKernel/Wild2Recomp/releases), unzip it and open `Wild2Recomp.command`. A page opens in your browser. It runs only on your Mac and nothing is uploaded.
2. Choose your `.nup` file. The page lists anything that is missing and the command that installs it.
3. Press **Build**. The first build took about 30 minutes on my Mac; later builds reuse what has not changed and take a minute or two.
4. Press **Open folder** and follow the steps on the page to copy the result to your PS5.

If macOS will not open the file, right-click it and choose **Open**.

### Linux and Windows (experimental)

There is also an AppImage that brings every tool it needs, with the [0.1.2 release](https://github.com/MochiKernel/Wild2Recomp/releases/tag/v0.1.2-beta). It builds that version.

**This is experimental because I do not have a PC to test on.** GitHub Actions checks that the tools run on Ubuntu, Debian, Fedora, Arch and Windows, but I have not done a full game build on Linux or Windows.

**If it works for you, please [open an issue](https://github.com/MochiKernel/Wild2Recomp/issues) to confirm it.** Tell me your system, how long the build took, and whether the game starts on your PS5. If it does not work, tell me that too.

It needs a 64-bit PC, at least 4 GB of memory, about 5 GB of free space, and Linux from 2024 or later (Ubuntu 24.04, Debian 13, Fedora 40, or newer). It keeps its files in `~/Wild2Recomp-builder`.

- **Linux:** make `Wild2Recomp-x86_64.AppImage` executable and open it. If it does not start, run it with `--appimage-extract-and-run`.
- **Windows:** install WSL once with `wsl --install -d Ubuntu-24.04` in an administrator PowerShell, then restart. Put `Wild2Recomp.bat` next to the AppImage and double-click it. Keep the PC from going to sleep during the build.

If something fails, run it with `--selftest` and include the output in your bug report.

### What the Mac builder uses

The builder needs these [Homebrew](https://brew.sh) packages:

```bash
brew install llvm@18 python zstd
```

It also downloads [ps5-kit](https://github.com/Cloudiny/dkb-ps5-recomp/releases/tag/ps5-kit-v1), the source of ps5-native-tool, and a few Python packages. To use a kit you already have, put it in `~/ps5-kit` or set `PS5_KIT`.

Prefer the terminal? This does the same thing:

```bash
python3 builder/build.py /path/to/dump.nup
```

### Optional artwork

- `scripts/title_art.py` makes the home screen icon and wallpaper from two ordinary pictures.
- Put your own `icon0.png`, `pic0.dds`, `pic1.dds` or `snd0.at9` in `title-local/sce_sys/`. That folder is ignored by Git.
- `scripts/title_logo.py` replaces the banner on the title screen. [`title/art/banner.png`](title/art/banner.png) is a placeholder you can use.

## Contributing

Pull requests are very welcome, and so are issues. This is a spare-time project, so I will get to them when I can. Please be patient.

**Please test your change on a real console before you open a pull request.** You do not need to send proof such as screenshots or videos. Just say that you tested it and what you tried.

### Reporting a bug

Say what you were doing, your console and its firmware, and attach the log. The game writes it by itself. Get it over FTP from `/data/wild2recomp` on the PS5:

| File | What it holds |
|---|---|
| `log.txt` | The last time you played |
| `log.prev.txt` | The time before that. Send this one if you started the game again after a crash |
| `log.old.txt` | The earlier part of a long session, if there is one |

The log holds the firmware version, your menu settings, the name of your dump file, and what the game was doing. Never attach game files, keys, saves, or build output.

## Credits

This project stands on other people's work:

- [ps5-kit](https://github.com/Cloudiny/dkb-ps5-recomp) by Cloudiny (GPL-3.0): the ready-made kit this project builds with
- Longshot by MagicBeanDev, and its PS5 ports PS5_Longshot and PS5_Hookshot (GPL-3.0): the translator, runtime and renderer inside the kit
- [PS5_Vulkan](https://github.com/mihawk-99/PS5_Vulkan) by mihawk-99 (GPL-3.0-or-later): Vulkan on the PS5 and ps5-native-tool, plus PS5_MihawkGen
- Eden and suyu (GPL-3.0): the shader recompiler and texture decoders
- Mesa RADV, ps5-payload-sdk, PS5SX2's port of lsfg-vk, Dear ImGui, sirit, FFmpeg, dav1d, libopus, zstd and LLVM
- [zeldaret/botw](https://github.com/zeldaret/botw): reference for how the game works
- [savegame-editors](https://github.com/marcrobledo/savegame-editors) by Marc Robledo (MIT): the save editor used while testing

The kit's `NOTICE.md` lists every part and its licence.

## License

[GPL-3.0](LICENSE). This covers my code only, not the game. *The Legend of Zelda* and related names belong to Nintendo.
