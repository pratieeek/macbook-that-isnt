#!/bin/bash
# Hourly weather toast in the Dynamic Island. Set your city:
CITY="Ballia"
w=$(curl -s "https://wttr.in/${CITY}?format=%t+%C" --max-time 15)
[ -n "$w" ] && echo "reply|Weather: $w in $CITY" > ~/.jeeves-state
