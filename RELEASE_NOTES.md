# Winlator DeX v0.1.4

DeX pointer and EXE picker refinements.

## Install

1. Uninstall any installed `com.winlator.dex` 0.1.0–0.1.3 build.
2. Download `winlator-dex-v0.1.4.apk` below and install as `com.winlator.dex`.
3. The standard `com.winlator` package can remain installed.

- `versionCode`: 8 (third fixed build; installs over earlier 0.1.4 builds)
- `versionName`: 0.1.4
- Build ID: `v0.1.4-independent`
- ABI: `arm64-v8a`

## Fixed in the re-published 0.1.4 build

- Creating a container no longer crash-loops the app: the config is written before pattern extraction, and the list skips/cleans interrupted container dirs.
- DeX now stretches the guest to fill the view by default, so the white Wine cursor tracks the black DeX cursor 1:1 and reaches every render edge.
- The guest cursor now repaints on every pointer move instead of waiting for a scene change, removing the trailing lag behind the DeX cursor.

## Mouse

- Pointer capture is **off by default** in Settings and when a container starts.
- In fullscreen, Wine cursor coordinates follow DeX pixel-for-pixel on each axis, so the virtual cursor tracks the physical one instead of lagging behind letterbox scaling.
- Middle-click, horizontal scroll and the left drawer (edge swipe / Back / `Ctrl+Alt+G`) are unchanged.

## EXE install

- Container menu > Install EXE opens the Android document picker at `Download`.
- The picker no longer filters by a MIME type that hides `.exe` files; any file can be browsed and `.exe` is validated after selection.

## Included from v0.1.3

- Standalone variant: package, native renderers, Box64, Wine rootfs, guest assets and component downloads all come from `nhanwork/winlator-for-dex`.
- Left drawer instead of floating overlays; no auto shortcut when creating a fresh container.
- Runtime fix for Wine esync `shm_open: Invalid argument`.
- Two-way plain-text clipboard sync between Android and Wine.
- Vietnamese UI and English fallback.

## Verification in this release

- Independent source/path guard also checks the new mouse mapping, capture default and EXE picker.
- Gradle unit tests and debug APK build run in GitHub Actions.
- APK package and version are verified before release upload.

## Known limitations

- Clipboard bridge supports plain text only.
- Auto-shortcut discovery requires the installer to create Start Menu `.lnk` files.
- This is a debug-signed DeX testing build.
- Runtime feel still needs confirmation on the target Galaxy S25+/DeX device.

## Logs for issues

Attach these files when reporting a crash:

- `Documents/WinlatorDeX/startup.log`
- `Documents/WinlatorDeX/logs.txt`
- `Documents/WinlatorDeX/crash.txt`
