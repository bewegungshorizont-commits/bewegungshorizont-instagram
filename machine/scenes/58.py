# Nr. 58 – Dehnen und Verletzung: Trainingshürde, Fußball, rotes Dehnband als Schlaufe am Boden
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ill import *

def scene():
    o = L(f"M130,{GY} L130,{GY-150} M330,{GY} L330,{GY-150}", w=8)
    o += L(f"M96,{GY} L164,{GY} M296,{GY} L364,{GY}", w=8)
    o += RR(104, GY - 176, 252, 28, 10)
    cx, cy, r = 530, GY - 82, 82
    o += C(cx, cy, r)
    o += P(f"M{cx},{cy-26} L{cx+25},{cy-8} L{cx+15},{cy+21} L{cx-15},{cy+21} L{cx-25},{cy-8} Z", A, A, 4)
    o += L(f"M{cx},{cy-26} L{cx},{cy-r} M{cx+25},{cy-8} L{cx+r-4},{cy-24} M{cx+15},{cy+21} L{cx+44},{cy+r-14} M{cx-15},{cy+21} L{cx-44},{cy+r-14} M{cx-25},{cy-8} L{cx-r+4},{cy-24}", w=5)
    band = f"M660,{GY-36} a104,24 0 1,0 208,0 a104,24 0 1,0 -208,0"
    o += L(band, A, 28) + L(band, R, 16)
    return o
