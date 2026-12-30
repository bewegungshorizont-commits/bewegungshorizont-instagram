# Nr. 43 – Magnesium: Brausetabletten-Röhrchen (rote Kappe), Wasserglas, Turnschuh
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ill import *

def kettlebell(cx, r, f=W):
    o = T(f"M{cx-0.52*r},{GY-r*1.55} Q{cx-0.6*r},{GY-r*2.45} {cx},{GY-r*2.45} Q{cx+0.6*r},{GY-r*2.45} {cx+0.52*r},{GY-r*1.55}", 0.25*r)
    o += P(f"M{cx-r*0.62},{GY} L{cx+r*0.62},{GY} Q{cx+r},{GY-r*0.2} {cx+r},{GY-r*0.95} A{r},{r} 0 0 0 {cx-r},{GY-r*0.95} Q{cx-r},{GY-r*0.2} {cx-r*0.62},{GY} Z", f)
    return o

def scene():
    o = ""
    # Röhrchen mit roter Kappe
    o += RR(150, GY - 250, 96, 250, 22)
    o += RR(168, GY - 190, 60, 96, 8, TD[1])
    o += RR(140, GY - 288, 116, 44, 12, R)
    # zwei Tabletten liegen am Boden
    o += E(300, GY - 10, 24, 10) + E(352, GY - 10, 24, 10)
    # Wasserglas mit Bläschen
    o += P(f"M420,{GY-230} L530,{GY-230} L518,{GY} L432,{GY} Z")
    o += L(f"M425,{GY-170} L525,{GY-170}", w=5)
    o += C(462, GY - 120, 6, W, A, 4) + C(492, GY - 80, 5, W, A, 4) + C(470, GY - 50, 4, W, A, 4)
    # Turnschuh
    o += sneaker(640, s=0.85, red_tab=False)
    return o
