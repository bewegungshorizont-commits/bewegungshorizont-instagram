# Nr. 50 – Faszienrolle mit Noppen, roter Massageball
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ill import *

def kettlebell(cx, r, f=W):
    o = T(f"M{cx-0.52*r},{GY-r*1.55} Q{cx-0.6*r},{GY-r*2.45} {cx},{GY-r*2.45} Q{cx+0.6*r},{GY-r*2.45} {cx+0.52*r},{GY-r*1.55}", 0.25*r)
    o += P(f"M{cx-r*0.62},{GY} L{cx+r*0.62},{GY} Q{cx+r},{GY-r*0.2} {cx+r},{GY-r*0.95} A{r},{r} 0 0 0 {cx-r},{GY-r*0.95} Q{cx-r},{GY-r*0.2} {cx-r*0.62},{GY} Z", f)
    return o

def scene():
    o = ""
    # Rolle liegt
    o += RR(120, GY - 140, 400, 140, 24)
    for i in range(6):
        for j in range(2):
            o += RR(170 + i * 56, GY - 116 + j * 56, 30, 30, 8, TD[2], A, 4)
    o += E(120, GY - 70, 34, 70, TD[2])
    o += E(120, GY - 70, 14, 30, W)
    # Massageball
    o += C(680, GY - 56, 56, R)
    o += C(662, GY - 74, 5, W, W, 1) + C(696, GY - 60, 5, W, W, 1) + C(670, GY - 38, 5, W, W, 1)
    return o
