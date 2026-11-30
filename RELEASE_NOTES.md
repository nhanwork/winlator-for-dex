# Winlator DeX v0.1.3

Standalone DeX variant release. Versioning now starts over for this variant.

## Install — uninstall old DeX build first

1. Uninstall any installed `com.winlator.dex` 0.1.0–0.1.2 build.
2. Download `winlator-dex-v0.1.3.apk` below.
3. Install as `com.winlator.dex`. The standard `com.winlator` package can remain installed.
4. Open on Samsung DeX or an external display, extract system files, then create a container.

Why uninstall first: old DeX builds used `versionCode` 35–37 inherited from the
upstream app. This build restarts at `versionCode` 4, so Android treats it as an
older version and will not update over them.

- `versionCode`: 4
- `versionName`: 0.1.3
- Build ID: `v0.1.3-independent`
- ABI: `arm64-v8a`

## UI changes

- Removed the floating gear/quick-action bar from the container render.
- Paste moved from a floating button into the file-manager menu.
- Left drawer is unlocked: swipe from the left edge, press Back or `Ctrl+Alt+G`.
- Drawer now has **Release mouse** next to keyboard, task manager, active windows, magnifier, screen effect, help and exit.

## Fixed

- Creating a new container no longer auto-creates an `Uninstall Apps` shortcut.
- Uninstall shortcut is created only after an EXE installation, together with new Start Menu shortcuts.

## Standalone variant

- Package, native renderers, Box64, Wine rootfs, guest assets and component downloads all come from `nhanwork/winlator-for-dex`.
- Input controls, installable components and Wine addons are fetched from this repository, not the upstream app repository.
- README and DeX guides describe this build as an independent variant.

## Included from v0.1.1/v0.1.2

- Runtime fix for Wine esync `shm_open: Invalid argument` on the independent package path.
- Rootfs version 25 with fixed-length guest path alias.
- Smooth DeX mouse/keyboard routing with middle-click and horizontal scrolling.
- Two-way plain-text clipboard sync between Android and Wine.
- Container menu action to choose and install an EXE; new Start Menu links become desktop shortcuts after installation.
- Vietnamese UI and English fallback.

## Verification in this release

- Independent source/path guard passes, including fixed-length SHM prefix, no floating overlays, no fresh-container shortcut and no upstream asset URLs.
- Gradle unit tests and debug APK build run in GitHub Actions.
- APK package and version are checked before release upload.

## Known limitations

- Clipboard bridge supports plain text only.
- Auto-shortcut discovery requires the installer to create Start Menu `.lnk` files.
- This is a debug-signed DeX testing build.
- Runtime behavior still needs confirmation on the target Galaxy S25+/DeX device.

## Logs for issues

Attach these files when reporting a crash:

- `Documents/WinlatorDeX/startup.log`
- `Documents/WinlatorDeX/logs.txt`
- `Documents/WinlatorDeX/crash.txt`
