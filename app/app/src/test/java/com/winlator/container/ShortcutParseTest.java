package com.winlator.container;

import static org.junit.Assert.assertEquals;

import org.junit.Test;

public class ShortcutParseTest {
    @Test
    public void parsesQuotedDosPathWithSpaces() {
        assertEquals("C:\\Program Files\\DeX Apps\\app.exe", Shortcut.parseExecPath("wine \"C:\\Program Files\\DeX Apps\\app.exe\""));
    }

    @Test
    public void skipsEmptyStartArgument() {
        assertEquals("C:\\Program Files\\app.exe", Shortcut.parseExecPath("wine start.exe \"\" \"C:\\Program Files\\app.exe\""));
    }

    @Test
    public void keepsLinkPath() {
        assertEquals("C:\\Start Menu\\app.lnk", Shortcut.parseExecPath("wine \"C:\\Start Menu\\app.lnk\""));
    }
}
