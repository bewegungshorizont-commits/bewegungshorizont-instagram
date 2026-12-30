# Nr. 45 – Ausdauer und Kraft: Ergometer mit rotem Sattel, Kurzhantel
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ill import *

def kettlebell(cx, r, f=W):
    o = T(f"M{cx-0.52*r},{GY-r*1.55} Q{cx-0.6*r},{GY-r*2.45} {cx},{GY-r*2.45} Q{cx+0.6*r},{GY-r*2.45} {cx+0.52*r},{GY-r*1.55}", 0.25*r)
    o += P(f"M{cx-r*0.62},{GY} L{cx+r*0.62},{GY} Q{cx+r},{GY-r*0.2} {cx+r},{GY-r*0.95} A{r},{r} 0 0 0 {cx-r},{GY-r*0.95} Q{cx-r},{GY-r*0.2} {cx-r*0.62},{GY} Z", f)
    return o

def scene():
    o = ""
    # Ergometer
    o += RR(110, GY - 20, 300, 20, 8)
    o += T(f"M180,{GY-20} L210,{GY-150} L330,{GY-240}", 16)
    o += T(f"M210,{GY-150} L170,{GY-290}", 14)
    o += RR(130, GY - 304, 90, 20, 9)
    o += C(200, GY - 96, 62) + C(200, GY - 96, 14, TD[0])
    o += L(f"M200,{GY-96} l40,-30 M200,{GY-96} l-44,-18 M200,{GY-96} l8,48", w=4)
    o += RR(290, GY - 262, 104, 24, 11, R)   # Sattel
    # Kurzhantel
    o += dumbbell(670, GY - 45, L_=230)
    return o
