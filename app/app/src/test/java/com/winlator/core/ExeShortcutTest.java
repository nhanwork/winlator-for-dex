package com.winlator.core;

import static org.junit.Assert.assertEquals;
import static org.junit.Assert.assertFalse;
import static org.junit.Assert.assertNotNull;
import static org.junit.Assert.assertTrue;

import org.junit.Test;

import java.io.File;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.util.ArrayList;

public class ExeShortcutTest {
    @Test
    public void validatesExeExtension() {
        assertTrue(WineUtils.isExeName("setup.EXE"));
        assertFalse(WineUtils.isExeName("setup.zip"));
        assertFalse(WineUtils.isExeName(null));
    }

    @Test
    public void writesDesktopShortcutWithQuotedPath() throws Exception {
        File directory = Files.createTempDirectory("dex-shortcut").toFile();
        File shortcut = WineUtils.writeShortcut(directory, "My App", "C:\\Program Files\\My App\\app.exe");
        assertNotNull(shortcut);
        String content = new String(Files.readAllBytes(shortcut.toPath()), StandardCharsets.UTF_8);
        assertTrue(content.contains("Exec=wine \"C:\\Program Files\\My App\\app.exe\""));
        assertTrue(shortcut.exists());
    }

    @Test
    public void freshContainerGetsNoDesktopShortcut() throws Exception {
        File root = Files.createTempDirectory("dex-fresh-container").toFile();
        File desktop = new File(root, "Desktop");
        assertTrue(desktop.mkdirs());

        ArrayList<File> links = new ArrayList<>();
        WineUtils.collectShortcutFiles(new File(root, "Start Menu"), System.currentTimeMillis(), links);
        assertEquals(0, links.size());
        assertFalse(new File(desktop, "Uninstall Apps.desktop").exists());
    }

    @Test
    public void collectsOnlyNewLinksRecursively() throws Exception {
        File root = Files.createTempDirectory("dex-start-menu").toFile();
        File nested = new File(root, "Programs/App");
        assertTrue(nested.mkdirs());
        File link = new File(nested, "app.lnk");
        assertTrue(link.createNewFile());
        assertTrue(link.setLastModified(200));
        File old = new File(root, "old.lnk");
        assertTrue(old.createNewFile());
        assertTrue(old.setLastModified(100));

        ArrayList<File> links = new ArrayList<>();
        WineUtils.collectShortcutFiles(root, 150, links);
        assertEquals(1, links.size());
        assertEquals(link, links.get(0));
    }
}
