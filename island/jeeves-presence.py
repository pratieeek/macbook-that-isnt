#!/usr/bin/env python3
"""Welcome-home / goodbye island toasts when your phone joins/leaves Wi-Fi.
Set IP to your phone's LAN address (find it by toggling phone Wi-Fi and
watching `ip neigh`). Uses ARP presence because phones ignore ping asleep."""
import subprocess, time, os
IP = "192.168.1.19"  # <-- your phone's IP
state_file = os.path.expanduser("~/.jeeves-state")
def toast(msg):
    with open(state_file, "w") as f:
        f.write(f"reply|{msg}")
def present():
    subprocess.run(["ping","-c1","-W1",IP], capture_output=True)
    out = subprocess.run(["ip","neigh","show",IP], capture_output=True, text=True).stdout
    return "REACHABLE" in out or "DELAY" in out or ("STALE" in out and "lladdr" in out)
was = present(); misses = 0
while True:
    now = present()
    if now and not was:
        toast("Welcome home 🏠"); was = True; misses = 0
    elif not now and was:
        misses += 1
        if misses >= 3:
            toast("Goodbye, be safe 👋"); was = False; misses = 0
    else:
        misses = 0
    time.sleep(30)
