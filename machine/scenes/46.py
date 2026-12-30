# Nr. 46 – Massage: Massageliege mit Handtuchrolle, Ölflasche mit roter Pumpe
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ill import *

def kettlebell(cx, r, f=W):
    o = T(f"M{cx-0.52*r},{GY-r*1.55} Q{cx-0.6*r},{GY-r*2.45} {cx},{GY-r*2.45} Q{cx+0.6*r},{GY-r*2.45} {cx+0.52*r},{GY-r*1.55}", 0.25*r)
    o += P(f"M{cx-r*0.62},{GY} L{cx+r*0.62},{GY} Q{cx+r},{GY-r*0.2} {cx+r},{GY-r*0.95} A{r},{r} 0 0 0 {cx-r},{GY-r*0.95} Q{cx-r},{GY-r*0.2} {cx-r*0.62},{GY} Z", f)
    return o

def scene():
    o = ""
    # Liege
    o += RR(130, GY - 160, 20, 160, 5) + RR(470, GY - 160, 20, 160, 5)
    o += L(f"M150,{GY-60} L470,{GY-60}", w=6)
    o += RR(90, GY - 196, 440, 42, 14)
    # Handtuchrolle am Kopfende
    o += RR(110, GY - 238, 120, 44, 22, TD[1])
    o += L(f"M150,{GY-234} q-10,18 0,36 M190,{GY-234} q-10,18 0,36", w=4)
    # Ölflasche mit roter Pumpe
    o += RR(640, GY - 180, 84, 180, 20)
    o += RR(656, GY - 120, 52, 70, 6, TD[1])
    o += RR(664, GY - 206, 36, 28, 6, R) + L(f"M682,{GY-206} L682,{GY-236} L716,{GY-236}", R, 8)
    return o
