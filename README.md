# Quantum Redshift

*Quantum Redshift* is an Xbox racing game. This project turns your own
copy of the Xbox disc into a game that runs on Windows, a Mac or a Steam
Deck. No emulator, and no disc in a drive once it is built.

![A craft on the grid of Brackenstowe Vale before the race, on a Mac](docs/images/hero.png)

<!-- xbr:readme:download -->
> [!TIP]
> **Get the builder:** download the wizard for your computer from the
> [latest release](https://github.com/apexJCL/quantum-redshift-recomp/releases/latest),
> point it at your own disc image, and it builds and installs the game for you.
>
> | Your computer | Download |
> |---|---|
> | Windows 10 or 11 (x86-64) | `qrs-wizard-<version>-windows-x64.zip` |
> | Mac (Apple silicon) | `qrs-wizard-<version>-macos-arm64.zip` |
> | Steam Deck or Linux PC | `qrs-wizard-<version>-linux-x64.tar.gz` |
<!-- /xbr:readme:download -->

> [!NOTE]
> **On a Mac** the game runs natively with Metal, built from source
> ([below](#on-a-mac)); there is no packaged Mac app yet.
> The Mac wizard builds the Windows and Steam Deck bundles for another
> computer.

**No game is included.** You need your own copy of Quantum Redshift; everything the
builder makes from it stays on your machines.

<!-- xbr:readme:release -->
> [!IMPORTANT]
> **Supported game version.** This port is built for one release of
> Quantum Redshift only:
>
> | | |
> |---|---|
> | Title | Quantum Redshift |
> | Title ID | `0x4D530015` |
> | Region | NTSC-U |
> | Version | 4 |
> | `default.xbe` sha256 | `a007c5a4a9aacbb586f46c881dd89e5290edc28ec84bc34f53b024602676f879` |
>
> `./qrs fingerprint /path/to/your/disc.iso` checks your copy. Another
> region or version is **not supported**: it warns "another release", and
> the game may crash or misbehave. A modded copy warns too.
<!-- /xbr:readme:release -->

## How the builder works

<!-- xbr:readme:wizard -->
- Checks your computer and fetches the build tools it needs, each download
  checked against a known checksum. It sends nothing of yours.
- Checks your disc image or game folder, and says before building when it
  is another release or a modded copy.
- Builds an installer for this computer, or for another one: a Windows
  setup program or a Steam Deck bundle that adds the game to Steam.
- Lets you pick the basic options before building:
  - Render scale
  - Start fullscreen
- Makes small updates for a device that already has a build, and reuses
  most of the work when you build again.
<!-- /xbr:readme:wizard -->

On a Mac the wizard builds the Windows and Steam Deck bundles; the Mac
game itself is built from source ([below](#on-a-mac)). The native Linux
build is not in the wizard yet: make it by hand with
`./qrs package linux`.

### By hand

The wizard runs the same commands you can run yourself. In a clone of
this repository, one command checks your disc, fetches the build tools
(each download checked against a known checksum), turns the game into a
native program and wraps it in a bundle for this computer:

```sh
./qrs /path/to/your/disc.iso
```

Step by step: [docs/playing.md](docs/playing.md#build-the-game).

### On a Mac

On an Apple silicon Mac the game builds from source and runs as a native
program with Metal. It needs Apple's Command Line Tools (clang, git and
Python) and four [Homebrew](https://brew.sh) packages the game links or
finds at build time, once:

```sh
xcode-select --install
brew install sdl3 openssl libepoxy pkgconf
```

Then, in a clone of this repository:

```sh
./qrs import /path/to/your/disc.iso
./qrs setup        # the build tools, once
./qrs all          # lifts the game and builds build/qrs_recomp
./build/qrs_recomp # run it from this folder
```

It reads its settings from `config/config.toml` in this folder. There is
no packaged Mac app (`.dmg`) yet.

## Status

**Early days, but it races.** The intro movies, the title and the menus
run, and a race laps at 60 frames a second on a Mac. Sound and the
full game are not checked yet.

| You play on | Graphics | State |
|---|---|---|
| Windows 10 or 11 | Direct3D 11 | Reaches a race. |
| Steam Deck, Linux (Proton) | Direct3D 11 (DXVK) | Not checked yet. |
| Steam Deck, Linux (native, testing) | Direct3D 11 (DXVK-native, Vulkan) | Builds with `qrs package linux`; boots to the title and the attract movie, but presents about twice as often as the Proton build (being checked). Shader presets work as on Windows, except that in Steam's Game Mode they draw at the game's 640x480 and gamescope scales the result, so CRT presets show moiré there; `RECOMP_PRESENT_SURFACE=window` in `config/launch.env` draws them at the window's size instead. The keyboard is off by default, as on Windows; `RECOMP_KEYBOARD=1` in `config/launch.env` turns it on. Not in the wizard yet. |
| Mac (Apple silicon) | Metal | Races at 60 frames a second; built from source ([On a Mac](#on-a-mac)), no packaged app yet. |

Top known issues (all of them: [docs/playing.md](docs/playing.md#known-issues)):

- Sound is not checked yet.
- At 16:9 the menus' 2D panel stays at the 4:3 edges, and the ticker on its
  right is cut there; races widen.
- The Mac build comes from source: there is no packaged Mac app yet.

## Showcase

![Racing past the Zone A sign on the second track, on a Mac](docs/images/race-zone-a.png)

![Into the caution-striped tunnel on the same lap](docs/images/race-caution.png)

### The in-game menu

F10 on the keyboard (Guide+A, or Back+L3 held on a pad) opens a menu over
the game while it keeps running. Its pages: Render (scale, aspect,
filtering), Shaders, Audio (volume), Mods, Stats, Controls, Saves and
Files. Most settings apply at once; Save keeps what you changed.

![The in-game menu's Render page over a race](docs/images/menu.png)

### Mods and enhancements

Every mod is off, or at the Xbox's setting, unless the table says
otherwise. Open the in-game menu, go to the page in the table and change
the option; most apply at once, and Save keeps them for the next start.

| Mod | Menu page | What it does | Default |
|---|---|---|---|
| **Render scale** | Render | Draws the 3D at 1 to 4 times the Xbox's 640x480: sharper, slower. | 1 |
| **Aspect ratio** | Render | Widescreen: 16:9, 16:10 or 21:9 show more at the sides instead of stretching the picture (from the next start). | 4:3 |
| **Anisotropic filtering** | Render | Sharper ground and walls seen at a slant: 2, 4, 8 or 16. | 0 |
| **Overscan crop** | Render | Crops the border an old TV hid, and zooms the rest (4:3 only). | 0 |
| **2D on guest grid** | Render | Keeps 2D art on the Xbox's pixel grid at render scale 2 and up, so tiled menus and HUD show no seams. | off |
| **Scaling filter** | Render | How the picture is stretched to the window: nearest is crisp, linear smooth, integer whole multiples only. | nearest |
| **Profile** | Shaders | A shader over the picture: crt-lottes, crt-lottes-fast or crt-hyllian for an old TV's look, fsr to upscale. | Off |

#### Render scale

The Xbox drew every game at 640x480. Render scale 3 draws the 3D at
1920x1440; Render > Render scale changes it while you play.

![A detail of the track at render scale 1, as on the Xbox, and at render scale 3: the ships and the stands lose their stair-stepped edges at 3](docs/images/pair-scale.png)

#### Aspect ratio

Render > Aspect ratio > 16:9 keeps the game's height of view and shows
more at the sides; it takes effect at the next start.

![The Zone A straight at 4:3 and at 16:9, where the wider view shows more of the track at both sides and the HUD stays in the 4:3 middle](docs/images/pair-aspect.png)

#### Anisotropic filtering

Render > Anisotropic filtering > 16 keeps a texture sharp where it runs
away from the camera, as a road or a floor does.

![The track running away from the camera with anisotropic filtering 0, as on the Xbox, and 16: the marks on the track stay sharp further off at 16](docs/images/pair-aniso.png)

#### Overscan crop

A still shows only a zoom. Its origin: a TV of the time hid a band around
the picture, so console games kept their HUD away from the border, and
some left junk there. Overscan crop cuts that band and fills the window
with the rest. It works at 4:3 only.

#### 2D on guest grid

Above render scale 1 the 3D gets sharper, but 2D art made of tiles (menus,
the HUD, fonts) can show thin seams where the tiles meet, because each tile
now samples between the Xbox's pixels. This keeps 2D on the Xbox's own
pixel grid, as at scale 1: no seams, blockier 2D art.

![The track select menu at render scale 3 with 2D on guest grid off, and on; the setting applies at start, so these are two runs and the clouds behind the menu differ: the letters are smooth with it off and step on the Xbox's pixels with it on](docs/images/pair-snap-2d.png)

#### Scaling filter

The Xbox drew for a TV; a window is larger, so the picture is stretched to
fit. Nearest keeps every pixel sharp, linear blends them for a softer
picture, and integer scales by whole multiples only, with a border, so
every pixel is the same size.

![A detail of the race with the nearest filter, and with linear: the ship's square pixels blend into soft edges with linear](docs/images/pair-filter.png)

#### Profile

Shaders > Profile > crt-lottes draws the picture like an old TV, with
scanlines and a shadow mask; crt-hyllian is another look, and fsr is
AMD's upscaler instead. The Shaders page tunes each one, and saves a chain
of them as a profile of your own.

## Build requirements and common gotchas

- About 15 GB free for the build, plus room for the installer.
- A Windows 10 or 11 PC, an Apple silicon Mac, or a Steam Deck or Linux
  PC (in Desktop Mode on the Deck). A Mac builds its own game from source,
  and the Windows and Steam Deck bundles.
- An internet connection for the first build (the tools download once).
- Your copy is the supported version (the box above).

The failures players hit most:

- **"Another release":** your disc is another region or revision than the
  one this port is made from. The build may stop, or the game misbehave.
- **Steam Deck: the first launch shows only a notice for a few minutes:**
  it is downloading Proton; the notice closes when the game starts.

The rest: [docs/playing.md](docs/playing.md#troubleshooting).

## Report a bug

[Open a bug report](https://github.com/apexJCL/quantum-redshift-recomp/issues/new?template=bug_report.yml):
the form asks for what we need (your game version, the build version, where
you play, your settings and the logs). Never attach game files, a disc
image, a save or a built bundle. Problems with the wizard or the `./qrs`
commands themselves go to
[xboxrecomp-cli's issues](https://github.com/apexJCL/xboxrecomp-cli/issues).

## More documentation

| Document | For |
|---|---|
| [docs/playing.md](docs/playing.md) | building by hand, installing, the options, the in-game menu, known issues, troubleshooting |
| [docs/developers.md](docs/developers.md) | how the port works, building from source, the toolchain and its pins, contributing |
| [CHANGELOG.md](CHANGELOG.md) | what changed for players in each release |

**Sister project.** [BLiNX 2: Masters of Time & Space](https://github.com/apexJCL/blinx2-recomp)
is recompiled with the same toolkit, and is the furthest along.

## Legal

This repository contains **no game data and no game code**: no game files,
assets or saves, and no lifted (recompiled) game code. `src/recomp/gen/` is
generated on your machine by the pipeline and is never committed.

To build it you need your own legally obtained copy of Quantum Redshift. The game and its assets belong to their respective owners; this
project is not affiliated with them.
A bundle made by `qrs package` contains your copy of the game and code
generated from it: it is for your own machines only, and is not yours to
redistribute.

### License and credits

MIT, see [LICENSE](LICENSE). Parts of `src/main.c`, `src/recomp_manual.c`
and `CMakeLists.txt` started from xboxrecomp's MIT-licensed new-game
templates; the license file carries that notice too. The toolkit that the
build links in statically carries LGPL-2.1 APU code extracted from xemu: if
you distribute a built binary, read [NOTICE](NOTICE) first.

Built on [xboxrecomp](https://github.com/sp00nznet/xboxrecomp) by sp00nz,
through the [apexJCL/xboxrecomp](https://github.com/apexJCL/xboxrecomp) fork, and on
[xboxrecomp-cli](https://github.com/apexJCL/xboxrecomp-cli).
