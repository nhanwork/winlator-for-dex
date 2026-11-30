package com.winlator.xserver;

import android.util.SparseArray;

import com.winlator.core.Callback;
import com.winlator.xserver.events.SelectionClear;
import com.winlator.xserver.events.SelectionRequest;

public class SelectionManager implements XResourceManager.OnResourceLifecycleListener {
    private final SparseArray<Selection> selections = new SparseArray<>();
    private Callback<String> clipboardCallback;

    public SelectionManager(WindowManager windowManager) {
        windowManager.addOnResourceLifecycleListener(this);
    }

    public static class Selection {
        public Window owner;
        private XClient client;
    }

    public void setSelection(int atom, Window owner, XClient client, int timestamp) {
        Selection selection = getSelection(atom);
        if (selection.owner != null && (owner == null || selection.client != client)) {
            selection.client.sendEvent(new SelectionClear(timestamp, owner, atom));
        }
        selection.owner = owner;
        selection.client = client;

        if (atom == Atom.CLIPBOARD && owner != null) {
            client.sendEvent(new SelectionRequest(timestamp, owner, owner, atom, Atom.UTF8_STRING, Atom.WINLATOR_CLIPBOARD));
        }
    }

    public Selection getSelection(int atom) {
        Selection selection = selections.get(atom);
        if (selection != null) return selection;
        selection = new Selection();
        selections.put(atom, selection);
        return selection;
    }

    public void setClipboardCallback(Callback<String> callback) {
        clipboardCallback = callback;
    }

    public void onClipboardPropertyChanged(Window window, Property property) {
        if (property.name != Atom.WINLATOR_CLIPBOARD || property.type != Atom.UTF8_STRING) return;
        Selection selection = getSelection(Atom.CLIPBOARD);
        if (selection.owner != window || clipboardCallback == null) return;
        String text = property.toString();
        if (!text.isEmpty()) clipboardCallback.call(text);
    }

    @Override
    public void onFreeResource(XResource resource) {
        for (int i = 0; i < selections.size(); i++) {
            Selection selection = selections.valueAt(i);
            if (selection.owner == resource) selection.owner = null;
        }
    }
}
