# Winlator DeX v0.1.2

DeX UI/UX cleanup after runtime verification.

## Install

1. Download `winlator-dex-v0.1.2.apk` below.
2. Install as `com.winlator.dex`; upstream `com.winlator` can remain installed.
3. Open on Samsung DeX or an external display. Start a container; no floating buttons cover the render.

- `versionCode`: 37
- `versionName`: 0.1.2
- Build ID: `v0.1.2-independent`
- ABI: `arm64-v8a`

## UI changes

- Removed the floating gear/quick-action bar from the container render.
- Paste moved from a floating button into the file-manager menu.
- Left drawer is unlocked: swipe from the left edge, press Back or `Ctrl+Alt+G`.
- Drawer now has **Release mouse** next to keyboard, task manager, active windows, magnifier, screen effect, help and exit.

## Fixed

- Creating a new container no longer auto-creates an `Uninstall Apps` shortcut.
- Uninstall shortcut is created only after an EXE installation, together with new Start Menu shortcuts.

## Included from v0.1.1

- Runtime fix for Wine esync `shm_open: Invalid argument` on the independent package path.
- Rootfs version 25 with fixed-length guest path alias.
- Independent package and runtime paths across native renderers, Box64, Wine rootfs and graphics drivers.
- Smooth DeX mouse/keyboard routing with middle-click and horizontal scrolling.
- Two-way plain-text clipboard sync between Android and Wine.
- Container menu action to choose and install an EXE; new Start Menu links become desktop shortcuts after installation.
- Vietnamese UI and English fallback.

## Verification in this release

- Independent source/path guard passes, including checks for floating overlays and fresh-container shortcuts.
- Bundled guest archives pass stale-path verification and fixed-length SHM prefix check.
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
