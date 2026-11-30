# Winlator DeX v0.1.0

First independent release of Winlator DeX, built from this repository.

## Install

1. Download `winlator-dex-v0.1.0.apk` below.
2. Install as `com.winlator.dex`. Upstream `com.winlator` can remain installed.
3. Open on Samsung DeX or an external display, wait for rootfs extraction, then create a container.

`versionCode`: 35  
`versionName`: 0.1.0  
Build ID: `v0.1.0-independent`  
ABI: `arm64-v8a`

## Highlights

- Independent package and runtime paths across native renderers, Box64, Wine rootfs and graphics drivers.
- Smooth DeX mouse/keyboard routing with middle-click and horizontal scrolling.
- Two-way plain-text clipboard sync between Android and Wine.
- Container menu action to choose and install an EXE.
- New Start Menu links become desktop shortcuts after installation.
- `Uninstall Apps` shortcut opens Windows Apps/Programs and Features.
- New DeX containers use 1920×1080, WineD3D, Normal startup and `WINEDLLOVERRIDES=powershell.exe=d`.
- Vietnamese UI and English fallback.

## Verification in this release

- Independent source/path guard passes.
- All bundled guest archives pass old-path verification.
- Asset patch self-check passes.
- Gradle unit tests pass.
- Debug APK builds in GitHub Actions.
- APK package and version are checked before release upload.

## Known limitations

- Clipboard bridge supports plain text only.
- Auto-shortcut discovery requires the installer to create Start Menu `.lnk` files.
- This is a debug-signed DeX testing build.
- Please validate runtime on the target Galaxy S25+/DeX device.

## Logs for issues

Attach these files when reporting a crash:

- `Documents/WinlatorDeX/startup.log`
- `Documents/WinlatorDeX/logs.txt`
- `Documents/WinlatorDeX/crash.txt`
