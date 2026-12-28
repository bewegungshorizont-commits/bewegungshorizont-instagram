# Nr. 40 – Nackenschmerzen und Haltung: Gaming-Stuhl mit Nackenkissen (rot), Schreibtisch mit Bildschirm und Controller
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ill import *

def chair(x):
    # Seitenansicht, Lehne links, Sitz zeigt nach rechts
    o = ""
    # Fußkreuz mit Rollen
    o += L(f"M{x+10},{GY-14} L{x+190},{GY-14}", w=8)
    o += C(x + 16, GY - 9, 9) + C(x + 184, GY - 9, 9) + C(x + 100, GY - 9, 9)
    # Gasfeder
    o += RR(x + 90, GY - 132, 20, 118, 6)
    # Sitz
    o += RR(x + 10, GY - 160, 200, 36, 16)
    # Armlehne
    o += L(f"M{x+150},{GY-160} L{x+150},{GY-206}", w=8)
    o += RR(x + 104, GY - 220, 92, 18, 8)
    # hohe Rückenlehne, leicht nach hinten geneigt
    back = (f"M{x+6},{GY-162} L{x+58},{GY-162} L{x+42},{GY-336} "
            f"Q{x+40},{GY-352} {x+24},{GY-352} L{x-8},{GY-352} Q{x-24},{GY-352} {x-22},{GY-336} Z")
    o += P(back)
    o += L(f"M{x+2},{GY-200} L{x+44},{GY-200}", w=5)
    # Nackenkissen als einziger roter Akzent
    o += RR(x - 30, GY - 322, 74, 42, 20, R)
    return o

def desk(x, w=380, h=168):
    top = GY - h
    o = RR(x, top, w, 22, 6)
    o += RR(x + 22, top + 22, 18, h - 22, 4) + RR(x + w - 40, top + 22, 18, h - 22, 4)
    return o, top

def monitor(cx, base):
    o = RR(cx - 62, base - 14, 124, 14, 6)
    o += L(f"M{cx},{base-14} L{cx},{base-60}", w=12)
    o += RR(cx - 128, base - 212, 256, 156, 14)
    o += RR(cx - 112, base - 196, 224, 124, 6, TD[1])
    return o

def controller(cx, base):
    # kleiner Controller, liegt flach (leicht von oben gesehen)
    y = base - 30
    body = (f"M{cx-52},{y} Q{cx-38},{y-18} {cx-14},{y-14} L{cx+14},{y-14} Q{cx+38},{y-18} {cx+52},{y} "
            f"Q{cx+64},{y+26} {cx+46},{y+30} Q{cx+30},{y+30} {cx+20},{y+14} L{cx-20},{y+14} "
            f"Q{cx-30},{y+30} {cx-46},{y+30} Q{cx-64},{y+26} {cx-52},{y} Z")
    o = P(body, W, A, 5)
    o += L(f"M{cx-34},{y-2} l0,14 M{cx-41},{y+5} l14,0", w=4)
    o += C(cx + 28, y - 1, 4, A, A, 2) + C(cx + 38, y + 8, 4, A, A, 2)
    return o

def scene():
    o = chair(150)
    d, top = desk(470)
    o += d
    o += monitor(680, top)
    o += controller(540, top + 2)
    return o
