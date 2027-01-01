"""Draws every picture in this profile. Run: python make_art.py
Needs: pip install fonttools brotli, and the font files in ./fonts
Text becomes vector outlines, because GitHub blocks web fonts inside README images."""
import math, random
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

HERE = Path(__file__).parent
OUT = HERE / "assets"; OUT.mkdir(exist_ok=True)

# ---------- design tokens: change these and every picture follows ----------
INK, LINE = "#07090F", "#232A3A"
TEXT, MUTED = "#F2EFE8", "#A3ABBD"
EMBER, HOT, ICE = "#FF9A3D", "#FFE3B8", "#8FE3FF"   # noise, heat, proof
W = 1000

class Face:
    def __init__(self, file):
        self.f = TTFont(HERE / "fonts" / file)
        self.g, self.cmap = self.f.getGlyphSet(), self.f.getBestCmap()
        self.upm = self.f["head"].unitsPerEm
    def width(self, s, size):
        return sum(self.g[self.cmap[ord(c)]].width for c in s) * size / self.upm
    def draw(self, s, x, y, size, fill=TEXT, anchor="start"):
        k = size / self.upm
        if anchor == "end": x -= self.width(s, size)
        if anchor == "middle": x -= self.width(s, size) / 2
        pen = SVGPathPen(self.g, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
        for c in s:
            glyph = self.g[self.cmap[ord(c)]]
            glyph.draw(TransformPen(pen, (k, 0, 0, -k, x, y)))
            x += glyph.width * k
        return f'<path fill="{fill}" d="{pen.getCommands()}"/>'

DISPLAY = Face("chakra-petch-latin-700-normal.woff2")
BODY = Face("ibm-plex-sans-latin-500-normal.woff2")

def save(name, h, label, body, css="", defs="", w=W):
    (OUT / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}">'
        f'<title>{label}</title><style>{css}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>'
        f'<defs><clipPath id="card"><rect width="{w}" height="{h}" rx="18"/></clipPath>{defs}</defs>'
        f'<g clip-path="url(#card)"><rect width="{w}" height="{h}" fill="{INK}"/>{body}</g></svg>', encoding="utf-8")

def stars(rnd, n, h):
    return "".join(f'<circle cx="{rnd.uniform(0,W):.0f}" cy="{rnd.uniform(0,h):.0f}" r="{rnd.choice([.6,.8,1,1.5])}" '
                   f'fill="{rnd.choice([TEXT,ICE,HOT])}" opacity="{rnd.uniform(.15,.75):.2f}"/>' for _ in range(n))

# ---------- hero: a black hole. Chaotic disc = raw model output. Straight jet = verified output ----------
def hero():
    rnd, h = random.Random(7), 470
    cx, cy, hole = 705, 225, 62
    disc = ""
    for i in range(46):
        r = hole * 1.42 + i * 4.6
        heat = 1 - i / 46
        col = HOT if heat > .74 else EMBER if heat > .3 else "#C4532A"
        # dash lengths add up to 50, so a shift of 100 loops with no visible jump
        a = rnd.uniform(12, 30); b = rnd.uniform(1, 4); c = rnd.uniform(4, 12); d = 50 - a - b - c
        disc += (f'<ellipse class="o" rx="{r:.1f}" ry="{r*.2:.1f}" pathLength="100" stroke="{col}" '
                 f'stroke-width="{rnd.uniform(.8,3.6):.1f}" opacity="{(.25+.7*heat)*rnd.uniform(.55,1):.2f}" '
                 f'stroke-dasharray="{a:.1f} {b:.1f} {c:.1f} {d:.1f}" style="animation-duration:{9*(r/88)**1.5:.1f}s;animation-delay:-{rnd.uniform(0,60):.1f}s" stroke-dashoffset="{rnd.uniform(0,50):.1f}"/>')
    lens = "".join(f'<circle r="{hole+3+i*2.6:.1f}" stroke="{HOT if i<4 else EMBER}" stroke-width="{2.4-i*.13:.1f}" '
                   f'opacity="{.95-i*.075:.2f}"/>' for i in range(12))
    jet = ""
    for side in (-1, 1):
        for j in range(3):
            x = (j - 1) * 13
            jet += f'<path d="M{x*.35:.1f} {side*(hole+6)}L{x*2.3:.1f} {side*430}" stroke="{ICE}" stroke-width="1" opacity=".4"/>'
            for n in range(13):
                t = n / 12; y = side * (hole + 14 + 360 * t ** 1.15); xx = x * (.35 + 1.95 * (abs(y) - hole) / 368)
                jet += (f'<rect class="n" x="{xx-2.6:.1f}" y="{y-2.6:.1f}" width="5.2" height="5.2" fill="{ICE}" '
                        f'style="animation-delay:{n*.16:.2f}s"/>')
    defs = (f'<radialGradient id="glow"><stop offset="0" stop-color="{EMBER}" stop-opacity=".5"/><stop offset=".45" stop-color="#8A3418" stop-opacity=".22"/><stop offset="1" stop-color="{INK}" stop-opacity="0"/></radialGradient>'
            f'<linearGradient id="dop" x1="0" x2="1"><stop offset="0" stop-color="#fff"/><stop offset=".55" stop-color="#bbb"/><stop offset="1" stop-color="#555"/></linearGradient>'
            f'<mask id="m" maskUnits="userSpaceOnUse" x="-320" y="-90" width="640" height="180"><rect x="-320" y="-90" width="640" height="180" fill="url(#dop)"/></mask>'
            f'<linearGradient id="shade" x1="0" x2="1"><stop offset=".3" stop-color="{INK}"/><stop offset=".62" stop-color="{INK}" stop-opacity="0"/></linearGradient>'
            f'<clipPath id="back"><rect x="-320" y="-90" width="640" height="90"/></clipPath><clipPath id="front"><rect x="-320" y="0" width="640" height="90"/></clipPath>'
            f'<filter id="b" x="-20%" y="-60%" width="140%" height="220%"><feGaussianBlur stdDeviation="7"/></filter>'
            f'<g id="disc" fill="none" mask="url(#m)">{disc}</g>')
    css = ('.o{animation:spin linear infinite}@keyframes spin{to{stroke-dashoffset:-100}}'
           '.n{animation:send 2.1s ease-in-out infinite}@keyframes send{0%,60%,100%{opacity:.3}20%{opacity:1}}')
    body = (stars(rnd, 170, h) +
            f'<ellipse cx="{cx}" cy="{cy}" rx="420" ry="250" fill="url(#glow)"/>'
            f'<g transform="translate({cx} {cy}) rotate(-16)">{jet}'
            f'<g clip-path="url(#back)"><use href="#disc"/></g>'
            f'<g fill="none" filter="url(#b)" opacity=".8">{lens}</g><g fill="none">{lens}</g>'
            f'<circle r="{hole}" fill="#020306"/>'
            f'<g clip-path="url(#front)"><use href="#disc"/></g></g>'
            f'<rect width="{W}" height="{h}" fill="url(#shade)"/>' +
            DISPLAY.draw("Antariksha", 48, 168, 74) + DISPLAY.draw("Mandal", 48, 242, 74) +
            BODY.draw("I build AI agents,", 50, 312, 28, TEXT) +
            BODY.draw("then make them prove it.", 50, 348, 28, TEXT) +
            BODY.draw("BCA in AI and ML, West Bengal", 50, 420, 22, MUTED))
    save("hero.svg", h, "Antariksha Mandal. I build AI agents, then make them prove it. Art: a black hole whose chaotic disc turns into a straight, ordered jet.", body, css, defs)

def frame(title, l1, l2, colour):
    return (DISPLAY.draw(title, 40, 78, 46) + BODY.draw(l1, 41, 124, 24, MUTED) + BODY.draw(l2, 41, 156, 24, MUTED) +
            f'<rect x=".75" y=".75" width="{W-1.5}" height="258.5" rx="17" fill="none" stroke="{LINE}" stroke-width="1.5"/>')

# ---------- Dishari: one dot per account, 994 in total, 19 flagged ----------
def dishari():
    rnd = random.Random(19); cols, rows = 71, 14
    bad = set(rnd.sample(range(cols * rows), 19)); x0, y0, s = 486, 48, 6.7
    dots = lit = ""
    for i in range(cols * rows):
        x, y = x0 + (i % cols) * s, y0 + (i // cols) * 9.6
        if i in bad:
            lit += f'<circle class="f" cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{EMBER}" style="animation-delay:{(i%cols)/cols*4:.2f}s"/>'
        else: dots += f'M{x:.1f} {y:.1f}h.01'
    css = ('.f{animation:f 6s infinite}@keyframes f{0%,100%{opacity:.55}6%{opacity:1}60%{opacity:1}}'
           '.s{animation:s 6s linear infinite}@keyframes s{0%{transform:translateX(0);opacity:.9}66%{transform:translateX(470px);opacity:.9}70%,100%{transform:translateX(470px);opacity:0}}')
    body = (frame("Dishari", "Checks loans against", "RBI circulars, with quotes", ICE) +
            f'<path d="{dots}" stroke="#4A556E" stroke-width="3.4" stroke-linecap="round"/>{lit}'
            f'<path class="s" d="M{x0-4} 36V186" stroke="{ICE}" stroke-width="2"/>' +
            BODY.draw("994 test loans,", 484, 226, 24, TEXT) +
            BODY.draw("19 of 19 breaches caught", 484 + BODY.width("994 test loans, ", 24), 226, 24, EMBER))
    save("dishari.svg", 260, "Dishari. 994 synthetic loan accounts drawn as dots; all 19 planted breaches are lit.", body, css)

# ---------- PostCare: a slow trend that single readings would miss ----------
def postcare():
    pts = [(500, 158), (565, 154), (630, 160), (695, 150), (760, 128), (825, 96), (890, 58)]
    d = "M" + "L".join(f"{x} {y}" for x, y in pts)
    grid = "".join(f'<path d="M{x} 44V176" stroke="{LINE}"/>' for x, _ in pts)
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="{INK}" stroke="{EMBER if i>3 else ICE}" stroke-width="3"/>' for i, (x, y) in enumerate(pts))
    css = ('.t{stroke-dasharray:100;animation:t 6s ease-out infinite}@keyframes t{0%{stroke-dashoffset:100}45%,100%{stroke-dashoffset:0}}'
           '.p{transform-origin:890px 58px;animation:p 2s ease-out infinite}@keyframes p{0%{transform:scale(.4);opacity:.9}100%{transform:scale(1);opacity:0}}')
    body = (frame("PostCare AI", "Three agents watch heart", "patients after discharge", ICE) + grid +
            f'<path d="{d}" fill="none" stroke="{LINE}" stroke-width="4"/>'
            f'<path class="t" pathLength="100" d="{d}" fill="none" stroke="url(#g)" stroke-width="4" stroke-linejoin="round"/>'
            f'<circle class="p" cx="890" cy="58" r="34" fill="none" stroke="{EMBER}" stroke-width="3"/>{dots}' +
            BODY.draw("Reads the trend,", 484, 226, 24, TEXT) +
            BODY.draw("not one bad day", 484 + BODY.width("Reads the trend, ", 24), 226, 24, EMBER))
    save("postcare.svg", 260, "PostCare AI. An illustrative seven-day trend line that starts steady, then climbs to an alert.", body, css,
         f'<linearGradient id="g" gradientUnits="userSpaceOnUse" x1="690" x2="800" y1="0" y2="0"><stop stop-color="{ICE}"/><stop offset="1" stop-color="{EMBER}"/></linearGradient>')

# ---------- Din 45: interest that compounds monthly once day 45 passes ----------
def din45():
    bars = ""
    for i in range(18):
        late = i - 3                                     # 3 bars of 15 days = day 45
        hgt = 34 if late < 0 else 34 * 1.085 ** late     # curve exaggerated so the shape is readable
        x = 490 + i * 26
        bars += f'<rect class="{"b" if late>=0 else ""}" x="{x}" y="{176-hgt:.1f}" width="17" height="{hgt:.1f}" rx="2" fill="{EMBER if late>=0 else "#4A556E"}" style="animation-delay:{max(late,0)*.09:.2f}s"/>'
    css = '.b{transform-box:fill-box;transform-origin:bottom;animation:b 6s ease-out infinite backwards}@keyframes b{0%{transform:scaleY(.3)}14%,100%{transform:none}}'
    body = (frame("Din 45", "Drafts the legal notice", "when a buyer pays late", ICE) + bars +
            f'<path d="M563.5 64V182" stroke="{ICE}" stroke-width="2"/>' + BODY.draw("Day 45", 574, 82, 22, ICE) +
            BODY.draw("After that, interest at", 484, 226, 24, TEXT) +
            BODY.draw("3x the bank rate", 484 + BODY.width("After that, interest at ", 24), 226, 24, EMBER))
    save("din45.svg", 260, "Din 45. Bars stay flat until day 45, then interest compounds. Not to scale.", body, css)

def button(name, text):
    w = round(BODY.width(text, 20) + 44)
    save(name, 46, text, f'<rect x="1" y="1" width="{w-2}" height="44" rx="17" fill="none" stroke="{EMBER}" stroke-width="2"/>' + BODY.draw(text, w/2, 30, 20, TEXT, "middle"), w=w)

if __name__ == "__main__":
    hero(); dishari(); postcare(); din45()
    button("btn-linkedin.svg", "LinkedIn"); button("btn-email.svg", "Email me"); button("btn-demo.svg", "Try PostCare live")
    for f in sorted(OUT.glob("*.svg")): print(f"{f.name:20} {f.stat().st_size/1024:.0f} KB")
