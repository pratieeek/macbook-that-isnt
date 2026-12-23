# Tutorial — apply everything, step by step

Tested on Zorin OS 18.2 / GNOME 46 / Wayland. Works on Ubuntu 24.04+ with GNOME.
Rule #1: on Wayland, log out/in after installing any shell extension.

## 1. Theme (WhiteSur)
```bash
git clone https://github.com/vinceliuice/WhiteSur-gtk-theme.git
cd WhiteSur-gtk-theme
./install.sh -c Dark -t default --round
# If the installer stalls, extract release/WhiteSur-Dark.tar.xz into ~/.themes/
```
Icons: WhiteSur-icon-theme. Cursors: McMojave-cursors. Apply in GNOME Tweaks.
Do NOT force the GTK4 stylesheet on libadwaita apps (Settings goes blank).

## 2. Dock + Island + friends (extensions.gnome.org)
Install: macOS Dock, Dynamic Island, Blur My Shell, Logo Menu, Just Perfection,
Coverflow Alt-Tab, Clipboard History, Compiz wobbly windows, Magic Lamp (Zorin).
Dock tips: icon size ~44, magnification on, auto-hide, running apps shown.
Island tips: position = panel-center-left (never covers browser tabs),
bigger album art, accent ring, wave visualiser.

## 3. Run the installer from this repo
```bash
git clone https://github.com/pratieeek/macbook-that-isnt.git
cd macbook-that-isnt
./install.sh
```
Sets traffic lights, fonts, generates + applies the 4K wallpaper, copies island extras.

## 4. Island extras
- AI source: copy `island/jeeves.js` into the island's `sources/`, then in
  `extension.js` add the import and `JeevesSource` to the SOURCES list.
  Write `listening|msg`, `thinking|msg`, `reply|msg` to `~/.jeeves-state` to toast.
- Notifications: run `jeeves-notify.py` as a systemd user service.
- Weather: set CITY in `jeeves-weather.sh`, run hourly via systemd timer.
- Presence: set your phone IP in `jeeves-presence.py`, run as systemd user service.
- Glass look + Bluetooth battery fix: see `patches/`.

## 5. Siri hotkey
Settings → Keyboard → Custom shortcut: Super+J →
`bash -c 'echo "listening|Assistant is listening…" > ~/.jeeves-state; xdg-open https://muse.ai'`

## 6. Speed + security
zram swap, earlyoom, mask Tracker, Docker socket-only, UFW default-deny,
SSH key-only + fail2ban, unattended-upgrades, lock after 5 min idle.
Daily backups with Déjà Dup (Time Machine style).

## 7. Verify
Log out/in. Play music (island), connect earbuds (battery toast),
press Super+J (listening toast), Space in Files (Quick Look).
