# Security

This project is fully open source (MIT). Every script is short and readable —
please read before running, as with any installer.

## What the code does
- `install.sh` — sets GNOME settings (window buttons, fonts, wallpaper),
  generates a wallpaper locally with PIL, copies island helper files.
  No network access except none at all. Asks before doing anything.
- `island/jeeves.js` — watches `~/.jeeves-state` and shows toasts in the
  Dynamic Island. No network, no data collection.
- `island/jeeves-notify.py` — listens on your local D-Bus session for
  notification summaries and writes them to `~/.jeeves-state`. Local only,
  nothing leaves your machine.
- `island/jeeves-presence.py` — checks ARP table for your phone IP locally. No network beyond a LAN ping.
- `island/jeeves-weather.sh` — fetches weather for a city you set from
  wttr.in over HTTPS. That is the only network call in the project.
- `wallpaper.py` — generates an image locally. No network.

## What it never does
- No telemetry, analytics, or tracking
- No passwords, tokens, or credentials anywhere
- No sudo required
- No changes outside your home directory and GNOME user settings

## Reporting issues
Open a GitHub issue. If you find a security problem, please describe it there.
