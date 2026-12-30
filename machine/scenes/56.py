# Nr. 56 – Rumpf: flache Trainingsmatte mit rotem Medizinball, Pilates-Ring
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ill import *

def scene():
    o = RR(110, GY - 22, 470, 22, 11, TD[2])
    cx, cy, r = 330, GY - 22 - 98, 98
    o += C(cx, cy, r, R)
    o += L(f"M{cx-r+8},{cy} Q{cx},{cy+34} {cx+r-8},{cy}", W, 6) + L(f"M{cx},{cy-r+8} Q{cx-36},{cy} {cx},{cy+r-8}", W, 6)
    rc, rr = 740, 104
    ring = f"M{rc-rr},{GY-114} a{rr},{rr} 0 1,0 {2*rr},0 a{rr},{rr} 0 1,0 {-2*rr},0"
    o += L(ring, A, 30) + L(ring, W, 18)
    o += RR(rc - rr - 26, GY - 140, 34, 52, 12) + RR(rc + rr - 8, GY - 140, 34, 52, 12)
    return o
