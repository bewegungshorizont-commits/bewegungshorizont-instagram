"""Rendert Bewegungshorizont-Karussells (7 Slides, 1080 x 1350) aus JSON-Spezifikationen.

Aufruf:  python3 machine/render_post.py AUSGABEORDNER machine/specs/37.json [weitere.json ...]
Ergebnis: AUSGABEORDNER/NN/1.png ... 7.png und AUSGABEORDNER/_report.json (leer = alles passt).
Aufbau einer Spezifikation: siehe CONTENT_MACHINE.md.
"""
import sys, os, html, json, re, base64, shutil, subprocess, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ill
from playwright.sync_api import sync_playwright

def ensure_fonts():
    out = subprocess.run(["fc-list"], capture_output=True, text=True).stdout
    if "Inter Display" in out and "Inter" in out:
        return
    d = os.path.expanduser("~/.fonts"); os.makedirs(d, exist_ok=True)
    for f in os.listdir(os.path.join(HERE, "fonts")):
        if f.endswith(".otf"):
            shutil.copy(os.path.join(HERE, "fonts", f), d)
    subprocess.run(["fc-cache", "-f"], capture_output=True)

def b64(p):
    return "data:image/png;base64," + base64.b64encode(open(os.path.join(HERE, "assets", p), "rb").read()).decode()
LOGO = b64("logo-positiv.png")
LOGO_NEG = b64("logo-negativ.png")
e = html.escape

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;overflow:hidden}
body{font-family:Inter;color:#333D32;-webkit-font-smoothing:antialiased;text-rendering:geometricPrecision}
.s{position:relative;width:1080px;height:1350px;background:#fff}
.s.dark{background:#333D32;color:#fff}
.logo{position:absolute;left:78px;top:62px;width:338px}
.logobox{position:absolute;left:72px;top:54px;width:362px;height:122px;background:#fff;border-radius:12px}
.logobox img{position:absolute;left:14px;top:9px;width:334px}
.hd{position:absolute;left:546px;top:84px;font-weight:700;font-size:20px;letter-spacing:.03em;text-transform:uppercase;line-height:1}
.hd b{display:block;margin-top:16px;font-weight:600;color:#CC0040}
.dark .hd b{color:#F7829E}
.rule{position:absolute;left:76px;right:76px;top:222px;height:5px;background:#CC0040}
.kick{position:absolute;left:76px;top:278px;font-weight:700;font-size:25px;letter-spacing:.04em;text-transform:uppercase;color:#CC0040;line-height:1.1}
.dark .kick{color:#F7829E}
.hair{position:absolute;left:76px;right:76px;top:331px;height:3px;background:#DEE1DD}
.main{position:absolute;left:76px;right:76px;top:382px;bottom:210px;display:flex;flex-direction:column}
.main>*{flex-shrink:0}
h1,h2{font-family:"Inter Display";font-weight:700;text-transform:uppercase;letter-spacing:-.005em;text-wrap:balance;line-height:1.02}
h2{font-size:84px;min-height:290px}
h2.data{color:#CC0040;font-size:100px}
.box{margin-top:30px;min-height:300px;border-radius:12px;padding:36px 40px 40px;font-size:43px;line-height:1.36;background:#F2F3F1;text-wrap:pretty}
.box .lab{font-weight:700;font-size:23px;letter-spacing:.05em;text-transform:uppercase;color:#CC0040;line-height:1;margin-bottom:22px}
.box.d{background:#333D32;color:#fff}.box.d .lab{color:#F7829E}
.box.l{background:#fff;border:2px solid #E0E3DF;border-left:12px solid #CC0040;border-radius:4px 12px 12px 4px}
.box.p{background:#FBEBF0;border-top:12px solid #CC0040;border-radius:4px 4px 12px 12px}
.tag{position:absolute;left:78px;top:1162px;font-weight:600;font-size:21px;letter-spacing:.05em;text-transform:uppercase;color:#6B736A}
.ft{position:absolute;left:76px;right:76px;top:1250px;height:2px;background:#DEE1DD}
.dark .ft{background:rgba(255,255,255,.22)}
.fl,.fr{position:absolute;top:1279px;font-size:21px;letter-spacing:.05em;line-height:1}
.fl{left:78px;font-weight:600;color:#6B736A}.dark .fl{color:rgba(255,255,255,.72)}
.fr{right:78px;font-weight:700;color:#CC0040}.dark .fr{color:#F7829E}
/* Cover */
.cov{position:absolute;left:76px;right:76px;top:342px;display:flex;flex-direction:column;align-items:flex-start}
h1{font-size:100px;line-height:1.0;color:#fff;width:100%}
.panel{position:absolute;left:0;right:0;top:800px;bottom:0}
.ill{position:absolute;left:76px;top:822px;width:928px;height:430px}
.hz{position:absolute;left:0;right:0;top:1208px;height:3px;background:#333D32}
.pill.pe{position:absolute;left:76px;top:771px;margin:0}
.cv .cov{top:282px}.cv .ft{display:none}.cv .fl{color:#4F584E !important}.cv .fr{color:#CC0040 !important}
.pill{margin-top:64px;background:#CC0040;color:#fff;font-weight:700;font-size:27px;letter-spacing:.05em;text-transform:uppercase;padding:15px 24px 14px;border-radius:8px;line-height:1}
.sub1{position:absolute;left:76px;right:76px;font-family:"Inter Display";font-weight:700;font-size:46px;line-height:1.08;text-transform:uppercase;text-wrap:balance}
.lead{position:absolute;left:76px;right:120px;font-size:30px;line-height:1.35;color:rgba(255,255,255,.8)}
/* CTA */
.cta1{position:absolute;left:76px;right:76px;top:330px;font-family:"Inter Display";font-weight:700;font-size:82px;line-height:1.0;text-transform:uppercase}
.ctab{position:absolute;left:76px;right:76px;top:556px;background:#CC0040;border-radius:12px;padding:30px 36px;font-weight:700;font-size:40px;line-height:1.18;text-transform:uppercase;letter-spacing:.01em;text-wrap:balance}
.url{position:absolute;left:78px;top:772px;font-weight:700;font-size:48px;line-height:1}
.qr{position:absolute;left:76px;right:76px;top:858px;height:2px;background:rgba(255,255,255,.22)}
.qh{position:absolute;left:78px;top:892px;font-weight:700;font-size:26px;letter-spacing:.04em;text-transform:uppercase;color:#F7829E}
.ql{position:absolute;left:78px;right:90px;top:942px;font-size:28px;line-height:1.4}
.ql .qn2{margin-top:26px;font-size:21px;line-height:1.35;color:rgba(255,255,255,.66)}
.ql p+p{margin-top:10px}
.qn{position:absolute;left:78px;right:90px;top:1176px;font-size:21px;line-height:1.35;color:rgba(255,255,255,.66)}
/* Post 01 */
.cards{display:flex;gap:20px;margin-top:4px}
.card{flex:1;background:#F2F3F1;border-radius:12px;padding:22px 24px 24px}
.card .num{font-family:"Inter Display";font-weight:700;font-size:96px;line-height:1;color:#CC0040}
.card .cl{margin-top:16px;font-weight:700;font-size:23px;letter-spacing:.04em;text-transform:uppercase;line-height:1.2}
.t1{font-weight:700;font-size:36px;line-height:1.25;margin-top:36px}
.t2{font-size:34px;line-height:1.38;margin-top:14px;color:#4F584E}
.qs{font-weight:600;font-size:23px;color:#CC0040;margin-top:24px;letter-spacing:.01em}
.rb{border-radius:12px;padding:26px 32px 30px;margin-top:22px}
.rb .rt{font-family:"Inter Display";font-weight:700;font-size:40px;text-transform:uppercase;line-height:1;margin-bottom:14px}
.rb .rx{font-size:33px;line-height:1.34}
.rb.d{background:#333D32;color:#fff}.rb.p{background:#FBEBF0}.rb.p .rt{color:#CC0040}
.note{font-size:29px;line-height:1.36;margin-top:26px}.note b{font-weight:700}
ol.li{list-style:none;margin-top:6px}
ol.li li{display:flex;gap:26px;padding:19px 0;border-bottom:2px solid #E0E3DF}
ol.li li:last-child{border-bottom:0}
ol.li .no{flex:0 0 66px;height:58px;border-radius:8px;background:#CC0040;color:#fff;font-weight:700;font-size:28px;display:flex;align-items:center;justify-content:center}
ol.li .lt{font-weight:700;font-size:30px;text-transform:uppercase;letter-spacing:.01em;line-height:1.15}
ol.li .lx{font-size:30px;line-height:1.36;color:#4F584E;margin-top:8px}
.redline{font-weight:700;font-size:34px;line-height:1.28;color:#CC0040;margin-top:28px;text-wrap:balance}
"""

FIT = """
() => {
  const issues=[];
  document.querySelectorAll('[data-fit]').forEach(el=>{
    const [maxL,minF]=el.dataset.fit.split(',').map(Number);
    let f=parseFloat(getComputedStyle(el).fontSize);
    const over=()=>{const lh=parseFloat(getComputedStyle(el).lineHeight);
      const r=document.createRange(); r.selectNodeContents(el);
      const lines=Math.round(r.getBoundingClientRect().height/lh);
      return lines>maxL || el.scrollWidth>el.clientWidth+1;};
    while(over() && f>minF){f-=2; el.style.fontSize=f+'px';}
    if(over()) issues.push('fit '+el.textContent.slice(0,40));
  });
  // Überlauf-Check: nichts darf in Tagline/Fußzeile ragen
  const limit = document.querySelector('.tag') ? 1140 : 1236;
  document.querySelectorAll('.main > *, .ql, .ctab, .lead, .sub1').forEach(el=>{
    const b=el.getBoundingClientRect(); if(b.bottom>limit) issues.push('overflow '+el.className+' '+Math.round(b.bottom));
  });
  const cv=document.querySelector('.cov'); if(cv && cv.getBoundingClientRect().bottom>758) issues.push('cover '+Math.round(cv.getBoundingClientRect().bottom));
  const m=document.querySelector('.main'); if(m && m.scrollHeight>m.clientHeight+1) issues.push('main scroll '+m.scrollHeight);
  return issues;
}
"""

def frame(dark, cat, page, inner, tag=None, cls=""):
    logo = f'<img class="logo" src="{LOGO_NEG}">' if dark else f'<img class="logo" src="{LOGO}">'
    t = f'<div class="tag">{e(tag)}</div>' if tag else ""
    return (f'<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="s{" dark" if dark else ""} {cls}">{logo}<div class="hd">Bewegungshorizont&nbsp;&nbsp;/&nbsp;&nbsp;Wissen<b>{e(cat)}</b></div>'
            f'<div class="rule"></div>{inner}{t}<div class="ft"></div><div class="fl">GESUNDHEIT IST TRAINIERBAR.</div>'
            f'<div class="fr">{page}&thinsp;/&thinsp;7</div></div></body></html>')

KICK = ["Die kurze Antwort", "Was die Daten zeigen", "Genauer hinsehen", "Wichtige Einordnung", "Für deinen Alltag"]
LAB = [None, "Ergebnis der Untersuchung", "Der zweite Blick", "Was zu beachten ist", "Dein nächster Schritt"]
BOX = ["", "", "d", "l", "p"]
NAMES = ["01_Cover", "02_Antwort", "03_Daten", "04_Einordnung", "05_Grenzen", "06_Praxis", "07_CTA_und_Quellen"]
CTA = {"A": "Betreutes Training und Prävention in Grünberg.", "B": "Wissen teilen. Gesundheit verstehen."}
NOTE = "Ausführliche Quellenangaben mit Links am Ende der Caption."

def tagline(k, p):
    return ["Wissen statt Mythen.",
            "Beobachtung ist nicht automatisch Ursache." if p["obs"] else "Zahlen brauchen Kontext.",
            "Wissenschaft richtig einordnen.", "Keine pauschalen Versprechen.", "Dranbleiben statt übertreiben."][k]



def illu(spec):
    tone = spec.get("tone", spec["n"] % 3)
    if spec.get("svg"):
        art = spec["svg"]
    elif spec.get("scene_file"):
        path = os.path.join(HERE, spec["scene_file"])
        m = importlib.util.spec_from_file_location("scene_mod", path); mod = importlib.util.module_from_spec(m); m.loader.exec_module(mod)
        art = mod.scene()
    else:
        art = ill.S[spec["scene"]]()
    return (f'<div class="panel" style="background:{ill.TONE[tone]}"></div><div class="hz"></div>'
            f'<svg class="ill" viewBox="0 -15 928 430">{art}</svg>')

def slides(spec):
    p = dict(spec); cat = p["cat"]; S = []
    kick = p.get("kicker")
    kick_html = f'<div class="kick">{e(kick).replace("  ", "&nbsp;&nbsp;")}</div>' if kick else ""
    S.append(frame(True, cat, 1,
        kick_html +
        f'<div class="cov"><h1 data-fit="4,64">{e(p["cover"])}</h1></div>' + illu(p) +
        '<div class="pill pe">Zur Antwort wischen&nbsp;&nbsp;→</div>', cls="cv"))
    for k, (h, b) in enumerate(p["slides"]):
        data = k == 1
        lab = LAB[k]
        if (data and not re.search(r"\d", h)) or b[:1].islower():
            lab = None
        hcls = ' class="data"' if data else ""
        fit = "2,72" if data else "3,62"
        labh = f'<div class="lab">{e(lab)}</div>' if lab else ""
        inner = (f'<div class="kick">{e(KICK[k])}</div><div class="hair"></div>'
                 f'<div class="main"><h2{hcls} data-fit="{fit}">{e(h)}</h2>'
                 f'<div class="box {BOX[k]}">{labh}{e(b)}</div></div>')
        S.append(frame(False, cat, k + 2, inner, tagline(k, p)))
    src = "".join(f"<p>{e(x.strip())}</p>" for x in re.split(r";\s(?=[A-ZÄÖÜ][a-zäöü]+ [A-Z]|DZSM)", p["src"]))
    S.append(frame(True, cat, 7,
        f'<div class="cta1">Stärker bleiben.<br>Besser bewegen.</div><div class="ctab">{e(CTA[p["var"]])}</div>'
        f'<div class="url">bewegungshorizont.de</div><div class="qr"></div><div class="qh">Wissenschaftliche Quellen</div>'
        f'<div class="ql">{src}<p class="qn2">{NOTE}</p></div>'))
    return S

def chrome():
    for c in ("/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser"):
        if os.path.exists(c):
            return c
    return None

def main():
    out = sys.argv[1]; specs = sys.argv[2:]
    ensure_fonts()
    report = {}
    with sync_playwright() as pw:
        exe = chrome()
        b = pw.chromium.launch(executable_path=exe, args=["--font-render-hinting=none"]) if exe else pw.chromium.launch(args=["--font-render-hinting=none"])
        pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        for sp in specs:
            spec = json.load(open(sp, encoding="utf-8"))
            d = os.path.join(out, f'{spec["n"]:02d}'); os.makedirs(d, exist_ok=True)
            for k, h in enumerate(slides(spec), 1):
                pg.set_content(h, wait_until="load")
                pg.evaluate("document.fonts.ready")
                iss = pg.evaluate(FIT)
                pg.screenshot(path=os.path.join(d, f"{k}.png"))
                if iss:
                    report[f'{spec["n"]:02d}/{k}'] = iss
        b.close()
    json.dump(report, open(os.path.join(out, "_report.json"), "w"), ensure_ascii=False, indent=1)
    print("issues:", json.dumps(report, ensure_ascii=False))

if __name__ == "__main__":
    main()
