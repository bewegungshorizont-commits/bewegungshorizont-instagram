# Nr. 41 – Schnelles Krafttraining im Alter: Küchenstuhl mit rotem Sitzkissen, Stufe mit Turnschuh, kleine Hantel
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ill import *

def chair(cx):
    # Küchenstuhl von vorn: Lehne mit zwei Sprossen, Sitz, vier Beine (zwei sichtbar)
    o = ""
    seat_y = GY - 150
    # hintere Beine (schmaler, leicht versetzt) und vordere Beine
    o += RR(cx - 78, seat_y + 10, 14, GY - seat_y - 24, 4, TD[2])
    o += RR(cx + 64, seat_y + 10, 14, GY - seat_y - 24, 4, TD[2])
    o += RR(cx - 100, seat_y + 20, 18, GY - seat_y - 20, 4)
    o += RR(cx + 82, seat_y + 20, 18, GY - seat_y - 20, 4)
    o += L(f"M{cx-82},{GY-62} L{cx+82},{GY-62}", w=6)          # Querstrebe
    # Lehne: zwei Pfosten, oberer Bogen, zwei Sprossen
    o += RR(cx - 90, GY - 350, 18, 200, 5) + RR(cx + 72, GY - 350, 18, 200, 5)
    o += RR(cx - 100, GY - 356, 200, 34, 12)
    o += RR(cx - 72, GY - 286, 144, 16, 5) + RR(cx - 72, GY - 236, 144, 16, 5)
    # Sitz
    o += RR(cx - 108, seat_y, 216, 26, 8)
    # rotes Sitzkissen als einziger Akzent
    o += P(f"M{cx-96},{seat_y} Q{cx-98},{seat_y-30} {cx-66},{seat_y-32} L{cx+66},{seat_y-32} "
           f"Q{cx+98},{seat_y-30} {cx+96},{seat_y} Z", R)
    return o

def scene():
    o = chair(230)
    # Stufe (Stepbox) mit Turnschuh, der gerade aufsetzt
    sx = 470
    o += RR(sx, GY - 96, 260, 96, 14)
    o += RR(sx + 24, GY - 74, 212, 14, 6, TD[2], A, 4)
    o += sneaker(sx + 40, gy=GY - 96, s=0.8, red_tab=False)
    # kleine Hantel liegt am Boden
    o += dumbbell(840, GY - 28, L_=150, ph=56, pw=24)
    return o
