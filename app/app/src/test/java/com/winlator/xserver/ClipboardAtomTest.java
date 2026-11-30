package com.winlator.xserver;

import static org.junit.Assert.assertEquals;

import org.junit.Test;

import java.nio.charset.StandardCharsets;

public class ClipboardAtomTest {
    @Test
    public void clipboardAtomsAreStable() {
        assertEquals(Atom.CLIPBOARD, Atom.getId("CLIPBOARD"));
        assertEquals(Atom.UTF8_STRING, Atom.getId("UTF8_STRING"));
        assertEquals(Atom.WINLATOR_CLIPBOARD, Atom.getId("WINLATOR_CLIPBOARD"));
        assertEquals("CLIPBOARD", Atom.getName(Atom.CLIPBOARD));
    }

    @Test
    public void utf8ClipboardPropertyKeepsVietnameseText() {
        String text = "Xin chào DeX";
        Property property = new Property(
            Atom.WINLATOR_CLIPBOARD,
            Atom.UTF8_STRING,
            Property.Format.BYTE_ARRAY,
            text.getBytes(StandardCharsets.UTF_8)
        );
        assertEquals(text, property.toString());
    }
}
