<p align="center">
	<img src="logo.png" width="376" height="128" alt="Winlator DeX Logo" />
</p>

# Winlator DeX

Independent DeX-only build of Winlator, maintained in this repository as a
separate variant rather than a downstream build of the upstream app.

- Requires Samsung DeX or an external display (exits on phones)
- No game mode, no relative mouse, no logs console, no gamepad/touch-profile UI
- Touch gestures still work; office input is mouse + keyboard first
- Quick-action toolbar, two-way DeX clipboard sync, per-device recommended config
- Container EXE installer with automatic desktop shortcuts and uninstall shortcut
- Vietnamese locale (`Tiếng Việt`) with English fallback

Docs: [English](docs/DEX.md) · [Tiếng Việt](docs/DEX-VI.md)
Release: [v0.1.3 notes](../../RELEASE_NOTES.md) · [Changelog](../../CHANGELOG.md)

APK: see [Releases](https://github.com/nhanwork/winlator-for-dex/releases).
Build locally with `cd app && ./gradlew assembleDebug`.

The Android package is `com.winlator.dex`. Native renderers, Box64, Wine
rootfs and guest drivers use the same independent runtime path.

## Repository

This is the standalone source of the DeX variant. Upstream Winlator is not a
runtime dependency: package, native renderers, Box64, Wine rootfs, guest assets
and component downloads all come from this repository.

# Credits and Third-party apps

- GLIBC Patches by [Termux Pacman](https://github.com/termux-pacman/glibc-packages)
- Wine ([winehq.org](https://www.winehq.org/))
- Box86/Box64 by [ptitseb](https://github.com/ptitSeb)
- Mesa (Turnip/Zink/VirGL) ([mesa3d.org](https://www.mesa3d.org))
- DXVK ([github.com/doitsujin/dxvk](https://github.com/doitsujin/dxvk))
- VKD3D ([gitlab.winehq.org/wine/vkd3d](https://gitlab.winehq.org/wine/vkd3d))
- CNC DDraw ([github.com/FunkyFr3sh/cnc-ddraw](https://github.com/FunkyFr3sh/cnc-ddraw))

Special thanks to all the developers involved in these projects.<br>
Thank you to all the people who believe in this project.
