# Nr. 60 – HIIT im Alter: Stoppuhr mit rotem Startknopf, Trinkflasche, gefaltetes Handtuch
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ill import *

import math
def scene():
    cx, cy, r = 300, GY - 136, 132
    o = L(f"M{cx},{cy-r} L{cx},{cy-r-26}", w=10) + RR(cx - 28, cy - r - 50, 56, 26, 8)
    o += L(f"M{cx+86},{cy-86} L{cx+104},{cy-104}", w=12)
    o += G(RR(-18, -13, 36, 26, 7, R), cx + 112, cy - 112, rot=45)
    o += C(cx, cy, r) + C(cx, cy, r - 24, TD[0])
    for k in range(12):
        a = math.radians(k * 30)
        o += L(f"M{cx+math.cos(a)*(r-40):.1f},{cy+math.sin(a)*(r-40):.1f} L{cx+math.cos(a)*(r-56):.1f},{cy+math.sin(a)*(r-56):.1f}", w=5)
    o += L(f"M{cx},{cy} L{cx+54},{cy-50}", w=7) + C(cx, cy, 9, A, A, 2)
    o += RR(560, GY - 30, 150, 30, 8) + RR(570, GY - 56, 130, 26, 8) + RR(580, GY - 80, 110, 24, 8)
    o += RR(760, GY - 250, 92, 250, 30) + RR(776, GY - 290, 60, 44, 10) + RR(760, GY - 170, 92, 60, 0, TD[0])
    return o
