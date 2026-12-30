# Nr. 49 – Schritte: Smartwatch mit rotem Fortschrittsring, zwei Turnschuhe
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ill import *

def kettlebell(cx, r, f=W):
    o = T(f"M{cx-0.52*r},{GY-r*1.55} Q{cx-0.6*r},{GY-r*2.45} {cx},{GY-r*2.45} Q{cx+0.6*r},{GY-r*2.45} {cx+0.52*r},{GY-r*1.55}", 0.25*r)
    o += P(f"M{cx-r*0.62},{GY} L{cx+r*0.62},{GY} Q{cx+r},{GY-r*0.2} {cx+r},{GY-r*0.95} A{r},{r} 0 0 0 {cx-r},{GY-r*0.95} Q{cx-r},{GY-r*0.2} {cx-r*0.62},{GY} Z", f)
    return o

def scene():
    o = ""
    cx, cy = 220, GY - 170
    # Armband steht, Uhr vorn
    o += RR(cx - 44, GY - 330, 88, 330, 28)
    o += RR(cx - 90, cy - 100, 180, 200, 44)
    o += RR(cx - 70, cy - 80, 140, 160, 30, A)
    o += C(cx, cy, 46, "none", "#5D665C", 10)
    import math
    a0, a1 = math.radians(-90), math.radians(-90 + 250)
    x0, y0 = cx + 46 * math.cos(a0), cy + 46 * math.sin(a0)
    x1, y1 = cx + 46 * math.cos(a1), cy + 46 * math.sin(a1)
    o += L(f"M{x0:.1f},{y0:.1f} A46,46 0 1 1 {x1:.1f},{y1:.1f}", R, 10)
    o += RR(cx + 88, cy - 30, 14, 40, 5)
    # zwei Turnschuhe im Schritt
    o += sneaker(450, s=0.8, red_tab=False)
    o += sneaker(660, gy=GY - 30, s=0.8, rot=-12, red_tab=False, toe=True)
    return o
