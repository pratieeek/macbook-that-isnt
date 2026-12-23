#!/bin/bash
# MacBook-that-isn't installer — GNOME 46 / Wayland (Zorin OS, Ubuntu 24.04+)
set -e
echo "🍎 MacBook-that-isn't installer"
echo "This sets: window buttons left, Inter font, 4K wallpaper, island extras."
read -p "Continue? [y/N] " ok; [ "$ok" = "y" ] || exit 0

# 1. Traffic-light window buttons (left)
gsettings set org.gnome.desktop.wm.preferences button-layout 'close,minimize,maximize:'
# 2. Fonts (install Inter + JetBrains Mono from your distro if missing)
gsettings set org.gnome.desktop.interface font-name 'Inter 11'
gsettings set org.gnome.desktop.interface document-font-name 'Inter 11'
gsettings set org.gnome.desktop.interface monospace-font-name 'JetBrains Mono 11'
gsettings set org.gnome.desktop.wm.preferences titlebar-font 'Inter Bold 11'
# 3. 4K wallpaper
python3 wallpaper.py
gsettings set org.gnome.desktop.background picture-uri "file://$HOME/Pictures/jeeves-wallpaper-4k.jpg"
gsettings set org.gnome.desktop.background picture-uri-dark "file://$HOME/Pictures/jeeves-wallpaper-4k.jpg"
gsettings set org.gnome.desktop.screensaver picture-uri "file://$HOME/Pictures/jeeves-wallpaper-4k.jpg"
# 4. Island extras (needs Dynamic Island extension installed first)
ISLAND="$HOME/.local/share/gnome-shell/extensions/dynamic-island@bjagetic"
if [ -d "$ISLAND" ]; then
  cp island/jeeves.js "$ISLAND/sources/jeeves.js"
  echo "Island AI source copied. Add JeevesSource import to extension.js (see TUTORIAL.md)."
else
  echo "Dynamic Island not found — install it from extensions.gnome.org first."
fi
mkdir -p "$HOME/.local/bin"
cp island/jeeves-notify.py island/jeeves-weather.sh "$HOME/.local/bin/"
chmod +x "$HOME/.local/bin/jeeves-notify.py" "$HOME/.local/bin/jeeves-weather.sh"
touch "$HOME/.jeeves-state"
echo "✅ Done. Log out and back in (Wayland), then follow TUTORIAL.md for theme/dock/island."
