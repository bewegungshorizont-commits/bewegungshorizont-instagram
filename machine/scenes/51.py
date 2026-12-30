# Nr. 51 – 8 bis 12 Wiederholungen: drei Kurzhanteln von leicht bis schwer, die leichte rot
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ill import *

def kettlebell(cx, r, f=W):
    o = T(f"M{cx-0.52*r},{GY-r*1.55} Q{cx-0.6*r},{GY-r*2.45} {cx},{GY-r*2.45} Q{cx+0.6*r},{GY-r*2.45} {cx+0.52*r},{GY-r*1.55}", 0.25*r)
    o += P(f"M{cx-r*0.62},{GY} L{cx+r*0.62},{GY} Q{cx+r},{GY-r*0.2} {cx+r},{GY-r*0.95} A{r},{r} 0 0 0 {cx-r},{GY-r*0.95} Q{cx-r},{GY-r*0.2} {cx-r*0.62},{GY} Z", f)
    return o

def scene():
    o = ""
    o += dumbbell(150, GY - 35, L_=170, ph=70, pw=28, f=R)
    o += dumbbell(425, GY - 50, L_=230, ph=100, pw=36)
    o += dumbbell(740, GY - 70, L_=290, ph=140, pw=46)
    return o
