# Nr. 37 – Arthrose: Gewichtsmanschette (rot) und Stepper mit Schuh
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ill import *

def scene():
    x0 = 70
    cuff = RR(x0, GY - 72, 300, 72, 36, R)
    seg = "".join(L(f"M{x0 + 60 * i},{GY - 66} L{x0 + 60 * i},{GY - 6}", w=6) for i in range(1, 5))
    strap = RR(x0 + 290, GY - 46, 150, 38, 10, W) + RR(x0 + 388, GY - 49, 58, 44, 8, TD[1])
    sx, top = 520, GY - 132
    step = (RR(sx + 34, top + 44, 72, 88, 8, W) + RR(sx + 290, top + 44, 72, 88, 8, W)
            + RR(sx, top, 396, 46, 12, W))
    shoe = sneaker(sx + 80, gy=top, s=1.1, red_tab=False)
    return cuff + seg + strap + step + shoe
