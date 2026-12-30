# Nr. 44 – Knie über die Zehen: Langhantel am Boden, Turnschuh, rote gestrichelte Linie an der Schuhspitze
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ill import *

def kettlebell(cx, r, f=W):
    o = T(f"M{cx-0.52*r},{GY-r*1.55} Q{cx-0.6*r},{GY-r*2.45} {cx},{GY-r*2.45} Q{cx+0.6*r},{GY-r*2.45} {cx+0.52*r},{GY-r*1.55}", 0.25*r)
    o += P(f"M{cx-r*0.62},{GY} L{cx+r*0.62},{GY} Q{cx+r},{GY-r*0.2} {cx+r},{GY-r*0.95} A{r},{r} 0 0 0 {cx-r},{GY-r*0.95} Q{cx-r},{GY-r*0.2} {cx-r*0.62},{GY} Z", f)
    return o

def scene():
    o = ""
    # Langhantel liegt am Boden (leicht von vorn): zwei Scheiben, Stange
    o += E(110, GY - 92, 30, 92, TD[2])
    o += T(f"M110,{GY-92} L400,{GY-92}", 12)
    o += E(380, GY - 92, 30, 92, W) + E(380, GY - 92, 10, 26, TD[2])
    o += RR(404, GY - 102, 40, 20, 6)
    # Turnschuh, die Spitze zeigt nach rechts
    sx, s = 500, 1.05
    o += sneaker(sx, s=s, red_tab=False)
    tip = sx + 212 * s
    # die "verbotene" Linie über der Schuhspitze
    o += L(f"M{tip:.0f},{GY} L{tip:.0f},{GY-300}", R, 6, 'stroke-dasharray="16 14"')
    return o
