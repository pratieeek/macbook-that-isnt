#!/usr/bin/env python3
"""Mac Settings — iOS-style categories. Tailscale/LAN only."""
from http.server import BaseHTTPRequestHandler, HTTPServer
import subprocess, json, os
def run(cmd):
    try: return subprocess.check_output(cmd, shell=True, text=True, timeout=15).strip()
    except Exception: return ""
def svc(name): return run(f"systemctl --user is-active {name} 2>/dev/null")=="active"
def status():
    return {
      "battery": run("upower -i $(upower -e | grep BAT) | grep -E 'percentage|capacity' | tr -s ' '"),
      "weather_timer": svc("jeeves-weather.timer"), "briefing_timer": svc("jeeves-briefing.timer"),
      "update_timer": svc("jeeves-update.timer"), "presence": svc("jeeves-presence"),
      "notify": svc("jeeves-notify"), "dashboard": svc("jeeves-dashboard"),
      "ram": run("free -h | awk 'NR==2{print $3\" / \"$2}'"), "uptime": run("uptime -p"),
      "updates": run("apt list --upgradable 2>/dev/null | grep -c upgradable"),
      "backup_size": run("du -sh ~/Backups 2>/dev/null | cut -f1"),
      "island_position": run("dconf read /org/gnome/shell/extensions/dynamic-island/position"),
      "wifi": run("nmcli -t -f active,ssid,signal dev wifi 2>/dev/null | grep yes"),
      "volume": run("wpctl get-volume @DEFAULT_AUDIO_SINK@ 2>/dev/null"),
      "disk": run("df -h / | awk 'NR==2{print $3\" / \"$2\" (\"$5\" used)\"}'"),
      "weather": run("curl -s 'https://wttr.in/Ballia?format=%t+%C' --max-time 10"),
      "kernel": run("uname -r"), "hostname": run("hostname"),
      "os": run("grep PRETTY_NAME /etc/os-release | cut -d= -f2 | tr -d '\"'"),
      "cpu": run("grep -m1 'model name' /proc/cpuinfo | cut -d: -f2 | xargs"),
      "batt_detail": run("upower -i $(upower -e | grep BAT) | grep -E 'state:|energy:|energy-full:|energy-full-design:|voltage:' | tr -s ' '"),
      "ip": run("ip -brief addr show wlo1 | awk '{print $3}'"),
      "gateway": run("ip route | awk '/default/{print $3}'"),
    }
PAGE = r"""<!doctype html><html><head><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'>
<title>Mac Settings</title><style>
*{box-sizing:border-box}body{font-family:-apple-system,Inter,system-ui,sans-serif;background:#000;color:#fff;margin:0;display:flex;min-height:100vh}
#side{width:300px;background:#1c1c1e;padding:20px 12px;border-right:1px solid #333}
#side h1{font-size:26px;margin:6px 10px 16px}
.cat{display:flex;gap:12px;align-items:center;padding:10px;border-radius:12px;cursor:pointer}
.cat:hover,.cat.sel{background:#2c2c2e}.ico{width:32px;height:32px;border-radius:8px;display:grid;place-items:center;font-size:17px}
#main{flex:1;padding:28px;max-width:760px;animation:fade .25s ease}@keyframes fade{from{opacity:0;transform:translateY(6px)}to{opacity:1}}#main h2{font-size:30px;margin:0 0 18px}
.card{background:#1c1c1e;border-radius:16px;padding:6px 18px;margin:14px 0}
.row{display:flex;justify-content:space-between;align-items:center;padding:13px 0;border-bottom:1px solid #2c2c2e}
.row:last-child{border:0}small{color:#98989f;text-align:right}
.tgl{width:52px;height:32px;border-radius:999px;border:0;cursor:pointer;position:relative;background:#39393d;transition:.2s}
.tgl.on{background:#30d158}.tgl:after{content:'';position:absolute;top:2px;left:2px;width:28px;height:28px;border-radius:50%;background:#fff;transition:.2s}
.tgl.on:after{left:22px}
@media(max-width:700px){#side{width:86px}#side h1,.cat span{display:none}}
</style></head><body>
<div id=side><h1>Settings</h1><input id=q placeholder="Search" oninput="filterCats(this.value)" style="width:100%;padding:9px 12px;border-radius:10px;border:0;background:#2c2c2e;color:#fff;margin-bottom:12px"><div id=cats></div></div>
<div id=main><h2 id=title>General</h2><div id=body>Loading…</div></div>
<script>
let S={};
const yn=(v,svc)=>`<button class="tgl ${v?'on':''}" onclick="fetch('/toggle?svc=${svc}',{method:'POST'}).then(load)"></button>`;
const row=(a,b)=>`<div class=row><span>${a}</span><small>${b}</small></div>`;
const CATS=[
 ['⚙️','#8e8e93','General',()=>`<div class=card>${row('Name',S.hostname)}${row('OS',S.os)}${row('Kernel',S.kernel)}${row('Uptime',S.uptime)}</div>`],
 ['ℹ️','#0a84ff','About',()=>`<div class=card>${row('Model','MacBook-that-isnt')}${row('Chip',S.cpu)}${row('Memory',S.ram)}${row('Storage',S.disk)}</div>`],
 ['🔄','#ff453a','Software Update',()=>`<div class=card>${row('Daily check 9 AM',yn(S.update_timer,'jeeves-update.timer'))}${row('Updates waiting',S.updates||'0')}</div>`],
 ['🏝️','#bf5af2','Dynamic Island',()=>`<div class=card>${row('Position',S.island_position)}${row('Notifications mirror',yn(S.notify,'jeeves-notify'))}${row('Weather hourly',yn(S.weather_timer,'jeeves-weather.timer'))}${row('Morning briefing',yn(S.briefing_timer,'jeeves-briefing.timer'))}${row('Presence welcome/goodbye',yn(S.presence,'jeeves-presence'))}</div>`],
 ['📶','#0a84ff','Wi-Fi',()=>`<div class=card>${row('Network',S.wifi)}${row('IP address',S.ip)}${row('Router',S.gateway)}${row('Weather',S.weather+' Ballia')}</div><div class=card>${row('Presence welcome/goodbye',yn(S.presence,'jeeves-presence'))}</div>`],
 ['🔊','#ff9f0a','Sound',()=>`<div class=card>${row('Output volume',S.volume)}<div class=row><span>Volume</span><input type=range min=0 max=100 value=50 onchange="fetch('/set?vol='+this.value,{method:'POST'}).then(load)" style='width:220px;accent-color:#30d158'></div></div>`],
 ['🖼️','#ff6482','Wallpaper',()=>`<div class=card><div class=row><span>4K Glow</span><button onclick="fetch('/set?wall=4k',{method:'POST'}).then(load)" style='background:#0a84ff;color:#fff;border:0;border-radius:8px;padding:7px 16px;cursor:pointer'>Apply</button></div><div class=row><span>Violet Glow</span><button onclick="fetch('/set?wall=violet',{method:'POST'}).then(load)" style='background:#0a84ff;color:#fff;border:0;border-radius:8px;padding:7px 16px;cursor:pointer'>Apply</button></div></div>`],
 ['🔋','#30d158','Battery',()=>`<div class=card>${row('Charge / health',S.battery.replace(/\n/g,' · '))}<div class=row><span>Health bar</span><div style='width:220px;height:12px;background:#2c2c2e;border-radius:6px;overflow:hidden'><div style='width:79%;height:100%;background:#30d158'></div></div></div>${S.batt_detail.split('\n').map(l=>row(l.split(':')[0].trim(),l.split(':').slice(1).join(':').trim())).join('')}</div><div class=card>${row('Optimised charging','On (5-min idle lock)')}${row('Low Power Mode','earlyoom guard active')}</div>`],
 ['💾','#64d2ff','Time Machine',()=>`<div class=card>${row('Backup size',S.backup_size)}${row('Schedule','Daily, 30 days kept')}</div>`],
 ['🖥️','#5e5ce6','System',()=>`<div class=card>${row('RAM',S.ram)}${row('Disk',S.disk)}${row('Dashboard',S.dashboard?'On':'Off')}</div>`],
];
let cur=0;
function render(){
 document.getElementById('cats').innerHTML=CATS.map((c,i)=>`<div class="cat ${i==cur?'sel':''}" onclick="cur=${i};render()"><div class=ico style="background:${c[1]}">${c[0]}</div><span>${c[2]}</span></div>`).join('');
 document.getElementById('title').textContent=CATS[cur][2];
 document.getElementById('body').innerHTML=CATS[cur][3]();
}
function load(){fetch('/status').then(r=>r.json()).then(s=>{S=s;render()})}
function filterCats(q){q=q.toLowerCase();document.querySelectorAll('.cat').forEach((el,i)=>{el.style.display=CATS[i][2].toLowerCase().includes(q)?'flex':'none'})}
load(); setInterval(load,30000);
</script></body></html>"""
class H(BaseHTTPRequestHandler):
    def do_POST(self):
        from urllib.parse import urlparse, parse_qs
        svc_name = parse_qs(urlparse(self.path).query).get("svc",[""])[0]
        allowed={"jeeves-weather.timer","jeeves-briefing.timer","jeeves-update.timer","jeeves-presence","jeeves-notify"}
        vol = parse_qs(urlparse(self.path).query).get("vol",[""])[0]
        if vol.isdigit() and 0 <= int(vol) <= 100:
            run(f"wpctl set-volume @DEFAULT_AUDIO_SINK@ {int(vol)/100:.2f}")
        wall = parse_qs(urlparse(self.path).query).get("wall",[""])[0]
        walls = {"4k":"jeeves-wallpaper-4k.jpg","violet":"jeeves-wallpaper.png"}
        if wall in walls:
            f = f"file:///home/prateek/Pictures/{walls[wall]}"
            run(f"gsettings set org.gnome.desktop.background picture-uri '{f}'")
            run(f"gsettings set org.gnome.desktop.background picture-uri-dark '{f}'")
            run(f"gsettings set org.gnome.desktop.screensaver picture-uri '{f}'")
        if svc_name in allowed:
            on = svc(svc_name)
            if svc_name.endswith(".timer"):
                run(f"systemctl --user {'disable --now' if on else 'enable --now'} {svc_name}")
            else:
                run(f"systemctl --user {'stop' if on else 'start'} {svc_name}")
        body=json.dumps(status()).encode()
        self.send_response(200);self.send_header("Content-Type","application/json")
        self.send_header("Content-Length",str(len(body)));self.end_headers();self.wfile.write(body)
    def do_GET(self):
        if self.path=="/status":
            body=json.dumps(status()).encode();ct="application/json"
        else:
            body=PAGE.encode();ct="text/html"
        self.send_response(200);self.send_header("Content-Type",ct)
        self.send_header("Content-Length",str(len(body)));self.end_headers();self.wfile.write(body)
    def log_message(self,*a):pass
HTTPServer(("127.0.0.1",8766),H).serve_forever()
