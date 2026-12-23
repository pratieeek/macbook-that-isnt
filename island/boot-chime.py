#!/usr/bin/env python3
"""Generate a Mac-style boot chime wav; play at login via autostart."""
import wave, struct, math, os
os.makedirs(os.path.expanduser("~/.local/share/sounds"), exist_ok=True)
sr=44100; dur=2.2; notes=[523.25,659.25,783.99,1046.5]; frames=[]
for i in range(int(sr*dur)):
    t=i/sr; v=0
    for j,f in enumerate(notes):
        start=j*0.18
        if t>=start:
            v+=math.sin(2*math.pi*f*(t-start))*math.exp(-(t-start)*2.2)*0.22
    frames.append(struct.pack("<h", int(max(-1,min(1,v))*32767)))
w=wave.open(os.path.expanduser("~/.local/share/sounds/jeeves-chime.wav"),"wb")
w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
w.writeframes(b"".join(frames)); w.close()
print("chime-made")
