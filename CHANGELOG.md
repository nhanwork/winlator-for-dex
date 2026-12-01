# Changelog

All notable changes to Winlator DeX are documented here.

## [0.1.5] - 2026-12-01

### Fixed

- Desktop shortcuts now snapshot the VM configuration (graphics/audio drivers, DX wrapper, screen size, Box64 preset, environment variables) at creation time, so they keep working even if the container is retuned later.
- Fixed `unixToDOSPath` prepending the drive-relative separator: EXE paths on mapped drives (D:/E:) no longer resolve to a broken target that dropped back to the desktop shell.
- Shortcut/EXE launches now bring the app window to the foreground instead of leaving the desktop up.
- Guest startup links the device's native `libEGL.so.1` into the rootfs, fixing Box64 `Error initializing native libEGL.so.1` and Wine `wgl:egl_init` failures.

## [0.1.4] - 2026-11-30

DeX pointer and EXE picker refinements.

### Changed

- Pointer capture defaults to off, both in Settings and when a container starts.
- Fullscreen mouse mapping uses per-axis display→guest scaling, so the Wine cursor follows the DeX cursor 1:1 instead of letterbox aspect scaling.
- EXE picker uses `ACTION_OPEN_DOCUMENT` with `*/*` and starts in `Download`; `.exe` validation still happens after selection.

### Removed

- Unused DeX system-pointer-speed multiplier.

## [0.1.3] - 2026-11-30

Standalone variant release with restarted version numbering.

### Changed

- `versionCode` restarted at 4 and `versionName` is 0.1.3; older 0.1.0–0.1.2 builds must be uninstalled before installing this one.
- Input control profiles, installable components and Wine addons are fetched from `nhanwork/winlator-for-dex` instead of the upstream app repository.
- README and DeX guides now describe this build as an independent variant, not a downstream fork.

### Fixed

- CI guard rejects upstream asset URLs in addition to stale package paths.

## [0.1.2] - 2026-11-30

DeX UI/UX cleanup after runtime verification.

### Changed

- Removed the floating gear/quick-action bar that covered the container render.
- Paste moved from a floating button into the file-manager menu.
- Left drawer is unlocked: swipe from the left edge, press Back or `Ctrl+Alt+G` to open it.
- Drawer now includes **Release mouse**; keyboard, task manager, windows, magnifier, screen effect, help and exit stay in the same place.

### Fixed

- Creating a new container no longer auto-creates an `Uninstall Apps` shortcut.
- Uninstall shortcut is created only after an EXE installation.

## [0.1.1] - 2026-11-30

Hotfix for the v0.1.0 container startup regression.

### Fixed

- Container startup failing with `shm_open: Invalid argument` and Wine exit status 1.
- Embedded guest paths now use a same-length alias that resolves to `/data/data/com.winlator.dex/r`, preserving fixed-size glibc shared-memory prefixes.
- Rootfs version bumped to 25 so existing installations automatically extract the repaired libc and guest assets.

### Changed

- Release versionCode is now 36 and build ID is `v0.1.1-independent`.
- GitHub Actions now use Node 24-based checkout, Java setup, artifact upload and release actions.

### Known limitations

- The runtime fix still needs confirmation on the target Galaxy S25+/DeX device.

## [0.1.0] - 2026-11-30

First independent release built and published from `nhanwork/winlator-for-dex`.

### Added

- Android package `com.winlator.dex`, independent from upstream `com.winlator`.
- EXE installer entry in each container menu.
  - Uses the Android document picker.
  - Accepts `.exe` files only.
  - Copies installers into `C:\Program Files\DeX Apps`.
  - Launches the copied installer in the selected container.
- Automatic desktop shortcuts for new Start Menu `.lnk` entries after installation.
- Persistent `Uninstall Apps` desktop shortcut opening `appwiz.cpl`.
- Clipboard sync from Wine to Android through X11 selection.
- GitHub Actions CI for path guards, asset verification, unit tests and APK builds.
- Tagged release workflow with APK package/version verification.

### Changed

- Runtime rootfs moved to `/data/data/com.winlator.dex/r`.
- Bundled Box64, Wine rootfs, container pattern and graphics drivers repointed to the independent package.
- New DeX containers use:
  - `1920x1080` screen on DeX/presentation displays.
  - WineD3D by default.
  - Normal startup services.
  - `WINEDLLOVERRIDES=powershell.exe=d`.
  - Performance Box64 preset.
- External mouse handling now consumes movement/button events correctly.
- Added middle-click and horizontal-scroll handling.
- Shortcut parser now handles quoted DOS paths and `start.exe ""` wrappers correctly.
- Documentation updated to remove upstream PR/package constraints.

### Fixed

- Black screen caused by native/guest binaries using upstream package paths.
- Mouse drag movement being dropped on DeX.
- Right/middle mouse button and horizontal scrolling not reaching Wine.
- Clipboard only syncing Android → Wine.
- AGP 8.4 compatibility:
  - CMake arguments moved under `defaultConfig`.
  - Generated `BuildConfig` explicitly enabled.
- Submodule dependency removed; app, Gladio and Vortek source are vendored in this repository.

### Security

- Installer filenames are validated and stripped of reserved path characters before copying.
- FileProvider authority follows the independent application ID.
- CI rejects stale upstream runtime paths in source and bundled assets.

### Known limitations

- Clipboard bridge currently syncs plain text, not images or file lists.
- Automatic shortcut discovery depends on the installer creating Start Menu `.lnk` files.
- APK is a debug-signed arm64-v8a build for DeX testing.
- Runtime behavior still requires validation on the target Galaxy S25+/DeX device.

[0.1.5]: https://github.com/nhanwork/winlator-for-dex/releases/tag/v0.1.5
[0.1.4]: https://github.com/nhanwork/winlator-for-dex/releases/tag/v0.1.4
[0.1.3]: https://github.com/nhanwork/winlator-for-dex/releases/tag/v0.1.3
[0.1.2]: https://github.com/nhanwork/winlator-for-dex/releases/tag/v0.1.2
[0.1.1]: https://github.com/nhanwork/winlator-for-dex/releases/tag/v0.1.1
[0.1.0]: https://github.com/nhanwork/winlator-for-dex/releases/tag/v0.1.0
