# Changelog

What changed for players in each release, newest first, in the style of
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/). A release tag's
section is its GitHub release notes: before tagging v1.0.0, add
`## [1.0.0] - YYYY-MM-DD` with the changes (Added, Changed, Fixed,
Removed). .github/workflows/release-wizard.yml stops when the tag has none.

## [Unreleased]

### Fixed

- **The game boots:** a thread created suspended now waits until it is
  resumed, so the Bink video setup no longer crashes at start.
- **A frontend lock no longer sticks:** a lock the game takes with
  TryEnter and leaves plainly is no longer held for good, so the
  frontend music and voices can start. Sound as a whole is not checked
  yet (see the known issues).
- **Water reflects** instead of drawing as a flat plane, on D3D11 and
  Metal.
- **The lens raindrops draw** from the back-buffer copy instead of black.
- **No more flicker:** billboards, the globe's clouds and the pillars no
  longer z-fight.

### For developers

- **Pins:** xboxrecomp-cli v0.22.0 and toolkit blinx2-v0.15.0, up from
  blinx2-v0.13.0 and a CLI commit a fresh clone cannot fetch (`b89397a`, a
  commit from before a history rewrite). The toolkit brings the fixes
  above.
- **Present shaders come from the toolkit:** blinx2-v0.15.0 stages
  librashader and the `shaders/` presets beside every exe that links the
  enhancements layer, so the game's own `xboxrecomp_present_shaders` call
  is gone.
