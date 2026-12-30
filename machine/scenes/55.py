# Nr. 55 – Frauen und Krafttraining: stehende Hantelscheibe, rote Kurzhantel
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ill import *

def scene():
    cx, cy = 320, GY - 132
    o = C(cx, cy, 132) + C(cx, cy, 98, TD[1]) + C(cx, cy, 70) + C(cx, cy, 24, TD[1])
    o += RR(cx - 40, cy - 116, 80, 16, 8, W, A, 5)
    o += dumbbell(660, GY - 46, 270, 92, 36, f=R)
    return o
