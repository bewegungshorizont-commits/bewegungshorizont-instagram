# Nr. 52 – Osteoporose: große Kettlebell, Stapel Hantelscheiben, oberste rot
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ill import *

def kettlebell(cx, r, f=W):
    o = T(f"M{cx-0.52*r},{GY-r*1.55} Q{cx-0.6*r},{GY-r*2.45} {cx},{GY-r*2.45} Q{cx+0.6*r},{GY-r*2.45} {cx+0.52*r},{GY-r*1.55}", 0.25*r)
    o += P(f"M{cx-r*0.62},{GY} L{cx+r*0.62},{GY} Q{cx+r},{GY-r*0.2} {cx+r},{GY-r*0.95} A{r},{r} 0 0 0 {cx-r},{GY-r*0.95} Q{cx-r},{GY-r*0.2} {cx-r*0.62},{GY} Z", f)
    return o

def scene():
    o = kettlebell(300, 104)
    o += T(f"M650,{GY-40} L650,{GY-236}", 22)
    for i, (w, f) in enumerate([(300, W), (250, W), (200, R)]):
        y = GY - 48 * (i + 1)
        o += RR(650 - w / 2, y, w, 48, 12, f)
        o += L(f"M{650-w/2+20},{y+24} L{650-24},{y+24} M{650+24},{y+24} L{650+w/2-20},{y+24}", W if f == R else TD[1], 5)
    o += RR(636, GY - 244, 28, 22, 6)
    return o
