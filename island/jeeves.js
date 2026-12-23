import Gio from 'gi://Gio';
import GLib from 'gi://GLib';

// Jeeves activity indicator: watches ~/.jeeves-state, written by Jeeves over SSH
export class JeevesSource {
    constructor(island, settings) {
        this._island = island;
        this._settings = settings;
        this._last = '';
        const path = GLib.build_filenamev([GLib.get_home_dir(), '.jeeves-state']);
        this._file = Gio.File.new_for_path(path);
        this._monitor = this._file.monitor_file(Gio.FileMonitorFlags.NONE, null);
        this._monitor.connectObject('changed', () => this._check(), this);
    }
    destroy() {
        this._monitor.disconnectObject(this);
        this._monitor.cancel();
        this._monitor = null;
        this._file = null;
        this._island = null;
        this._settings = null;
    }
    _check() {
        let contents;
        try {
            [, contents] = this._file.load_contents(null);
        } catch (e) { return; }
        const text = new TextDecoder().decode(contents).trim();
        if (!text || text === this._last) return;
        this._last = text;
        const [state, ...rest] = text.split('|');
        const msg = rest.join('|').trim();
        const icon = Gio.ThemedIcon.new_from_names(['audio-input-microphone-symbolic', 'dialog-information-symbolic']);
        if (state === 'listening')
            this._island.toast(icon, msg || 'Jeeves is listening…', {color: '#a855f7', duration: 4000});
        else if (state === 'thinking')
            this._island.toast(icon, msg || 'Jeeves is thinking…', {color: '#a855f7', duration: 4000});
        else if (state === 'reply')
            this._island.toast(icon, msg || 'Jeeves replied', {color: '#a855f7', duration: 6000});
    }
}
