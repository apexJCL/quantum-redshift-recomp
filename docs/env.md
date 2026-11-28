# Environment variables

The runtime reads every variable through one table, `RECOMP_ENV_KEYS` in the
toolkit's `src/platform/recomp_env.h`, once at startup; the toolkit's keys are
documented there (`RECOMP_TRACE=help` or `RECOMP_DEBUG=help` prints the whole
table), and the config keys in the toolkit's `docs/runtime/config.md`. This
game defines no keys of its own. This page lists the toolkit defaults it
changes.

## Toolkit defaults this game changes

`src/main.c` sets these before the guest starts, only when the variable is
unset; setting the variable still wins.

| Name | Default here | Why |
|---|---|---|
| `RECOMP_VBLANK` | `paced` | XDK D3D paces Swap, `BlockUntilVerticalBlank` and the title's vblank callback on the vblank interrupt, so without it the boot stops in D3D's first vblank wait; `paced` is the 60 Hz schedule the frame loop counts its vblanks on (the plain tick capped races at 42-50 fps) |
| `RECOMP_TITLE_KEVENTS` | `1` | D3D8 builds the KEVENT its vblank DPC sets inline, which the vblank above needs |
| `RECOMP_GUEST_LOCK` | `1` | one guest thread runs at a time, as on the console's one CPU; the game's code was written for it and its races were only measured with the lock on |
| `RECOMP_USB` | `1` | XAPI, linked into the title, programs the MCPX's USB OHCI registers itself; without the toolkit's controller model no pad reaches the game |
| `RECOMP_PB_BACKEND` | `metal` on macOS | the CPU rasteriser runs a title at a few frames a second there |

## Config defaults this game changes

| Key | Default here | Why |
|---|---|---|
| `present.vsync` (`RECOMP_PRESENT_VSYNC`) | `on` in the native Linux build on a Steam Deck (`SteamDeck=1` or the Deck's SMBIOS names); `stock` everywhere else, the Windows exe under Proton included | the game presents with interval 0, so dxvk-native's IMMEDIATE or MAILBOX present flips the title and attract screens about twice as often as Proton does (118.9 against 64.8 flips/s on the Deck); FIFO holds them at the panel's rate and leaves the game's timing alone |

The `present.vsync` default is a code default (`enhance_cfg_set_code_default`
in `src/main.c`, under `#if defined(__linux__)`), the lowest tier: the
environment, `config/config.toml` and the menu's Render page still win over
it, and the menu's reset returns to it. `packaging/config.default.toml` must
not set `present.vsync`, since the defaults file is read above the code
default and would undo it on the Deck (`scripts/test_deck_vsync_default.py`
checks both).
