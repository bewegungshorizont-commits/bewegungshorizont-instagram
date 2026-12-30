# Nr. 54 – Laufen und Knie: abgefahrener Autoreifen neben einem Laufschuh mit roter Lasche
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ill import *

import math
def scene():
    cx, cy, r = 300, GY - 140, 140
    o = C(cx, cy, r, TD[0])
    for k in range(18):
        a = math.radians(k * 20)
        o += L(f"M{cx+math.cos(a)*(r-26):.1f},{cy+math.sin(a)*(r-26):.1f} L{cx+math.cos(a)*(r-4):.1f},{cy+math.sin(a)*(r-4):.1f}", w=5)
    o += C(cx, cy, 82) + C(cx, cy, 34, TD[0])
    for k in range(5):
        a = math.radians(k * 72 - 90)
        o += C(cx + math.cos(a) * 58, cy + math.sin(a) * 58, 7, A, A, 2)
    o += sneaker(560, s=1.05)
    return o
