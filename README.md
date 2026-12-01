<p align="center">
	<img src="logo.png" width="376" height="128" alt="Winlator DeX Logo" />
</p>

<p align="center">
	<a href="https://github.com/nhanwork/winlator-for-dex/releases">
		<img src="https://img.shields.io/github/v/release/nhanwork/winlator-for-dex?style=flat-square" alt="Latest release" />
	</a>
	<a href="https://github.com/nhanwork/winlator-for-dex/releases">
		<img src="https://img.shields.io/github/downloads/nhanwork/winlator-for-dex/total.svg?style=flat-square" alt="Total downloads" />
	</a>
</p>

# Winlator DeX

Independent Winlator-style DeX variant for Samsung DeX / Android desktop mode.
Maintained in this repository as a separate product, not a downstream build of
the upstream app.

## Installation

1. Download the latest APK from [Releases](https://github.com/nhanwork/winlator-for-dex/releases).
2. Install as `com.winlator.dex`; the standard Winlator package can stay installed.
3. If `com.winlator.dex` 0.1.0–0.1.2 is installed, uninstall it first: the new versionCode restarts at 4.

Release details: [v0.1.5 notes](RELEASE_NOTES.md) · [Changelog](CHANGELOG.md)

Guides: [English](app/docs/DEX.md) · [Tiếng Việt](app/docs/DEX-VI.md).

The package, native renderers, Box64, Wine rootfs and guest drivers all use
`com.winlator.dex`. Runtime rootfs is `/data/data/com.winlator.dex/r`.

## Useful Tips

- Use Samsung DeX or an external display; the app exits with a notice on phones.
- Mouse capture is off by default. In fullscreen the virtual cursor follows DeX pixel-for-pixel.
- Android ↔ Wine plain-text clipboard sync is on by default and can be disabled in Settings.
- Container menu > Install EXE: picker accepts `.exe`, starts in `Download`, then new Start Menu links become desktop shortcuts.
- `Uninstall Apps` on the desktop opens Windows Programs and Features.
- For .NET Framework apps, install `Wine Mono` from Start Menu -> System Tools -> Installers.
- If an app is unstable, try another Box64 preset in Container Settings -> Advanced.
- For audio crackling, increase the average latency in ALSA/PulseAudio configuration.

## Credits and Third-party apps

- GLIBC Patches by [Termux Pacman](https://github.com/termux-pacman/glibc-packages)
- Wine ([winehq.org](https://www.winehq.org/))
- Box86/Box64 by [ptitseb](https://github.com/ptitSeb)
- Mesa (Turnip/Zink/VirGL) ([mesa3d.org](https://www.mesa3d.org))
- DXVK ([github.com/doitsujin/dxvk](https://github.com/doitsujin/dxvk))
- VKD3D ([gitlab.winehq.org/wine/vkd3d](https://gitlab.winehq.org/wine/vkd3d))
- CNC DDraw ([github.com/FunkyFr3sh/cnc-ddraw](https://github.com/FunkyFr3sh/cnc-ddraw))
- [Gladio](gladio/README.md) and [Vortek](vortek/README.md) renderers

Special thanks to all the developers involved in these projects.<br>
Thank you to all the people who believe in this project.
