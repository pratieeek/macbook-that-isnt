#!/usr/bin/env python3
import subprocess, re, os, time
state = os.path.expanduser("~/.jeeves-state")
proc = subprocess.Popen(
    ["dbus-monitor", "--session", "interface='org.freedesktop.Notifications',member='Notify'"],
    stdout=subprocess.PIPE, text=True, bufsize=1)
strings = []
last = 0
for line in proc.stdout:
    line = line.strip()
    if line.startswith('string "'):
        val = line[len('string "'):-1]
        strings.append(val)
        if len(strings) >= 3:
            app, _icon, summary = strings[0], strings[1], strings[2]
            strings = []
            now = time.time()
            if now - last < 2 or not summary:
                continue
            last = now
            msg = summary.replace("\n", " ")[:90]
            with open(state, "w") as f:
                f.write(f"reply|{app}: {msg}")
    elif "method call" in line:
        strings = []
