# Nr. 48 – Protein: Shaker mit rotem Deckel, Messlöffel, Kurzhantel
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ill import *

def kettlebell(cx, r, f=W):
    o = T(f"M{cx-0.52*r},{GY-r*1.55} Q{cx-0.6*r},{GY-r*2.45} {cx},{GY-r*2.45} Q{cx+0.6*r},{GY-r*2.45} {cx+0.52*r},{GY-r*1.55}", 0.25*r)
    o += P(f"M{cx-r*0.62},{GY} L{cx+r*0.62},{GY} Q{cx+r},{GY-r*0.2} {cx+r},{GY-r*0.95} A{r},{r} 0 0 0 {cx-r},{GY-r*0.95} Q{cx-r},{GY-r*0.2} {cx-r*0.62},{GY} Z", f)
    return o

def scene():
    o = ""
    # Shaker
    o += P(f"M160,{GY-250} L290,{GY-250} L278,{GY} L172,{GY} Z")
    o += L(f"M178,{GY-80} l20,0 M178,{GY-130} l20,0 M178,{GY-180} l20,0", w=4)
    o += RR(150, GY - 292, 150, 46, 12, R)
    o += RR(200, GY - 318, 50, 28, 6)
    # Messlöffel mit Pulver, liegt
    o += T(f"M452,{GY-28} L560,{GY-28}", 10)
    o += P(f"M360,{GY-56} L460,{GY-56} Q460,{GY} 410,{GY} Q360,{GY} 360,{GY-56} Z")
    o += P(f"M364,{GY-56} Q384,{GY-84} 410,{GY-80} Q440,{GY-88} 456,{GY-56} Z", TD[0])
    # Kurzhantel
    o += dumbbell(740, GY - 45, L_=220)
    return o
