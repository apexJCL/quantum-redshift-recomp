# Changelog

What changed for players in each release, newest first, in the style of
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/). A release tag's
section is its GitHub release notes: before tagging vYYYY.MM.N, add
`## [YYYY.MM.N] - YYYY-MM-DD` with the changes (Added, Changed, Fixed,
Removed). .github/workflows/release-wizard.yml stops when the tag has none.

## [Unreleased]

## [2026.12.0] - 2026-12-01

**Steadier lens flares and a toolkit update.**

### Fixed

- **Lens flares no longer flash:** a visibility result that arrives late
  takes the count its flare had a frame or two before, instead of full
  strength. Most visible on the Steam Deck at render scale 3 and with
  scene AO on.

### For developers

- **Pins:** xboxrecomp-cli v0.24.0 and toolkit blinx2-v0.17.0, up from
  v0.23.0 and blinx2-v0.16.0 (2026.11.3).
- **Toolkit blinx2-v0.17.0:** upstream xboxrecomp v0.18.0 merged (its
  x86-64 MMIO forms, the `+inf` w rule, heap split and 64 KB VA
  alignment by default); mod API v11 (`input_watch`, `placement_delta`,
  `file_watch`); `RECOMP_NT_VA_ALIGN`; Hor+ post passes over the whole
  wide frame; `RECOMP_TRACE=skip`; `prof_buckets.py --top`.

## [2026.11.3] - 2026-11-27

**Quantum Redshift boots and races, on Windows, macOS and natively on
Linux and the Steam Deck.** The first public release.

### Fixed

- **The in-race music no longer hiccups:** a stream that runs dry now
  plays the first sound list the game queues again.
- **The game boots:** a thread created suspended now waits until it is
  resumed, so the Bink video setup no longer crashes at start.
- **A frontend lock no longer sticks:** a lock the game takes with
  TryEnter and leaves plainly is no longer held for good, so the
  frontend music and voices can start. Sound as a whole has not been
  checked end to end yet.
- **Water reflects** instead of drawing as a flat plane, on D3D11 and
  Metal.
- **The lens raindrops draw** from the back-buffer copy instead of black.
- **No more flicker:** billboards, the globe's clouds and the pillars no
  longer z-fight.
- Textures that use signed channels now filter correctly on D3D11 and
  Metal.
- A pad button held while the game boots no longer fires on the first
  frame.
- The recompiler no longer reads unset CPU flags where code paths join.

### Added

- **Native Linux.** The game now has a native Linux build of its
  Direct3D 11 renderer (dxvk-native), so SteamOS no longer needs Proton.
  `install.sh` copies an existing Proton install's saves and settings
  over. A game started on a Steam Deck outside Steam warns that Game Mode
  controls need Steam.
- **Vsync on the menu** (`present.vsync`). The native Steam Deck build
  turns it on by default; other hosts keep the stock pacing.
- **Master volume** (`audio.volume`) on a new Audio page in the menu.
- **The same menu everywhere:** holding Back+L3 opens the menu and F3
  shows the stats strip, as in every game. The menu is drawn at the
  display's native resolution, so it stays sharp at any render scale.
- **Texture packs:** pick a pack by name on the Pack page. Pack v5
  recolours palettised textures from the live palette, and pack v6 gives
  shrunk text and 2D art mip chains, so text at 2x and 3x is no longer
  doubled or stair-stepped.
- **Faster frames:** the GPU command walker now runs ahead of the game
  by default, the occlusion wait happens on the GPU instead of a spin,
  draws merge across more state changes, and stdio is buffered on
  Windows.
- **Crash reports:** a `[FATAL]` line on every host when startup config
  fails.

### For developers

- **Pins:** xboxrecomp-cli v0.23.0 and toolkit blinx2-v0.16.0, up from
  v0.22.0 and blinx2-v0.15.0.
- **Present shaders come from the toolkit:** librashader and the
  `shaders/` presets are staged beside every exe that links the
  enhancements layer, so the game's own `xboxrecomp_present_shaders`
  call is gone.
- **Toolkit blinx2-v0.16.0:** the dxvk-native D3D11 backend for Linux
  and librashader's D3D11 runtime there; the occlusion settle on the GPU;
  the checkpoint and semaphore defers, on by default; walker decode trims;
  `d3d11_prof` GPU timestamps and `host_prof`; PNG frame dumps on writer
  threads; `recomp --trace-stores`; `RECOMP_TRACE=suspend`; flags assigned
  at joins the recompiler cannot follow; the NOTICE's LGPL list and the
  patched librashader.so.
- **CLI v0.23.0:** `package` for native Linux, with the migration from a
  Proton install; `.recomp.json` for recomp.fyi; `doctor` warns on menu
  drift; `disc run` and `disc list`; `bench golden` ships hdd seeds and
  pad files to native Windows hosts; the build wizard's redesign (welcome,
  update path, help report); `enhance` packs v4 to v6 (recolour, mips,
  detile, dering, tone flattening); `report` replays menu bug reports; a
  disk-floor guard.
