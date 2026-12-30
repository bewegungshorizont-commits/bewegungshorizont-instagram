# Nr. 61 – Wackeln: Balance-Halbkugel mit roter Kuppel, Kettlebell
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ill import *

def kettlebell(cx, r, f=W):
    o = T(f"M{cx-0.52*r},{GY-r*1.55} Q{cx-0.6*r},{GY-r*2.45} {cx},{GY-r*2.45} Q{cx+0.6*r},{GY-r*2.45} {cx+0.52*r},{GY-r*1.55}", 0.25*r)
    o += P(f"M{cx-r*0.62},{GY} L{cx+r*0.62},{GY} Q{cx+r},{GY-r*0.2} {cx+r},{GY-r*0.95} A{r},{r} 0 0 0 {cx-r},{GY-r*0.95} Q{cx-r},{GY-r*0.2} {cx-r*0.62},{GY} Z", f)
    return o

def scene():
    o = RR(130, GY - 30, 320, 30, 12)
    o += P(f"M150,{GY-30} A140,128 0 0 1 430,{GY-30} Z", R)
    o += L(f"M196,{GY-74} Q290,{GY-150} 384,{GY-74}", W, 5)
    o += kettlebell(690, 100)
    return o
