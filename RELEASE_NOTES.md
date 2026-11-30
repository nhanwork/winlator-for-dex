# Winlator DeX v0.1.1

Hotfix for the v0.1.0 container startup regression.

## Install

1. Download `winlator-dex-v0.1.1.apk` below.
2. Install as `com.winlator.dex`; upstream `com.winlator` can remain installed.
3. Open on Samsung DeX or an external display. Rootfs version 25 is extracted automatically, then start the container.

- `versionCode`: 36
- `versionName`: 0.1.1
- Build ID: `v0.1.1-independent`
- ABI: `arm64-v8a`

## Fixed

- Container startup failing with `shm_open: Invalid argument`, `ftruncate: Bad file descriptor`, and Wine exit status 1.
- Root cause: the shorter independent package path changed fixed-size prefix copies in the bundled glibc, so Wine esync opened the shared-memory directory instead of its file.
- Guest assets now use a same-length alias that resolves to `/data/data/com.winlator.dex/r`, preserving those binary prefix lengths.
- Rootfs version bumped to 25 so existing installations automatically replace the broken libc and guest files.

## Included from v0.1.0

- Independent package and runtime paths across native renderers, Box64, Wine rootfs and graphics drivers.
- Smooth DeX mouse/keyboard routing with middle-click and horizontal scrolling.
- Two-way plain-text clipboard sync between Android and Wine.
- Container menu action to choose and install an EXE.
- New Start Menu links become desktop shortcuts after installation.
- `Uninstall Apps` shortcut opens Windows Apps/Programs and Features.
- New DeX containers use 1920×1080, WineD3D, Normal startup and `WINEDLLOVERRIDES=powershell.exe=d`.
- Vietnamese UI and English fallback.

## CI and release

- Independent source/path guard passes.
- Bundled guest archives pass stale-path verification.
- Asset patch self-check verifies fixed-length path preservation.
- Gradle unit tests and debug APK build run in GitHub Actions.
- APK package and version are checked before release upload.
- Release actions now run on Node 24; deprecated Node 20/setup-java v4 warnings are removed.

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
