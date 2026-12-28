# Nr. 41 – Bouldern bei Depression: Boulderwand mit Griffen (ein Griff rot), Chalkbag, Kletterschuh
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ill import *

def hold(cx, cy, s=1.0, f=W, rot=0):
    d = ("M-26,-4 Q-24,-22 -4,-22 Q20,-24 28,-8 Q34,8 18,18 Q0,26 -16,18 Q-30,10 -26,-4 Z")
    return G(P(d, f, A, 5) + C(0, 0, 4, A, A, 2), cx, cy, s, rot)

def scene():
    o = ""
    # Boulderwand: Paneel steht auf dem Boden, leicht überhängend
    wall = f"M70,{GY} L70,{GY-348} L420,{GY-348} L470,{GY} Z"
    o += P(wall, TD[2])
    o += L(f"M70,{GY-232} L436,{GY-232} M70,{GY-116} L453,{GY-116}", w=4)
    # Einschraubpunkte
    for (bx, by) in [(110, 316), (220, 318), (300, 230), (110, 200), (280, 160), (400, 120), (230, 60), (360, 40)]:
        o += C(bx, GY - by, 3, A, A, 2)
    # Griffe
    o += hold(140, GY - 280, 1.0, rot=10)
    o += hold(250, GY - 250, 0.9, rot=-20)
    o += hold(380, GY - 190, 1.0, rot=30)
    o += hold(200, GY - 160, 1.2, rot=-8)
    o += hold(320, GY - 100, 0.9, rot=15)
    o += hold(140, GY - 50, 1.0, rot=-25)
    o += hold(340, GY - 300, 1.15, R, rot=-6)   # oberster Griff in Rot: das Ziel
    # Chalkbag
    cx = 600
    o += RR(cx - 56, GY - 122, 112, 122, 28)
    o += RR(cx - 66, GY - 140, 132, 28, 12)
    o += L(f"M{cx-40},{GY-126} q40,22 80,0", w=4)
    o += L(f"M{cx+34},{GY-118} l0,34", w=4) + RR(cx + 27, GY - 86, 14, 20, 5)   # Kordel mit Stopper hängt vorn
    # Kletterschuh
    o += sneaker(700, s=0.9, red_tab=False)
    return o
