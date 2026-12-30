# Nr. 59 – Kinesiotape: große Tape-Rolle in Rot mit abgerolltem Streifen, kleine weiße Rolle
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ill import *

def scene():
    cx, cy = 320, GY - 132
    o = P(f"M{cx},{GY-3} L640,{GY-3} L652,{GY-9} L640,{GY-15} L{cx},{GY-15} Z", R, A, 5)
    o += C(cx, cy, 132, R) + C(cx, cy, 72) + C(cx, cy, 52, TD[2])
    o += L(f"M{cx-104},{cy-30} A108,108 0 0 1 {cx-30},{cy-104}", W, 5)
    o += C(780, GY - 64, 64) + C(780, GY - 64, 34, TD[2])
    return o
