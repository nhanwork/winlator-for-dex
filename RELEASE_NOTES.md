# Winlator DeX v0.1.5

Shortcut config snapshot and native EGL fix.

## Install

1. Uninstall any installed `com.winlator.dex` 0.1.0–0.1.4 build.
2. Download `winlator-dex-v0.1.5.apk` below and install as `com.winlator.dex`.
3. The standard `com.winlator` package can remain installed.

- `versionCode`: 9
- `versionName`: 0.1.5
- Build ID: `v0.1.5-independent`
- ABI: `arm64-v8a`

## Fixed

- Desktop shortcuts now snapshot the VM configuration (graphics/audio drivers, DX wrapper and their configs, screen size, Box64 preset, environment variables) at creation time. Shortcuts keep working even if the container is retuned later; shortcuts created before this build keep falling back to the container's current values.
- Fixed `unixToDOSPath` prepending the drive-relative separator: EXE paths on mapped drives (D:/E:) no longer resolve to a broken target that dropped back to the desktop shell.
- Shortcut/EXE launches now bring the app window to the foreground instead of leaving the desktop up.
- Guest startup links the device's native `libEGL.so.1` into the rootfs when present, fixing Box64 `Error initializing native libEGL.so.1` and Wine `wgl:egl_init ... Cannot dlopen` errors from the logs.

## Included from v0.1.4

- Container creation crash-loop fix (config written before extraction, bad dirs skipped).
- DeX fullscreen stretch by default so the Wine cursor tracks the DeX cursor 1:1 to every edge.
- Guest cursor repaints on every pointer move.
- Pointer capture off by default; EXE picker accepts `.exe` and starts in `Download`.
- Left drawer instead of floating overlays; no auto shortcut on fresh containers.
- Runtime fix for Wine esync `shm_open: Invalid argument`.
- Two-way plain-text clipboard sync; Vietnamese UI.

## Verification in this release

- Independent source/path guard also checks the shortcut snapshot and the EGL symlink hook.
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
