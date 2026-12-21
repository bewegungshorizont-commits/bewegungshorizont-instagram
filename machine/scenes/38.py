# Nr. 38 – Karpaltunnel: feste Handgelenksschiene (ein Klettband rot), weiche Bandage als Rolle
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ill import *

def scene():
    # Schiene liegt flach auf dem Boden: links breiter Unterarmteil, rechts schmaler Handteil
    sp = P(f"M96,{GY} L470,{GY} Q500,{GY} 500,{GY-30} L500,{GY-58} Q500,{GY-86} 470,{GY-88} "
           f"L362,{GY-96} Q326,{GY-98} 302,{GY-114} L126,{GY-134} Q82,{GY-136} 82,{GY-94} "
           f"L82,{GY-26} Q82,{GY} 96,{GY} Z")
    sp += L(f"M110,{GY-70} L306,{GY-62} Q338,{GY-60} 360,{GY-54} L466,{GY-46}", w=5)  # Naht / Metallstab
    sp += C(420, GY - 68, 15, TD[2])                                             # Daumenöffnung
    straps = RR(146, GY - 148, 42, 148, 8, W) + RR(246, GY - 136, 42, 136, 8, R)
    # weiche Bandage als Rolle mit losem Ende
    bx, br = 670, 98
    by = GY - br
    band = P(f"M{bx},{GY} L{bx+214},{GY} L{bx+214},{GY-24} L{bx},{GY-24} Z", TD[2])
    band += C(bx, by, br, TD[2])
    band += L(f"M{bx},{by} m-11,0 a11,11 0 1 1 22,0 a25,25 0 1 1 -50,0 a40,40 0 1 1 80,0 a56,56 0 1 1 -112,0 a70,70 0 1 1 140,0", w=5)
    band += L(f"M{bx+130},{GY-12} l60,0", w=4)
    return sp + straps + band
