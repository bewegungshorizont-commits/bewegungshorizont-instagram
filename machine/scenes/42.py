# Nr. 42 – MRT: Scanner mit Liege, daneben eine rote Kettlebell (Bild gegen Belastbarkeit)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ill import *

def kettlebell(cx, r, f=W):
    o = T(f"M{cx-0.52*r},{GY-r*1.55} Q{cx-0.6*r},{GY-r*2.45} {cx},{GY-r*2.45} Q{cx+0.6*r},{GY-r*2.45} {cx+0.52*r},{GY-r*1.55}", 0.25*r)
    o += P(f"M{cx-r*0.62},{GY} L{cx+r*0.62},{GY} Q{cx+r},{GY-r*0.2} {cx+r},{GY-r*0.95} A{r},{r} 0 0 0 {cx-r},{GY-r*0.95} Q{cx-r},{GY-r*0.2} {cx-r*0.62},{GY} Z", f)
    return o

def scene():
    o = ""
    # Scanner-Gehäuse mit Röhre
    o += RR(70, GY - 300, 330, 300, 46)
    o += C(235, GY - 160, 100, TD[0]) + C(235, GY - 160, 72, W)
    # Liege fährt aus der Röhre heraus
    o += RR(235, GY - 118, 330, 26, 10)
    o += RR(520, GY - 92, 22, 92, 6) + RR(470, GY - 16, 120, 16, 6)
    # Kettlebell als einziger roter Akzent
    o += kettlebell(760, 82, R)
    o += L(f"M{760-46},{GY-130} Q{760-60},{GY-100} {760-55},{GY-70}", W, 7)
    return o
