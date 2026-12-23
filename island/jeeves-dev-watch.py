import subprocess,time
def devs():
 out=subprocess.check_output(["lsusb"],text=True)
 s={}
 for l in out.splitlines():
  if "root hub" in l: continue
  parts=l.split("ID ")[-1]
  s[parts]=l
 return s
prev=devs()
while True:
 time.sleep(2)
 cur=devs()
 for k in cur:
  if k not in prev:
   name=cur[k].split(" ",6)[-1] if len(cur[k].split())>6 else k
   open("/home/prateek/.jeeves-state","w").write(f"reply|Connected: {name[:60]}")
 for k in prev:
  if k not in cur:
   name=prev[k].split(" ",6)[-1] if len(prev[k].split())>6 else k
   open("/home/prateek/.jeeves-state","w").write(f"reply|Removed: {name[:60]}")
 prev=cur
