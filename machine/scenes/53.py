# Nr. 53 – Uhr und Kalorien: Smartwatch mit roter Flamme im Display, Kuchenstück auf dem Teller
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ill import *

def scene():
    cx = 300
    o = RR(cx - 62, GY - 372, 124, 96, 28) + RR(cx - 62, GY - 112, 124, 106, 28)
    o += RR(cx - 112, GY - 296, 224, 204, 48) + RR(cx - 88, GY - 272, 176, 156, 32, A)
    o += P(f"M{cx},{GY-246} C{cx+46},{GY-206} {cx+44},{GY-150} {cx},{GY-142} C{cx-44},{GY-150} {cx-46},{GY-200} {cx-12},{GY-226} C{cx-10},{GY-204} {cx+6},{GY-198} {cx},{GY-246} Z", R, R, 4)
    o += RR(cx + 110, GY - 214, 18, 40, 6)
    o += P(f"M500,{GY-10} Q660,{GY+6} 820,{GY-10} L808,{GY-22} L512,{GY-22} Z")
    o += P(f"M560,{GY-22} L760,{GY-22} L760,{GY-170} L560,{GY-118} Z")
    o += P(f"M560,{GY-66} L760,{GY-92} L760,{GY-112} L560,{GY-84} Z", TD[2], A, 5)
    o += L(f"M560,{GY-118} L760,{GY-170}", w=6)
    return o
