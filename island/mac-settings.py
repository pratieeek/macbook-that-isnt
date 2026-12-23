#!/usr/bin/env python3
"""Mac Settings — iOS-style settings for MacBook-that-isnt. Tailscale/LAN only."""
from http.server import BaseHTTPRequestHandler, HTTPServer
import subprocess, json, os
HOME = os.path.expanduser("~")
def run(cmd):
    try: return subprocess.check_output(cmd, shell=True, text=True, timeout=15).strip()
    except Exception: return ""
def svc_active(name):
    return run(f"systemctl --user is-active {name} 2>/dev/null") == "active"
def status():
    batt = run("upower -i $(upower -e | grep BAT) | grep -E 'percentage|capacity' | tr -s ' '")
    return {
        "battery": batt,
        "weather_timer": svc_active("jeeves-weather.timer"),
        "briefing_timer": svc_active("jeeves-briefing.timer"),
        "update_timer": svc_active("jeeves-update.timer"),
        "presence": svc_active("jeeves-presence"),
        "notify": svc_active("jeeves-notify"),
        "dashboard": svc_active("jeeves-dashboard"),
        "ram": run("free -h | awk 'NR==2{print $3\" / \"$2}'"),
        "uptime": run("uptime -p"),
        "updates": run("apt list --upgradable 2>/dev/null | grep -c upgradable"),
        "backup_size": run("du -sh ~/Backups 2>/dev/null | cut -f1"),
        "island_position": run("dconf read /org/gnome/shell/extensions/dynamic-island/position"),
    }
PAGE = """<!doctype html><html><head><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'>
<title>Mac Settings</title><style>
body{font-family:Inter,system-ui,sans-serif;background:#0b0b14;color:#eee;margin:0;padding:24px}
h1{font-size:28px} .card{background:rgba(255,255,255,.06);border:1px solid rgba(168,85,247,.35);border-radius:18px;padding:16px 20px;margin:12px 0}
.row{display:flex;justify-content:space-between;padding:10px 0;border-bottom:1px solid rgba(255,255,255,.08)}
.row:last-child{border:0} .on{color:#4ade80}.off{color:#f87171} small{color:#aaa}
</style></head><body><h1>⚙️ Mac Settings</h1><div id=app>Loading…</div>
<script>
fetch('/status').then(r=>r.json()).then(s=>{
 const yn=v=>v?'<span class=on>On</span>':'<span class=off>Off</span>';
 document.getElementById('app').innerHTML=`
 <div class=card><b>🔋 Battery</b><div class=row><span>Health / charge</span><small>${s.battery}</small></div></div>
 <div class=card><b>🏝️ Dynamic Island</b>
 <div class=row><span>Position</span><small>${s.island_position}</small></div>
 <div class=row><span>Notifications mirror</span>${yn(s.notify)}</div>
 <div class=row><span>Weather (hourly)</span>${yn(s.weather_timer)}</div>
 <div class=row><span>Morning briefing 8 AM</span>${yn(s.briefing_timer)}</div>
 <div class=row><span>Presence welcome/goodbye</span>${yn(s.presence)}</div></div>
 <div class=card><b>🔄 Software Update</b>
 <div class=row><span>Daily check 9 AM</span>${yn(s.update_timer)}</div>
 <div class=row><span>Updates waiting</span><small>${s.updates}</small></div></div>
 <div class=card><b>💾 Time Machine</b><div class=row><span>Backup size</span><small>${s.backup_size}</small></div></div>
 <div class=card><b>🖥️ System</b>
 <div class=row><span>RAM</span><small>${s.ram}</small></div>
 <div class=row><span>Uptime</span><small>${s.uptime}</small></div>
 <div class=row><span>Dashboard</span>${yn(s.dashboard)}</div></div>`;
});
</script></body></html>"""
class H(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/status":
            body = json.dumps(status()).encode(); ct = "application/json"
        else:
            body = PAGE.encode(); ct = "text/html"
        self.send_response(200); self.send_header("Content-Type", ct)
        self.send_header("Content-Length", str(len(body))); self.end_headers()
        self.wfile.write(body)
    def log_message(self, *a): pass
HTTPServer(("127.0.0.1", 8766), H).serve_forever()
