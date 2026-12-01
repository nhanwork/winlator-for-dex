# Winlator DeX

DeX-only build of Winlator for Samsung DeX / desktop mode. Office-first:
absolute mouse, no pointer trap, Vietnamese UI included.

## Requirements

Samsung DeX or an external display (presentation display). The app exits
with a notice on phones.

## Mouse

- No automatic pointer capture on DeX; the guest stretches to fill the view so the cursors track 1:1.
- `Ctrl+Alt+G` opens the menu; swipe from the left edge or press Back to open the left drawer.
- The menu also has **Release mouse** for non-DeX captured-pointer sessions.
- Pointer capture is off by default on this build; the guest stretches to fill the view so the virtual cursor follows the DeX cursor 1:1 edge to edge.
- Middle-click and horizontal scrolling are forwarded to Wine.

## Left drawer

No floating buttons cover the render. Open the left drawer by swiping from the
left edge, pressing Back, or `Ctrl+Alt+G`. It holds keyboard, release mouse,
task manager, active windows, magnifier, screen effect, help and exit.

## Clipboard

Android ↔ Wine plain-text sync is on by default on DeX. Android changes are
pushed immediately; Wine clipboard changes are read through X11 selection and
copied back to Android. You can turn Android-to-Wine sync off in Settings.

## Install EXE and shortcuts

Container menu > **Install EXE** opens the Android document picker at `Download`.
The filter allows all files; `.exe` filenames are validated and copied to
`C:\Program Files\DeX Apps` before launching inside the selected container. After the guest exits, new Start
Menu `.lnk` entries are turned into desktop shortcuts. `Uninstall Apps` opens
`C:\windows\system32\appwiz.cpl`.

## Recommended config (Galaxy S25+ / Snapdragon 8 Elite, Adreno 830)

- Container screen: 1920x1080 on DeX (default for new containers),
  2560x1440 preset available.
- Graphics: Turnip (auto-selected for Adreno) + Gladio.
- DX wrapper: WineD3D by default (best for office apps); switch to DXVK per container for 3D.
- Startup: Normal (all services) for max compatibility.
- Box64 preset: Performance. Env: WINEESYNC=1,
  WINEDLLOVERRIDES=powershell.exe=d (pre-created for new DeX containers).

## Language

Settings > Language > Tiếng Việt. Missing keys fall back to English.
Wine apps get LC_ALL=vi_VN.UTF-8 when Vietnamese is selected.

## Logs for crash reports

Every session writes `Documents/WinlatorDeX/logs.txt`. Java crashes append to
`Documents/WinlatorDeX/crash.txt`. Startup milestones are in
`Documents/WinlatorDeX/startup.log`. Attach all three when reporting a crash.

## Build

With Android SDK and NDK installed, build the debug APK locally:

```sh
cd app
./gradlew assembleDebug
```

Output: `app/app/build/outputs/apk/debug/app-debug.apk` when run from the
repository root. The package is `com.winlator.dex`; native renderers and bundled
Wine drivers use the independent runtime rootfs `/data/data/com.winlator.dex/r`.

## Repository

Standalone DeX variant in [nhanwork/winlator-for-dex](https://github.com/nhanwork/winlator-for-dex).
No upstream app repository or package is required at runtime.
