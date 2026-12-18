# Illustrationen im Stil des Trainingsmythen-Quartetts:
# ruhige Gegenstands-Zeichnungen, Anthrazit-Kontur, Rot als einzige Akzentfarbe,
# alles steht auf einer feinen Horizontlinie. Zeichenfläche 928 x 400, Boden bei y = 372.
import math
A = "#333D32"; R = "#CC0040"; W = "#FFFFFF"
GY = 372
TONE = ["#E9ECE6", "#F6E8EC", "#EFECE5"]      # drei zarte Bildflächen
TD = ["#D6DBD2", "#EBCBD5", "#DDD7CB"]        # jeweils dunklere Füllung derselben Fläche

def P(d, f=W, s=A, w=6, extra=""):
    return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'
def L(d, s=A, w=6, extra=""):
    return f'<path d="{d}" fill="none" stroke="{s}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'
def C(cx, cy, r, f=W, s=A, w=6):
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{f}" stroke="{s}" stroke-width="{w}"/>'
def E(cx, cy, rx, ry, f=W, s=A, w=6):
    return f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{f}" stroke="{s}" stroke-width="{w}"/>'
def RR(x, y, w, h, r=0, f=W, s=A, sw=6):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}" stroke-linejoin="round"/>'
def T(d, w, f=W):
    """Dicker Strang mit Kontur (zwei Striche übereinander)."""
    return L(d, A, w + 12) + L(d, f, w)
def G(inner, tx=0, ty=0, s=1, rot=0, flip=False, ox=0, oy=0):
    t = f"translate({tx:.1f},{ty:.1f})"
    if rot: t += f" rotate({rot},{ox},{oy})"
    if flip: t += " scale(-1,1)"
    if s != 1: t += f" scale({s})"
    return f'<g transform="{t}">{inner}</g>'

# ---------- Bausteine ----------
def sneaker(x, gy=GY, s=1, flip=False, rot=0, red_tab=True, fill=W, toe=False):
    # Seitenansicht, Ferse links bei 0, Spitze rechts bei ~210, Boden bei 0
    u = (P("M0,0 L196,0 Q214,0 212,-14 L208,-24 L0,-24 Q-8,-12 0,0 Z", fill)
         + P("M6,-24 L6,-84 Q8,-96 28,-96 L66,-96 Q80,-96 90,-82 L118,-58 Q150,-50 184,-42 Q208,-36 208,-24 Z", fill)
         + L("M96,-74 L108,-62 M108,-82 L120,-70 M120,-88 L132,-76", w=5)
         + L("M150,-46 Q170,-26 206,-26", w=5))
    if red_tab:
        u += P("M6,-60 L6,-84 Q8,-96 24,-96 L30,-96 L30,-60 Z", R)
    return G(u, x, gy, s, rot, flip, 210 * s if toe else 0, 0)

def dumbbell(cx, cy, L_=200, ph=90, pw=34, f=W, bar=W):
    h = L_ / 2
    return (T(f"M{cx-h+pw},{cy} L{cx+h-pw},{cy}", 14, bar)
            + RR(cx - h, cy - ph / 2, pw, ph, 8, f) + RR(cx + h - pw, cy - ph / 2, pw, ph, 8, f)
            + RR(cx - h + pw - 4, cy - ph * 0.32, 18, ph * 0.64, 5, f) + RR(cx + h - pw - 14, cy - ph * 0.32, 18, ph * 0.64, 5, f))

def flag(x, gy, h=150, f=R):
    return L(f"M{x},{gy} L{x},{gy-h}") + P(f"M{x},{gy-h} L{x+70},{gy-h+22} L{x},{gy-h+44} Z", f)

def stairs(x, gy, n=4, sw=90, sh=60, f=W):
    d = f"M{x},{gy}"
    for i in range(n):
        d += f" L{x+i*sw},{gy-(i+1)*sh} L{x+(i+1)*sw},{gy-(i+1)*sh}"
    d += f" L{x+n*sw},{gy} Z"
    return P(d, f)

def steam(x, y, n=3, gap=26, h=60):
    return "".join(L(f"M{x+i*gap},{y} q-12,-{h/4} 0,-{h/2} q12,-{h/4} 0,-{h/2}", w=5) for i in range(n))

def cup(cx, gy, w=150, h=120, f=W, saucer=True):
    out = ""
    if saucer:
        out += P(f"M{cx-w*0.8},{gy-10} Q{cx},{gy+6} {cx+w*0.8},{gy-10} L{cx+w*0.7},{gy-22} L{cx-w*0.7},{gy-22} Z", W)
    top = gy - 22 - h
    out += T(f"M{cx+w/2-6},{top+30} q60,0 50,40 q-10,34 -60,30", 12, f)
    out += P(f"M{cx-w/2},{top} L{cx+w/2},{top} Q{cx+w/2},{gy-22} {cx},{gy-22} Q{cx-w/2},{gy-22} {cx-w/2},{top} Z", f)
    return out

# ---------- Szenen ----------
S = {}

# 01 Ab 40 nur noch leicht? Große Kettlebell, winzige Hantel
def s01():
    cx, r = 400, 118
    o = T(f"M{cx-62},{GY-r*1.55} Q{cx-70},{GY-r*2.45} {cx},{GY-r*2.45} Q{cx+70},{GY-r*2.45} {cx+62},{GY-r*1.55}", 30)
    o += P(f"M{cx-r*0.62},{GY} L{cx+r*0.62},{GY} Q{cx+r},{GY-r*0.2} {cx+r},{GY-r*0.95} A{r},{r} 0 0 0 {cx-r},{GY-r*0.95} Q{cx-r},{GY-r*0.2} {cx-r*0.62},{GY} Z", R)
    o += L(f"M{cx-60},{GY-r*1.25} Q{cx-80},{GY-r*0.95} {cx-74},{GY-r*0.6}", W, 8)
    o += dumbbell(640, GY - 18, 84, 34, 14)
    return o
S[1] = s01

# 02 Stricken oder Fernsehen: Sessel mit Wolle, Fernseher
def s02():
    o = ""
    x = 150
    o += RR(x + 10, GY - 26, 14, 26, 4) + RR(x + 216, GY - 26, 14, 26, 4)
    o += RR(x + 20, GY - 270, 200, 170, 40)
    o += RR(x, GY - 150, 240, 124, 26)
    o += RR(x - 10, GY - 180, 50, 154, 24) + RR(x + 200, GY - 180, 50, 154, 24)
    o += RR(x + 40, GY - 168, 160, 50, 18)
    # Wollknäuel mit Nadeln
    o += L(f"M{x+70},{GY-250} L{x+165},{GY-150}", w=7) + L(f"M{x+176},{GY-252} L{x+86},{GY-150}", w=7)
    o += C(x + 122, GY - 196, 42, R)
    o += L(f"M{x+88},{GY-214} q34,22 70,-6 M{x+86},{GY-188} q36,24 74,-2 M{x+96},{GY-166} q28,14 56,0", W, 5)
    o += L(f"M{x+150},{GY-162} q40,30 20,70 q-14,30 40,40", R, 6)
    # Fernseher
    tx = 560
    o += L(f"M{tx+110},{GY-140} L{tx+80},{GY} M{tx+110},{GY-140} L{tx+140},{GY}", w=6)
    o += L(f"M{tx+80},{GY-300} L{tx+50},{GY-350} M{tx+140},{GY-300} L{tx+170},{GY-350}", w=5)
    o += RR(tx, GY - 300, 220, 160, 18) + RR(tx + 18, GY - 282, 184, 124, 8, TD[1])
    o += RR(tx + 160, GY - 22, 70, 22, 8) + C(tx + 180, GY - 11, 4, A, A, 2) + C(tx + 196, GY - 11, 4, A, A, 2)
    return o
S[2] = s02

# 03 Fett verbrennen im Sitzen? Bürostuhl, Turnschuh auf Zehenspitzen
def s03():
    o = ""
    x = 180
    o += L(f"M{x+80},{GY-130} L{x+80},{GY-30} M{x+20},{GY-12} L{x+140},{GY-12}", w=8)
    o += C(x + 22, GY - 8, 9) + C(x + 138, GY - 8, 9)
    o += RR(x, GY - 160, 170, 34, 16)
    o += RR(x + 120, GY - 330, 50, 190, 22)
    o += L(f"M{x+150},{GY-140} L{x+150},{GY-160}", w=8)
    o += sneaker(450, GY, 1.05, rot=24, toe=True)
    o += L(f"M440,{GY-20} l0,-40 M470,{GY-12} l0,-30", R, 6)
    o += P(f"M780,{GY-200} q34,44 34,70 a34,34 0 0 1 -68,0 q0,-26 34,-70 Z", R)
    return o
S[3] = s03

# 04 Länger bewegen oder mehr anstrengen? Flacher Weg, steiler Hang mit Fahne
def s04():
    o = P(f"M380,{GY} Q520,{GY} 600,{GY-150} Q660,{GY-270} 760,{GY-270} Q830,{GY-270} 870,{GY-200} L900,{GY} Z", TD[0])
    o += L(f"M60,{GY-14} L380,{GY-14} Q520,{GY-14} 590,{GY-150}", w=5, extra='stroke-dasharray="2 20"')
    o += flag(760, GY - 270, 140)
    o += sneaker(120, GY, 0.8)
    o += L(f"M620,{GY-210} q20,-30 0,-60", R, 6) + L(f"M650,{GY-200} q20,-30 0,-60", R, 6)
    return o
S[4] = s04

# 05 Reichen 150 Minuten? Stoppuhr mit rotem Segment, Turnschuh
def s05():
    cx, cy, r = 420, GY - 170, 150
    o = RR(cx - 26, cy - r - 46, 52, 34, 8) + L(f"M{cx},{cy-r-12} L{cx},{cy-r}", w=8)
    o += L(f"M{cx+r*0.72},{cy-r*0.72} l26,-26", w=10)
    o += C(cx, cy, r)
    a = math.radians(-90 + 150 / 60 * 360 / 4)  # 150 Minuten = 2,5 h -> Ziffernblatt als Woche gedacht
    ang = math.radians(-90); ang2 = math.radians(-90 + 150)
    x1, y1 = cx + (r - 22) * math.cos(ang), cy + (r - 22) * math.sin(ang)
    x2, y2 = cx + (r - 22) * math.cos(ang2), cy + (r - 22) * math.sin(ang2)
    o += P(f"M{cx},{cy} L{x1:.1f},{y1:.1f} A{r-22},{r-22} 0 0 1 {x2:.1f},{y2:.1f} Z", R, R, 1)
    for i in range(12):
        t = math.radians(i * 30)
        o += L(f"M{cx+(r-14)*math.sin(t):.1f},{cy-(r-14)*math.cos(t):.1f} L{cx+(r-30)*math.sin(t):.1f},{cy-(r-30)*math.cos(t):.1f}", w=5)
    o += C(cx, cy, 12, A)
    o += sneaker(640, GY, 0.9)
    return o
S[5] = s05

# 06 Kreatin: Dose, Messlöffel mit Pulver, Hantel
def s06():
    o = RR(170, GY - 250, 190, 250, 24) + RR(160, GY - 290, 210, 52, 16, R)
    o += RR(200, GY - 190, 130, 90, 10, TD[2])
    o += L(f"M222,{GY-160} L308,{GY-160} M222,{GY-132} L290,{GY-132}", w=5)
    o += T(f"M564,{GY-64} L660,{GY-150}", 16)
    o += P(f"M470,{GY-96} L570,{GY-96} Q570,{GY-6} 520,{GY-6} Q470,{GY-6} 470,{GY-96} Z")
    o += P(f"M474,{GY-96} Q490,{GY-132} 520,{GY-128} Q548,{GY-140} 566,{GY-96} Z", W)
    o += C(600, GY - 10, 4, A, A, 2) + C(622, GY - 18, 4, A, A, 2)
    o += dumbbell(790, GY - 46, 180, 92, 32)
    return o
S[6] = s06

# 07 Gute Vorsätze: Telefon klingelt, Kalender, Turnschuh
def s07():
    o = RR(140, GY - 300, 210, 260, 16) + RR(140, GY - 300, 210, 60, 16, R)
    o += L(f"M190,{GY-320} L190,{GY-280} M300,{GY-320} L300,{GY-280}", w=8)
    for r_ in range(3):
        for c_ in range(4):
            o += RR(166 + c_ * 44, GY - 220 + r_ * 50, 30, 30, 4, TD[0] if (r_, c_) != (0, 1) else R, A, 4)
    # Telefon
    x = 470
    o += P(f"M{x},{GY} L{x+30},{GY-120} L{x+210},{GY-120} L{x+240},{GY} Z", R)
    o += C(x + 120, GY - 66, 46) + C(x + 120, GY - 66, 14, A)
    o += T(f"M{x+10},{GY-150} Q{x+120},{GY-200} {x+230},{GY-150}", 30)
    o += L(f"M{x-10},{GY-190} l-30,-20 M{x+250},{GY-190} l30,-20 M{x+120},{GY-220} l0,-36", w=5)
    o += sneaker(760, GY, 0.62)
    return o
S[7] = s07

# 08 Achillessehne: Stufe, Ferse tief, roter Pfeil nach unten
def s08():
    o = P(f"M420,{GY} L420,{GY-170} L820,{GY-170} L820,{GY} Z", TD[2])
    o += sneaker(500 - 231, GY - 170, 1.1, rot=-20, toe=True)
    o += L(f"M300,{GY-180} q-40,60 -4,120", R, 7) + P(f"M282,{GY-66} l16,26 l14,-28 Z", R, R, 4)
    return o
S[8] = s08

# 09 Schonen oder bewegen? Sofa, Turnschuhe gehen los
def s09():
    x = 110
    o = RR(x + 30, GY - 24, 14, 24, 4) + RR(x + 336, GY - 24, 14, 24, 4)
    o += RR(x + 30, GY - 250, 320, 140, 40)
    o += RR(x, GY - 140, 380, 116, 26)
    o += RR(x - 16, GY - 190, 64, 166, 28) + RR(x + 332, GY - 190, 64, 166, 28)
    o += RR(x + 52, GY - 168, 136, 56, 18) + RR(x + 192, GY - 168, 136, 56, 18)
    o += sneaker(600, GY, 0.7) + sneaker(720, GY - 40, 0.7, rot=-14)
    o += L(f"M660,{GY-70} l-40,0 M670,{GY-96} l-34,0", w=5)
    return o
S[9] = s09

# 10 Mehr Muskeln gleich mehr Kraft? Hantel mit Kabel und Stecker
def s10():
    o = dumbbell(300, GY - 48, 260, 96, 36)
    o += L(f"M430,{GY-48} C520,{GY-48} 470,{GY-180} 580,{GY-190} S650,{GY-120} 690,{GY-150}", w=7)
    o += RR(680, GY - 182, 60, 64, 12, R) + L(f"M740,{GY-164} l26,0 M740,{GY-136} l26,0", w=8)
    o += RR(800, GY - 220, 90, 110, 20) + C(845, GY - 165, 28, TD[0]) + C(836, GY - 170, 5, A, A, 2) + C(854, GY - 170, 5, A, A, 2)
    o += L(f"M770,{GY-210} l12,-16 M760,{GY-196} l-16,-6", R, 5)
    return o
S[10] = s10

# 11 Bauchfett: Waage und Maßband
def s11():
    o = P(f"M200,{GY} L640,{GY} L600,{GY-70} L240,{GY-70} Z", W)
    o += RR(370, GY - 60, 100, 36, 8, TD[0]) + L(f"M400,{GY-42} L440,{GY-42}", w=5)
    o += L(f"M280,{GY} L280,{GY+0}")
    # Maßband auf der Waage
    o += C(560, GY - 150, 72, R) + C(560, GY - 150, 26, W)
    o += P(f"M500,{GY-110} Q420,{GY-110} 360,{GY-160} Q300,{GY-210} 250,{GY-150} L262,{GY-132} Q310,{GY-184} 356,{GY-140} Q414,{GY-88} 500,{GY-86} Z", R)
    o += L(f"M300,{GY-176} l6,10 M330,{GY-178} l2,12 M380,{GY-140} l-4,12 M420,{GY-116} l-2,12 M460,{GY-104} l-2,12", W, 4)
    return o
S[11] = s11

# 12 Herzkrank: Krafttraining? Herz, EKG-Linie, die in eine Hantel läuft
def s12():
    o = P(f"M220,{GY-90} C120,{GY-150} 110,{GY-250} 170,{GY-270} C200,{GY-280} 215,{GY-260} 220,{GY-245} C225,{GY-260} 240,{GY-280} 270,{GY-270} C330,{GY-250} 320,{GY-150} 220,{GY-90} Z", R)
    o += L(f"M320,{GY-180} L400,{GY-180} L420,{GY-230} L450,{GY-110} L478,{GY-210} L496,{GY-180} L560,{GY-180}", w=7)
    o += dumbbell(690, GY - 180, 240, 110, 40)
    return o
S[12] = s12

# 13 Jugendsport: altes Trikot auf dem Bügel, Fußball
def s13():
    o = ""
    o += L(f"M330,{GY-366} q-22,0 -22,18 q0,14 22,22", w=6)
    o += L(f"M330,{GY-332} L200,{GY-282} M330,{GY-332} L460,{GY-282}", w=6)
    o += P(f"M250,{GY-300} L290,{GY-316} Q330,{GY-296} 370,{GY-316} L410,{GY-300} L470,{GY-250} L440,{GY-214} L410,{GY-236} L410,{GY-80} L250,{GY-80} L250,{GY-236} L220,{GY-214} L190,{GY-250} Z", R)
    o += P(f"M300,{GY-312} Q330,{GY-286} 360,{GY-312}", "none", W, 5)
    o += f'<text x="330" y="{GY-130}" text-anchor="middle" font-family="Inter Display" font-weight="700" font-size="84" fill="#fff">16</text>'
    cx, cy, r = 640, GY - 80, 80
    o += C(cx, cy, r)
    o += P(f"M{cx},{cy-30} l28,20 l-10,32 l-36,0 l-10,-32 Z", A, A, 4)
    o += L(f"M{cx},{cy-30} L{cx},{cy-r} M{cx+28},{cy-10} L{cx+r-4},{cy-24} M{cx+18},{cy+22} L{cx+44},{cy+r-14} M{cx-18},{cy+22} L{cx-44},{cy+r-14} M{cx-28},{cy-10} L{cx-r+4},{cy-24}", w=4)
    return o
S[13] = s13

# 14 Stürze: kein Würfelspiel. Zwei Würfel und ein Turnschuh
def s14():
    def die(x, y, s, f, pip, n, rot=0):
        o = RR(x, y, s, s, 22, f)
        pts = {1: [(.5, .5)], 3: [(.25, .25), (.5, .5), (.75, .75)], 5: [(.25, .25), (.75, .25), (.5, .5), (.25, .75), (.75, .75)],
               6: [(.27, .22), (.27, .5), (.27, .78), (.73, .22), (.73, .5), (.73, .78)], 4: [(.27, .27), (.73, .27), (.27, .73), (.73, .73)]}[n]
        for px, py in pts:
            o += f'<circle cx="{x+px*s:.1f}" cy="{y+py*s:.1f}" r="{s*0.075:.1f}" fill="{pip}"/>'
        return G(o, 0, 0, 1, rot, False, x + s / 2, y + s)
    o = die(180, GY - 180, 180, R, W, 5)
    o += die(410, GY - 130, 130, W, A, 3, 12)
    o += sneaker(640, GY, 0.9)
    return o
S[14] = s14

# 15 Schlecht geschlafen: Bett, Mond, Laufschuhe davor
def s15():
    o = L(f"M120,{GY} L120,{GY-200} M560,{GY} L560,{GY-130}", w=10)
    o += RR(120, GY - 120, 440, 60, 10)
    o += P(f"M150,{GY-120} Q170,{GY-170} 240,{GY-166} Q270,{GY-160} 262,{GY-124} Z", W)
    o += P(f"M250,{GY-120} Q260,{GY-200} 340,{GY-180} Q380,{GY-210} 420,{GY-170} Q500,{GY-180} 540,{GY-140} L560,{GY-120} Z", TD[0])
    o += P(f"M720,{GY-330} a70,70 0 1 0 60,96 a56,56 0 1 1 -60,-96 Z", R)
    o += C(640, GY - 300, 5, A, A, 1) + C(820, GY - 200, 5, A, A, 1) + C(860, GY - 320, 4, A, A, 1)
    o += sneaker(590, GY, 0.62) + sneaker(740, GY, 0.62)
    return o
S[15] = s15

# 16 Zu alt für Fortschritt? Stufen hinauf, Gehstock bleibt unten
def s16():
    o = stairs(330, GY, 4, 110, 70)
    o += flag(770, GY - 280, 110)
    o += L(f"M250,{GY} L292,{GY-210} q8,-40 -30,-44 q-24,-2 -26,22", w=14)
    o += L(f"M360,{GY-110} q60,-110 160,-150", R, 6) + P(f"M512,{GY-272} l26,6 l-18,20 Z", R, R, 4)
    return o
S[16] = s16

# 17 Treppe statt Aufzug
def s17():
    o = RR(110, GY - 330, 220, 330, 10, TD[1]) + L(f"M220,{GY-330} L220,{GY}", w=6)
    o += RR(350, GY - 230, 40, 70, 8) + L(f"M370,{GY-212} l0,0 M362,{GY-202} l8,-10 l8,10 M362,{GY-186} l8,10 l8,-10", w=4)
    o += L(f"M130,{GY-360} L310,{GY-360}", w=5)
    o += stairs(450, GY, 4, 105, 72)
    o += L(f"M470,{GY-120} L810,{GY-330}", R, 8) + L(f"M470,{GY-120} L470,{GY-74} M810,{GY-330} L810,{GY-290}", R, 6)
    return o
S[17] = s17

# 18 Mit 65 anfangen: Nordic-Walking-Stöcke, Baum, Schuhe
def s18():
    o = L(f"M260,{GY} L370,{GY-330}", w=8) + L(f"M440,{GY} L340,{GY-330}", w=8)
    o += P(f"M362,{GY-346} l20,8 l-10,40 l-16,-6 Z", R) + P(f"M330,{GY-346} l20,-6 l8,40 l-18,6 Z", R)
    o += L(f"M252,{GY} l20,0 M432,{GY} l20,0", w=8)
    o += L(f"M740,{GY} L740,{GY-150}", w=12) + C(740, GY - 240, 110, TD[0]) + C(700, GY - 270, 16, R, A, 5) + C(790, GY - 220, 16, R, A, 5)
    o += sneaker(470, GY, 0.62) + sneaker(560, GY, 0.62)
    return o
S[18] = s18

# 19 Smartwatch sagt Stress, daneben Kaffee
def s19():
    cx = 340
    o = RR(cx - 70, GY - 372, 140, 100, 30, R) + RR(cx - 70, GY - 118, 140, 110, 30, R)
    o += RR(cx - 120, GY - 300, 240, 210, 50) + RR(cx - 96, GY - 276, 192, 162, 34, A)
    o += L(f"M{cx-80},{GY-196} L{cx-40},{GY-196} L{cx-24},{GY-240} L{cx},{GY-150} L{cx+20},{GY-210} L{cx+34},{GY-196} L{cx+80},{GY-196}", R, 7)
    o += RR(cx + 118, GY - 220, 18, 40, 6)
    o += cup(640, GY, 150, 120) + steam(612, GY - 160)
    return o
S[19] = s19

# 20 Was kannst du noch? Zwei volle Einkaufstaschen auf der Treppe
def s20():
    o = stairs(140, GY, 3, 220, 70)
    def bag(x, gy, w, h, f):
        b = L(f"M{x+w*0.28},{gy-h} q0,-60 {w*0.22},-60 q{w*0.22},0 {w*0.22},60", w=8)
        b += P(f"M{x},{gy-h} L{x+w},{gy-h} L{x+w-10},{gy} L{x+10},{gy} Z", f)
        return b
    o += bag(390, GY - 70, 130, 110, R)
    o += bag(620, GY - 140, 120, 100, W)
    return o
S[20] = s20

# 21 Statine: lockeres Radfahren, Pillendose
def s21():
    r = 78
    a, b = 230, 520
    o = C(a, GY - r, r) + C(b, GY - r, r) + C(a, GY - r, 10, A) + C(b, GY - r, 10, A)
    o += L(f"M{a},{GY-r} L{a+120},{GY-r} L{a+170},{GY-r-120} L{a+60},{GY-r-120} Z M{a+60},{GY-r-120} L{a+40},{GY-r-156} M{a+120},{GY-r} L{a+20},{GY-r-160}", w=7)
    o += L(f"M{a+170},{GY-r-120} L{b},{GY-r} M{a+170},{GY-r-120} L{a+190},{GY-r-176} l40,-6", w=7)
    o += RR(a, GY - r - 176, 70, 20, 10, R)
    o += RR(700, GY - 170, 110, 170, 14) + RR(690, GY - 214, 130, 50, 12, R) + RR(718, GY - 130, 74, 60, 6, TD[0])
    o += RR(830, GY - 34, 50, 26, 13, W) + L(f"M855,{GY-34} L855,{GY-8}", w=4)
    return o
S[21] = s21

# 22 Kreuzband: Knieorthese und die Handbremse im Kopf
def s22():
    o = RR(150, GY - 300, 120, 300, 46) + RR(140, GY - 190, 140, 40, 12, R)
    o += RR(140, GY - 270, 140, 30, 12, R) + RR(140, GY - 90, 140, 30, 12, R)
    o += C(150, GY - 170, 20, TD[2]) + C(270, GY - 170, 20, TD[2])
    # Handbremse
    o += P(f"M480,{GY} L800,{GY} L780,{GY-60} L500,{GY-60} Z", TD[0])
    o += T(f"M600,{GY-60} L760,{GY-250}", 44)
    o += RR(745, GY - 300, 56, 40, 14, R, A, 6)
    o += C(600, GY - 62, 22, W)
    return o
S[22] = s22

# 23 Wieder spielen? Tor, Ball, Schuhe am Rand
def s23():
    o = ""
    for i in range(9):
        o += L(f"M{330+i*50},{GY-260} L{330+i*50},{GY}", TD[1] if False else "#B9BFB5", 3)
    for j in range(5):
        o += L(f"M330,{GY-260+j*52} L730,{GY-260+j*52}", "#B9BFB5", 3)
    o += L(f"M320,{GY} L320,{GY-270} L740,{GY-270} L740,{GY}", w=14) + L(f"M320,{GY} L320,{GY-270} L740,{GY-270} L740,{GY}", W, 4)
    o += C(560, GY - 50, 50) + P(f"M560,{GY-70} l18,12 l-7,21 l-22,0 l-7,-21 Z", A, A, 3)
    o += sneaker(90, GY, 0.68) + sneaker(140, GY - 4, 0.68, rot=-6)
    o += L(f"M780,{GY} L780,{GY-150}", w=6) + P(f"M780,{GY-150} l60,18 l-60,18 Z", R)
    return o
S[23] = s23

# 24 Piriformis? Viele Verdächtige: Bürostuhl unter der Lupe
def s24():
    x = 180
    o = L(f"M{x+80},{GY-130} L{x+80},{GY-30} M{x+20},{GY-12} L{x+140},{GY-12}", w=8)
    o += C(x + 22, GY - 8, 9) + C(x + 138, GY - 8, 9)
    o += RR(x, GY - 160, 170, 34, 16) + RR(x + 120, GY - 330, 50, 190, 22)
    o += T("M650,{0} L760,{1}".format(GY - 120, GY - 20), 26, R)
    o += C(570, GY - 210, 110) + C(570, GY - 210, 86, TD[0], A, 4)
    o += L(f"M520,{GY-250} q20,-30 60,-30", W, 8)
    return o
S[24] = s24

# 25 Läuferknie: Laufschuh und rotes Band, Straßenmarkierung
def s25():
    o = sneaker(150, GY, 1.2)
    o += E(660, GY - 70, 150, 64, "none", A, 40) + E(660, GY - 70, 150, 64, "none", R, 28)
    o += L(f"M540,{GY-150} l-30,-30 M580,{GY-170} l-14,-38", w=5)
    return o
S[25] = s25

# 26 Kaffee: Tasse mit Dampf, Kreuzworträtsel, Bleistift
def s26():
    o = cup(330, GY, 190, 150) + steam(290, GY - 200, 3, 34, 80)
    for i in range(5):
        for j in range(2):
            pass
    o += P(f"M600,{GY-200} L820,{GY-200} L820,{GY-30} L600,{GY-30} Z", W)
    for i in range(5):
        o += L(f"M{600+i*44},{GY-200} L{600+i*44},{GY-30}", w=3) if i else ""
    for j in range(1, 4):
        o += L(f"M600,{GY-200+j*42.5} L820,{GY-200+j*42.5}", w=3)
    o += RR(644, GY - 200, 44, 42.5, 0, A, A, 3) + RR(732, GY - 115, 44, 42.5, 0, A, A, 3) + RR(600, GY - 72, 44, 42, 0, A, A, 3)
    o += T(f"M560,{GY-12} L760,{GY-12}", 14, R) + P(f"M760,{GY-21} l26,9 l-26,9 Z", W)
    return o
S[26] = s26

# 27 Keto: Wippe mit Avocado und Nudelteller
def s27():
    th = 9; sn, cs = math.sin(math.radians(th)), math.cos(math.radians(th))
    px, py = 480, GY - 110
    def at(dx): return px + dx * cs, py - 26 * cs + dx * sn
    o = P(f"M420,{GY} L480,{GY-110} L540,{GY} Z", TD[2])
    o += G(RR(150, -26, 660, 26, 10), 0, py, 1, th, False, 480, 0)
    ax, ay = at(-230)
    av = P("M0,0 C-60,0 -70,-60 -40,-110 C-25,-140 -5,-160 0,-170 C5,-160 25,-140 40,-110 C70,-60 60,0 0,0 Z", W) + C(0, -54, 30, R)
    o += G(av, ax, ay, 1, th)
    bx, by = at(210)
    bowl = P("M-110,-60 L110,-60 Q100,0 0,0 Q-100,0 -110,-60 Z", W) + L("M-90,-64 q20,-30 40,0 q20,-30 40,0 q20,-30 40,0 q20,-30 40,0", w=5) + L("M-70,-76 q20,-30 40,0 q20,-30 40,0 q20,-30 40,0", w=5)
    o += G(bowl, bx, by, 1, th)
    return o
S[27] = s27

# 28 Eisbaden: nie allein. Zwei Mützen am Ufer, Wasser, Eisschollen
def s28():
    o = P(f"M480,{GY} L928,{GY} L928,{GY-60} L480,{GY-60} Z", TD[0], TD[0], 1)
    o += L(f"M480,{GY-60} L928,{GY-60}", w=5)
    for i in range(4):
        o += L(f"M{520+i*100},{GY-30} q25,-14 50,0", w=4)
    o += P(f"M560,{GY-62} l40,-26 l70,6 l20,20 Z", W) + P(f"M760,{GY-62} l30,-18 l60,4 l12,14 Z", W)
    def beanie(x, f):
        return (P(f"M{x-70},{GY-10} Q{x-74},{GY-120} {x},{GY-124} Q{x+74},{GY-120} {x+70},{GY-10} Z", f)
                + RR(x - 80, GY - 44, 160, 44, 14, f) + C(x, GY - 138, 20, f)
                + L(f"M{x-40},{GY-50} L{x-40},{GY-110} M{x},{GY-50} L{x},{GY-118} M{x+40},{GY-50} L{x+40},{GY-110}", W if f == R else A, 4))
    o += beanie(170, R) + beanie(350, W)
    return o
S[28] = s28

# 29 Schwangerschaft: große Turnschuhe, kleine Babyschuhe
def s29():
    o = sneaker(110, GY, 0.95) + sneaker(350, GY, 0.95)
    def baby(x, f):
        return (P(f"M{x},{GY} L{x+90},{GY} Q{x+110},{GY} {x+106},{GY-16} Q{x+100},{GY-40} {x+60},{GY-44} L{x+56},{GY-70} L{x+6},{GY-70} Q{x-4},{GY-40} {x},{GY} Z", f)
                + L(f"M{x+6},{GY-52} L{x+60},{GY-52}", W if f == R else A, 4))
    return o + baby(620, R) + baby(730, R)
S[29] = s29

# 30 Vor dem Sport in die Praxis: Stethoskop und Turnschuh
def s30():
    o = L(f"M200,{GY-330} Q190,{GY-200} 290,{GY-180} Q390,{GY-200} 380,{GY-330}", w=12) + L(f"M200,{GY-330} Q190,{GY-200} 290,{GY-180} Q390,{GY-200} 380,{GY-330}", W, 2)
    o += C(200, GY - 336, 10, A) + C(380, GY - 336, 10, A)
    o += L(f"M290,{GY-180} C290,{GY-60} 430,{GY-40} 460,{GY-120}", w=12) + L(f"M290,{GY-180} C290,{GY-60} 430,{GY-40} 460,{GY-120}", W, 2)
    o += C(470, GY - 160, 44, R) + C(470, GY - 160, 20, W)
    o += sneaker(600, GY, 1.0)
    return o
S[30] = s30

# 31 Akupunktur: Rücken mit drei Nadeln
def s31():
    o = P(f"M330,{GY} C320,{GY-80} 300,{GY-130} 296,{GY-170} C290,{GY-230} 236,{GY-250} 246,{GY-292} C256,{GY-326} 330,{GY-328} 404,{GY-334} Q440,{GY-338} 446,{GY-372} L514,{GY-372} Q520,{GY-338} 556,{GY-334} C630,{GY-328} 704,{GY-326} 714,{GY-292} C724,{GY-250} 670,{GY-230} 664,{GY-170} C660,{GY-130} 640,{GY-80} 630,{GY} Z", W)
    o += L(f"M480,{GY-330} L480,{GY-10}", "#C9A9B3", 7, 'stroke-dasharray="1 20"')
    o += L(f"M360,{GY-250} q30,30 70,24 M600,{GY-250} q-30,30 -70,24", "#C9CEC4", 5)
    for x, y, a in [(410, GY - 170, -14), (550, GY - 170, 14), (480, GY - 80, 0)]:
        o += G(L("M0,0 L0,-80", w=4) + C(0, -86, 10, R, A, 4), x, y, 1, a)
    return o
S[31] = s31

# 32 Stich in der Wade: Tennisschläger, Ball, roter Blitz
def s32():
    head = E(0, -110, 90, 120)
    strings = "".join(L(f"M{x},-220 L{x},0", A, 3) for x in range(-60, 70, 30)) + "".join(L(f"M-80,{y} L80,{y}", A, 3) for y in range(-200, -10, 30))
    clip = '<clipPath id="rk"><ellipse cx="0" cy="-110" rx="84" ry="114"/></clipPath>'
    racket = clip + head + f'<g clip-path="url(#rk)">{strings}</g>' + E(0, -110, 90, 120, "none") + T("M0,10 L0,130", 22) + RR(-16, 80, 32, 60, 10, R)
    o = G(racket, 300, GY - 140, 1, -50, False, 0, 0)
    o += C(560, GY - 44, 44) + L(f"M524,{GY-70} q36,26 0,52 M596,{GY-70} q-36,26 0,52", w=4)
    o += P(f"M760,{GY-330} L700,{GY-200} L750,{GY-200} L700,{GY-70} L830,{GY-230} L770,{GY-230} L810,{GY-330} Z", R)
    return o
S[32] = s32

# 33 Eisenmangel: leerer Akku
def s33():
    o = RR(180, GY - 260, 420, 200, 30) + RR(600, GY - 200, 40, 80, 10, TD[2])
    o += RR(208, GY - 232, 84, 144, 12, R)
    for i in range(1, 4):
        o += RR(208 + i * 96, GY - 232, 84, 144, 12, "none", "#C9CEC4", 4)
    o += sneaker(680, GY, 0.82)
    return o
S[33] = s33

# 34 Kohlenhydrate: Nudelteller zwischen Wecker und Fahrradhelm
def s34():
    o = C(200, GY - 130, 100) + L(f"M200,{GY-130} L200,{GY-196} M200,{GY-130} L250,{GY-110}", w=7)
    o += L(f"M130,{GY-40} l-20,40 M270,{GY-40} l20,40", w=8)
    o += C(130, GY - 236, 34, R) + C(270, GY - 236, 34, R)
    o += P(f"M340,{GY-90} L580,{GY-90} Q570,{GY} 460,{GY} Q350,{GY} 340,{GY-90} Z", W)
    o += P(f"M352,{GY-92} Q360,{GY-170} 460,{GY-176} Q560,{GY-170} 568,{GY-92} Z", TD[2])
    o += L(f"M380,{GY-110} q30,-40 60,0 q30,-40 60,0 q30,-40 50,-4 M400,{GY-140} q30,-30 60,0 q30,-30 60,0", w=5)
    o += P(f"M650,{GY} L880,{GY} Q900,{GY-170} 770,{GY-190} Q640,{GY-180} 650,{GY} Z", R)
    o += L(f"M700,{GY-150} Q770,{GY-176} 840,{GY-140} M680,{GY-96} Q770,{GY-136} 870,{GY-86}", W, 7)
    o += RR(640, GY - 34, 250, 30, 12, W)
    return o
S[34] = s34

# 35 Verletzt: Gehstützen, kleine Stufen zum Ziel
def s35():
    def crutch(x, rot):
        c = T("M0,0 L0,-300", 14) + RR(-30, -330, 60, 24, 10) + RR(-26, -170, 52, 18, 8, R)
        return G(c, x, GY, 1, rot)
    o = crutch(200, -8) + crutch(270, 8)
    o += stairs(420, GY, 3, 130, 60) + flag(760, GY - 180, 120)
    return o
S[35] = s35

# 36 Schiefe Füße: zwei Fußsohlen, ein Gewölbe rot
def s36():
    toes = C(42, -322, 26) + C(-6, -334, 18) + C(-38, -326, 16) + C(-60, -308, 14) + C(-72, -284, 12)
    foot = (P("M0,-300 C70,-300 95,-240 90,-160 C85,-90 70,-60 70,-20 C70,10 40,24 10,22 C-30,20 -50,0 -50,-40 C-50,-90 -70,-140 -70,-200 C-70,-260 -50,-300 0,-300 Z", W) + toes)
    arch_r = P("M58,-160 C44,-120 38,-86 44,-52 C24,-84 24,-124 32,-160 Z", R, R, 2)
    arch_g = P("M58,-160 C44,-120 38,-86 44,-52 C24,-84 24,-124 32,-160 Z", "#D6DBD2", "#D6DBD2", 2)
    o = G(foot + arch_r, 330, GY - 26, 1, -6)
    o += G(foot + arch_g, 600, GY - 26, 1, 6, True)
    return o
S[36] = s36
