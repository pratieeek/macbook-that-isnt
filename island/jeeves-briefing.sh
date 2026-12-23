#!/bin/bash
# Daily morning briefing island toast (systemd timer, 08:00)
CITY="Ballia"
w=$(curl -s "https://wttr.in/${CITY}?format=%t+%C" --max-time 15)
d=$(date "+%a %d %b")
echo "reply|Good morning ☀️ $d · $w in $CITY" > ~/.jeeves-state
