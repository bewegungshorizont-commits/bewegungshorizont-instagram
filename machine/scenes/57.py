# Nr. 57 – Nüchtern: aufgehende Sonne, leere Müslischale mit Löffel, Laufschuh mit roter Lasche
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ill import *

def scene():
    o = ""
    for k, (dx, dy) in enumerate([(-150, -20), (-118, -100), (-50, -152), (50, -152), (118, -100), (150, -20)]):
        o += L(f"M{160+dx*0.78:.1f},{GY+dy*0.78:.1f} L{160+dx:.1f},{GY+dy:.1f}", w=6)
    o += P(f"M58,{GY} A102,102 0 0 1 262,{GY} Z")
    o += L(f"M528,{GY-136} L612,{GY-300}", A, 26) + L(f"M528,{GY-136} L612,{GY-300}", W, 14)
    o += P(f"M360,{GY-150} L600,{GY-150} Q588,{GY-30} 480,{GY-28} Q372,{GY-30} 360,{GY-150} Z")
    o += E(480, GY - 150, 120, 16, TD[0])
    o += RR(440, GY - 30, 80, 30, 8)
    o += sneaker(650, s=0.9)
    return o
