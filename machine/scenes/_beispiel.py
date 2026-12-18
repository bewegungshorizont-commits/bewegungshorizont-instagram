# Vorlage für eine neue Cover-Illustration. Datei kopieren (z. B. scenes/37.py),
# scene() anpassen und in der Spezifikation "scene_file": "scenes/37.py" eintragen.
# Zeichenfläche 928 x 400, Boden bei y = GY (372). Nur Gegenstände, keine Menschen.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ill import *  # P, L, C, E, RR, T, G, sneaker, dumbbell, flag, stairs, steam, cup, A, R, W, GY, TD

def scene():
    return (dumbbell(300, GY - 45, L_=240)          # Hantel liegt auf dem Boden
            + flag(640, GY, h=170)                  # rote Fahne als Ziel
            + sneaker(700, s=0.9))                  # Schuh daneben
