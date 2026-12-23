# MacBook-that-isn't 🍎

![License: MIT](https://img.shields.io/badge/License-MIT-violet.svg) ![GNOME 46](https://img.shields.io/badge/GNOME-46-blue.svg) ![Wayland](https://img.shields.io/badge/Wayland-ready-green.svg)

Turning an old Linux laptop (Zorin OS / GNOME 46, Wayland) into a MacBook-style machine — fast, secure, and fun. Built with an AI assistant (Jeeves, via Muse) in one morning.

## Screenshots

![Top bar with Dynamic Island](screenshots/topbar-island.png)

*Apple logo, glass Dynamic Island with music, date/time and battery — Mac menu bar style.*

## The transformation

### Look
- **WhiteSur-Dark** GTK theme + WhiteSur icons + McMojave cursors
- **Inter font** everywhere (SF Pro stand-in), JetBrains Mono for code
- **4K wallpaper** — dark violet/blue glow with flowing light ribbons (generated with PIL, see `wallpaper.py`)
- Window buttons on the **left** (traffic lights), desktop icons hidden
- Lock screen: WhiteSur GDM theme, blurred wallpaper, thin Inter clock, avatar

### Dock & Island
- **macOS Dock** extension — magnification, bounce on launch, blur, auto-hide, running indicators
- **Liquid Glass v2.0** — dock/topbar/island/control-center/menus/windows (`liquid-glass/`)
- **Dynamic Island** extension, enhanced:
  - Bigger spinning album art with accent ring, wave visualiser
  - Lives in the top bar so it never covers browser tabs
  - **Bluetooth battery fix** — waits for buds to report battery before toasting (`patches/bluetooth-battery.patch`)
  - **Click to open app** — click expanded island to focus Brave/YouTube/Spotify (`patches/click-to-open-app.patch`)
  - **Glass look** — semi-transparent, violet border, soft shadow (`patches/glass-island.patch`)
  - **AI assistant source** — shows listening/thinking/reply states (`island/jeeves.js`)
  - **Notification mirror** — every system notification pops in the island (`island/jeeves-notify.py`)
  - **Weather** — hourly toast (`island/jeeves-weather.sh`)
  - **Software Update** — daily check for system/security updates + new releases (`island/jeeves-update-check.sh`)
  - **Morning briefing** — daily 8 AM date + weather toast (`island/jeeves-briefing.sh`)
  - **Presence** — "Welcome home" / "Goodbye, be safe" when your phone joins/leaves Wi-Fi (`island/jeeves-presence.py`)

### Mac Settings app
- iOS-style settings page (`island/mac-settings.py`): battery health, island features, software update, Time Machine, system — live status cards.
- Boot chime generator (`island/boot-chime.py`) — Mac-style startup sound at login.

### Mac behaviours
- Spotlight-style launcher (Ulauncher, Ctrl+Space)
- Quick Look file previews (Sushi, Space in Files)
- Coverflow Alt-Tab, clipboard history, genie minimise (Magic Lamp), wobbly windows
- Time Machine-style daily backups (Déjà Dup)
- Siri-style hotkey: **Super+J** opens your AI assistant + island says "listening"

### Speed (old laptop rule: never slow it down)
- zram swap (2.9 GB, lz4), earlyoom, Docker socket-activated only
- Tracker indexer masked, GNOME Software autostart off
- Result: ~2 GB RAM used of 5.7 GB with everything running

### Security
- UFW default-deny, SSH key-only (no passwords, no root), fail2ban
- Unattended security updates, lock after 5 min idle

## Notes
- Settings/libadwaita apps keep their standard look — forcing the full GTK4 theme breaks them.
- Stage Manager extensions overlap left-side window buttons; not recommended with traffic lights.
- Extension code changes need log-out/in on Wayland.

## Credits
WhiteSur theme by vinceliuice, Dynamic Island by bjagetic, macOS Dock by vinnytherobot, Blur My Shell, Logo Menu, Just Perfection, and the GNOME community.

## License
MIT — see [LICENSE](LICENSE). Security notes: [SECURITY.md](SECURITY.md). Every script is short and readable; read before running.
- Dynamic Island device notifications: USB/mouse/keyboard connect/remove toasts
