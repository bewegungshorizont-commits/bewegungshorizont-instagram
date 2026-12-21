# Nr. 39 – Trainingspause: Sanduhr (Sand rot), Hantel liegt am Boden, Turnschuh wartet
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ill import *

def scene():
    cx = 250
    top, bot = GY - 300, GY - 28
    mid = (top + bot) / 2
    o = ""
    # Glaskörper
    glass = (f"M{cx-82},{top+26} Q{cx-82},{mid-50} {cx-14},{mid} Q{cx-82},{mid+50} {cx-82},{bot-6} "
             f"L{cx+82},{bot-6} Q{cx+82},{mid+50} {cx+14},{mid} Q{cx+82},{mid-50} {cx+82},{top+26} Z")
    o += P(glass, W)
    # roter Sand: kleiner Rest oben, Haufen unten, feiner Strahl
    o += P(f"M{cx-40},{mid-40} Q{cx},{mid-50} {cx+40},{mid-40} Q{cx+24},{mid-14} {cx},{mid-6} Q{cx-24},{mid-14} {cx-40},{mid-40} Z", R, R, 2)
    o += P(f"M{cx-74},{bot-8} Q{cx-60},{bot-70} {cx},{bot-84} Q{cx+60},{bot-70} {cx+74},{bot-8} Z", R, R, 2)
    o += L(f"M{cx},{mid} L{cx},{bot-80}", R, 4)
    o += L(glass.replace("Z", ""), w=6)
    # Gestell
    o += RR(cx - 110, top, 220, 30, 10) + RR(cx - 110, bot - 4, 220, 32, 10)
    o += L(f"M{cx-96},{top+30} L{cx-96},{bot-4} M{cx+96},{top+30} L{cx+96},{bot-4}", w=10)
    # Hantel liegt, Turnschuh steht daneben
    o += dumbbell(560, GY - 45, L_=230)
    o += sneaker(700, s=0.85, red_tab=False)
    return o
