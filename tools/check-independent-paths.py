#!/usr/bin/env python3
"""Fail if the independent build still contains upstream runtime paths."""
from pathlib import Path
import re
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
OLD_PATH = "/data/data/com.winlator"
OLD_ROOT = "/data/data/com.winlator/files/rootfs"
SOURCE_SUFFIXES = {".java", ".xml", ".gradle", ".h", ".c", ".cpp", ".cmake", ".txt", ".sh", ".json", ".md", ".yml", ".yaml"}
SKIP_PARTS = {".git", ".work", "build", ".gradle"}
errors = []

for path in ROOT.rglob("*"):
    if not path.is_file() or any(part in SKIP_PARTS for part in path.parts):
        continue
    if path.suffix in {".tzst", ".so", ".apk", ".aab", ".png", ".jpg", ".jar"}:
        continue
    if path.suffix not in SOURCE_SUFFIXES and path.name not in {"CMakeLists.txt", ".gitmodules"}:
        continue
    text = path.read_text(errors="ignore")
    for number, line in enumerate(text.splitlines(), 1):
        if re.search(r"/data/data/com\.winlator(?!\.dex)", line):
            errors.append(f"{path.relative_to(ROOT)}:{number}: {line.strip()}")
        if "raw.githubusercontent.com/brunodev85/winlator" in line:
            errors.append(f"{path.relative_to(ROOT)}:{number}: upstream asset URL remains")

build = (ROOT / "app/app/build.gradle").read_text()
if not re.search(r"applicationId\s+'com\.winlator\.dex'", build):
    errors.append("applicationId is not com.winlator.dex")
if "-DAPP_PACKAGE_NAME=${android.defaultConfig.applicationId}" not in build:
    errors.append("CMake APP_PACKAGE_NAME is not wired to applicationId")
if "versionCode 9" not in build or 'versionName "0.1.5"' not in build:
    errors.append("release version metadata is stale")
dex_utils = (ROOT / "app/app/src/main/java/com/winlator/core/DexUtils.java").read_text()
if 'FORK_BUILD = "v0.1.5-independent"' not in dex_utils:
    errors.append("release build ID is stale")
manifest = (ROOT / "app/app/src/main/AndroidManifest.xml").read_text()
if 'android:authorities="com.winlator.dex.FileProvider"' not in manifest:
    errors.append("FileProvider authority is stale")
if OLD_ROOT in (ROOT / "app/app/src/main/java/com/winlator/xenvironment/RootFS.java").read_text():
    errors.append("RootFS still uses the upstream rootfs path")

display = (ROOT / "app/app/src/main/java/com/winlator/XServerDisplayActivity.java").read_text()
if "setupQuickBar" in display or "LOCK_MODE_LOCKED_CLOSED" in display:
    errors.append("container render still has floating quick actions or a locked drawer")
if display.count("WineUtils.createUninstallShortcut(container)") != 1:
    errors.append("uninstall shortcut must be created only after EXE installation")
display = (ROOT / "app/app/src/main/java/com/winlator/XServerDisplayActivity.java").read_text()
settings_java = (ROOT / "app/app/src/main/java/com/winlator/SettingsFragment.java").read_text()
containers_fragment = (ROOT / "app/app/src/main/java/com/winlator/ContainersFragment.java").read_text()
if 'getBoolean("capture_pointer_on_external_mouse", true)' in display + settings_java:
    errors.append("pointer capture still defaults to on")
if 'intent.setType("*/*")' not in containers_fragment or "EXTRA_INITIAL_URI" not in containers_fragment:
    errors.append("EXE picker does not allow all files or start in Downloads")
touchpad = (ROOT / "app/app/src/main/java/com/winlator/widget/TouchpadView.java").read_text()
if "x * xServer.screenInfo.width / outerWidth" not in touchpad:
    errors.append("DeX mouse mapping does not follow display pixels")
manager = (ROOT / "app/app/src/main/java/com/winlator/container/ContainerManager.java").read_text()
if "if (!configFile.isFile())" not in manager:
    errors.append("container list does not skip interrupted container dirs")
if manager.count("container.saveData();") < 1:
    errors.append("container config is not saved before pattern extraction")
if "if (dexMode && !renderer.isFullscreen())" not in display:
    errors.append("DeX does not default to fullscreen stretch for 1:1 cursor mapping")
xserver = (ROOT / "app/app/src/main/java/com/winlator/xserver/XServer.java").read_text()
if xserver.count("renderer.xServerView.requestRender()") < 2:
    errors.append("guest cursor does not repaint on every pointer move")
launcher = (ROOT / "app/app/src/main/java/com/winlator/xenvironment/components/GuestProgramLauncherComponent.java").read_text()
if 'linkNativeSystemLib(rootDir, "libEGL.so.1"' not in launcher:
    errors.append("native EGL symlink for Box64 is missing")
wine_utils = (ROOT / "app/app/src/main/java/com/winlator/core/WineUtils.java").read_text()
if "[Extra Data]" not in wine_utils:
    errors.append("desktop shortcuts do not snapshot container config")
if 'dosPath = "\\\\" + dosPath' not in wine_utils:
    errors.append("unixToDOSPath still appends instead of prepending the separator")
if "shortcutWindowFocused" not in display:
    errors.append("shortcut launches do not focus the app window")
layout = (ROOT / "app/app/src/main/res/layout/base_file_manager_fragment.xml").read_text()
if "BTPaste" in layout:
    errors.append("paste floating action button still overlays the file manager")

if errors:
    print("\n".join(errors), file=sys.stderr)
    raise SystemExit(1)
print("independent package/source guard passed")
