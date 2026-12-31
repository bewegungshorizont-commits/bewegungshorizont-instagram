# Nr. 62 – Abnehmspritze und Muskeln: Injektionspen am Boden, rote Kurzhantel
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ill import *

def scene():
    cx = 320
    o = RR(cx - 30, GY - 58, 60, 58, 14)
    o += L(f"M{cx-18},{GY-46} L{cx+18},{GY-46} M{cx-18},{GY-32} L{cx+18},{GY-32} M{cx-18},{GY-18} L{cx+18},{GY-18}", w=4)
    o += RR(cx - 36, GY - 272, 72, 218, 30)
    o += RR(cx - 18, GY - 186, 36, 76, 12, TD[2])
    o += L(f"M{cx},{GY-174} L{cx},{GY-122}", w=4)
    o += RR(cx - 32, GY - 334, 64, 76, 24)
    o += L(f"M{cx-32},{GY-272} L{cx+32},{GY-272}", w=5)
    o += dumbbell(640, GY - 68, 360, 136, 50, f=R)
    return o
