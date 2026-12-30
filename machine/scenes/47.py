# Nr. 47 – Beweglichkeit: gerollte Matte, Kettlebell, rotes Widerstandsband
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ill import *

def kettlebell(cx, r, f=W):
    o = T(f"M{cx-0.52*r},{GY-r*1.55} Q{cx-0.6*r},{GY-r*2.45} {cx},{GY-r*2.45} Q{cx+0.6*r},{GY-r*2.45} {cx+0.52*r},{GY-r*1.55}", 0.25*r)
    o += P(f"M{cx-r*0.62},{GY} L{cx+r*0.62},{GY} Q{cx+r},{GY-r*0.2} {cx+r},{GY-r*0.95} A{r},{r} 0 0 0 {cx-r},{GY-r*0.95} Q{cx-r},{GY-r*0.2} {cx-r*0.62},{GY} Z", f)
    return o

def scene():
    o = ""
    # gerollte Matte (liegt), Stirnseite mit Spirale
    o += RR(120, GY - 112, 340, 112, 56, TD[2])
    o += C(176, GY - 56, 56)
    o += L(f"M176,{GY-56} m-8,0 a8,8 0 1 1 16,0 a20,20 0 1 1 -40,0 a32,32 0 1 1 64,0 a44,44 0 1 1 -88,0", w=4)
    # Kettlebell
    o += kettlebell(590, 70)
    # rotes Band liegt flach
    o += E(790, GY - 14, 90, 14, "none", R, 9)
    return o
