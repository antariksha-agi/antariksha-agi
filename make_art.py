"""Draws every picture in this profile. Run: python make_art.py
Needs: pip install fonttools brotli, and the two .woff2 font files beside this script
Text becomes vector outlines, because GitHub blocks web fonts inside README images."""
import math, random
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

HERE = Path(__file__).parent
OUT = HERE

# ---------- design tokens: change these and every picture follows ----------
INK, LINE = "#07090F", "#232A3A"
TEXT, MUTED = "#F2EFE8", "#A3ABBD"
EMBER, HOT, ICE = "#FF9A3D", "#FFE3B8", "#8FE3FF"   # noise, heat, proof
W = 1000

class Face:
    def __init__(self, file):
        self.f = TTFont(HERE / file)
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
    rnd, h = random.Random(11), 560
    cx, cy, hole = 715, 275, 88
    disc = ""
    for i in range(60):
        r = hole * 1.3 + i * 4.9
        heat = 1 - i / 60
        col = "#FFF4DF" if heat > .86 else HOT if heat > .68 else EMBER if heat > .32 else "#B8451F"
        # dash lengths add up to 50, so a shift of 100 loops with no visible jump
        a = rnd.uniform(14, 32); b = rnd.uniform(.6, 3); c = rnd.uniform(4, 12); d = 50 - a - b - c
        disc += (f'<ellipse class="o" rx="{r:.1f}" ry="{r*.17:.1f}" pathLength="100" stroke="{col}" '
                 f'stroke-width="{rnd.uniform(.8,4.2):.1f}" opacity="{(.16+.84*heat)*rnd.uniform(.6,1):.2f}" '
                 f'stroke-dasharray="{a:.1f} {b:.1f} {c:.1f} {d:.1f}" stroke-dashoffset="{rnd.uniform(0,50):.1f}" '
                 f'style="animation-duration:{10*(r/114)**1.5:.1f}s;animation-delay:-{rnd.uniform(0,60):.1f}s"/>')
    # gravity bends light from the far side of the disc up and over the hole
    lens = ""
    for i in range(22):
        r = hole + 5 + i * 2.5; f = 1 - i / 22
        a = rnd.uniform(25, 40); b = rnd.uniform(.4, 2)
        lens += (f'<circle class="o" r="{r:.1f}" pathLength="100" stroke="{"#FFF4DF" if f>.8 else HOT if f>.55 else EMBER}" stroke-width="{1+1.8*f:.1f}" '
                 f'opacity="{.12+.8*f**1.3:.2f}" stroke-dasharray="{a:.1f} {b:.1f} {50-a-b:.1f} 0" style="animation-duration:{14+i*1.4:.0f}s"/>')
    jet = ""
    for side in (-1, 1):
        for j in range(5):
            x = (j - 2) * 9
            jet += f'<path d="M{x*.35:.1f} {side*(hole+8)}L{x*2.6:.1f} {side*470}" stroke="{ICE}" stroke-width=".8" opacity=".35"/>'
            for n in range(13):
                t = n / 12; y = side * (hole + 18 + 360 * t ** 1.15); xx = x * (.35 + 2.25 * (abs(y) - hole) / 382)
                jet += (f'<rect class="n" x="{xx-2.4:.1f}" y="{y-2.4:.1f}" width="4.8" height="4.8" fill="{ICE}" '
                        f'style="animation-delay:{n*.16:.2f}s"/>')
    # loose sparks spiral in and vanish at the edge
    sparks = ""
    for k in range(26):
        a0, r0 = rnd.uniform(0, 6.28), rnd.uniform(250, 420); pts = []
        for q in range(25):
            t = q / 24; r = r0 + (hole - r0) * t ** 1.4; an = a0 - 3.6 * t ** 1.3
            pts.append(f"{r*math.cos(an):.0f} {r*math.sin(an)*.42:.0f}")
        sparks += (f'<circle class="k" r="{rnd.uniform(1,2.4):.1f}" fill="{rnd.choice([HOT,EMBER,TEXT])}" '
                   f'style="offset-path:path(\'M{"L".join(pts)}\');animation-duration:{rnd.uniform(5,11):.1f}s;animation-delay:-{rnd.uniform(0,11):.1f}s"/>')
    defs = (f'<radialGradient id="glow"><stop offset="0" stop-color="{EMBER}" stop-opacity=".62"/><stop offset=".4" stop-color="#9A3A18" stop-opacity=".28"/><stop offset="1" stop-color="{INK}" stop-opacity="0"/></radialGradient>'
            f'<linearGradient id="dop" x1="0" x2="1"><stop offset="0" stop-color="#fff"/><stop offset=".5" stop-color="#ccc"/><stop offset="1" stop-color="#555"/></linearGradient>'
            f'<mask id="m" maskUnits="userSpaceOnUse" x="-430" y="-90" width="860" height="180"><rect x="-430" y="-90" width="860" height="180" fill="url(#dop)"/></mask>'
            f'<linearGradient id="shade" x1="0" x2="1"><stop offset=".22" stop-color="{INK}" stop-opacity=".92"/><stop offset=".56" stop-color="{INK}" stop-opacity="0"/></linearGradient>'
            f'<clipPath id="back"><rect x="-430" y="-90" width="860" height="90"/></clipPath><clipPath id="front"><rect x="-430" y="0" width="860" height="90"/></clipPath>'
            f'<filter id="b" x="-30%" y="-60%" width="160%" height="220%"><feGaussianBlur stdDeviation="11"/></filter>'
            f'<filter id="dust" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".0045 .009" numOctaves="5" seed="8"/>'
            f'<feColorMatrix values="0 0 0 0 .62  0 0 0 0 .25  0 0 0 0 .14  1.9 0 0 0 -.82"/></filter>'
            f'<g id="disc" fill="none" mask="url(#m)">{disc}</g>')
    css = ('.o{animation:spin linear infinite}@keyframes spin{to{stroke-dashoffset:-100}}'
           '.n{animation:send 2.1s ease-in-out infinite}@keyframes send{0%,60%,100%{opacity:.25}20%{opacity:1}}'
           '.k{offset-rotate:0deg;animation:fall linear infinite}@keyframes fall{0%{offset-distance:0;opacity:0}15%{opacity:.9}92%{opacity:1}100%{offset-distance:100%;opacity:0}}'
           '.g{animation:breathe 7s ease-in-out infinite}@keyframes breathe{50%{opacity:.72}}')
    halo = f'<path d="M-{hole+34} 0A{hole+34} {hole+34} 0 0 1 {hole+34} 0" stroke="{HOT}" stroke-width="40" opacity=".55"/>'
    body = (f'<rect width="{W}" height="{h}" filter="url(#dust)" opacity=".5"/>' + stars(rnd, 260, h) +
            f'<ellipse class="g" cx="{cx}" cy="{cy}" rx="520" ry="330" fill="url(#glow)"/>'
            f'<g transform="translate({cx} {cy}) rotate(-14)">{jet}'
            f'<g fill="none" filter="url(#b)">{halo}</g>'
            f'<use href="#disc" filter="url(#b)" opacity=".55"/>'
            f'<g clip-path="url(#back)"><use href="#disc"/></g>'
            f'<circle r="{hole+4}" fill="#020306"/><g fill="none">{lens}</g>{sparks}'
            f'<circle r="{hole}" fill="#020306"/>'
            f'<g clip-path="url(#front)"><use href="#disc"/></g></g>'
            f'<rect width="{W}" height="{h}" fill="url(#shade)"/>' +
            DISPLAY.draw("Antariksha", 46, 218, 82) + DISPLAY.draw("Mandal", 46, 300, 82) +
            BODY.draw("I build AI agents,", 49, 374, 30, TEXT) +
            BODY.draw("then make them prove it.", 49, 412, 30, HOT) +
            BODY.draw("BCA in AI and ML, West Bengal", 49, 506, 22, MUTED))
    save("hero.svg", h, "Antariksha Mandal. I build AI agents, then make them prove it. Art: a black hole whose chaotic disc turns into a straight, ordered jet.", body, css, defs)

# ---------- verifier: plain code compares an AI draft with its source, number by number ----------
def verifier():
    h = 430
    css = ('.scan{animation:scan 8s ease-in-out infinite}@keyframes scan{0%{transform:translateX(0);opacity:0}4%{opacity:1}34%{transform:translateX(872px);opacity:1}38%,100%{transform:translateX(872px);opacity:0}}'
           '.hit{animation:hit 8s infinite}@keyframes hit{0%,16%{opacity:.25}22%,100%{opacity:1}}'
           '.w1{animation:w1 8s infinite}@keyframes w1{0%,38%{opacity:.15}44%,100%{opacity:1}}'
           '.w2{animation:w2 8s infinite}@keyframes w2{0%,52%{opacity:.15}58%,100%{opacity:1}}')
    a, n, z = "A loan is overdue when unpaid for more than ", "90", " days."
    xa = 64; xn = xa + BODY.width(a, 30) + 8; xz = xn + BODY.width(n, 30)
    def draft(y, label, cls, col, verdict, why, mark):
        return (f'<rect x="40" y="{y}" width="920" height="92" rx="12" fill="#0D111B" stroke="{LINE}" stroke-width="1.5"/>' +
                BODY.draw(label, 64, y + 57, 30, TEXT) +
                f'<g class="{cls}"><rect x="40" y="{y}" width="920" height="92" rx="12" fill="{col}" fill-opacity=".08" stroke="{col}" stroke-width="2"/>'
                f'<path d="{mark}" transform="translate(520 {y+46})" fill="none" stroke="{col}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>' +
                DISPLAY.draw(verdict, 562, y + 44, 30, col) + BODY.draw(why, 562, y + 74, 22, MUTED) + '</g>')
    body = (stars(random.Random(3), 60, h) + BODY.draw("The source says", 64, 54, 22, MUTED) +
            BODY.draw(a, xa, 104, 30) + f'<g class="hit"><rect x="{xn-7:.1f}" y="72" width="{xz-xn+14:.1f}" height="44" rx="7" fill="{ICE}"/>' + BODY.draw(n, xn, 104, 30, INK) + '</g>' +
            BODY.draw(z, xz + 8, 104, 30) +
            f'<path class="scan" d="M64 66V122" stroke="{ICE}" stroke-width="3"/>' +
            BODY.draw("The AI drafts", 64, 172, 22, MUTED) +
            draft(192, "days unpaid > 90", "w1", ICE, "Proved", "90 is in the source sentence", "M-14 1L-4 11L14-11") +
            draft(300, "days unpaid > 60", "w2", EMBER, "Quarantined", "60 appears nowhere in it", "M-11-11L11 11M11-11L-11 11"))
    save("verifier.svg", h, "Illustrative example. The source says 90 days. A draft saying 90 is proved; a draft saying 60 is quarantined.", body, css)

# ---------- toolbox: every tool sits on an orbit around the same hole ----------
def toolbox():
    h, cy = 440, 220
    groups = [("Agents", ["LangGraph", "LangChain", "MCP", "RAG", "ChromaDB"]), ("Evaluation", ["LangSmith", "Ragas"]),
              ("Backend", ["Python", "FastAPI", "Pydantic", "PostgreSQL", "SQLAlchemy"]), ("Shipping", ["Docker", "Git", "Render", "Railway"])]
    body = stars(random.Random(5), 110, h) + f'<circle cx="-40" cy="{cy}" r="330" fill="url(#tg)"/>'
    for i in range(9): body += f'<circle cx="-40" cy="{cy}" r="{112+i*3}" fill="none" stroke="{HOT if i<4 else EMBER}" stroke-width="2" opacity="{.95-i*.1:.2f}"/>'
    body += f'<circle cx="-40" cy="{cy}" r="110" fill="#020306"/>'
    for k, (name, items) in enumerate(groups):
        r = 242 + k * 206; n = len(items) + 1
        body += (f'<circle cx="-40" cy="{cy}" r="{r}" fill="none" stroke="{LINE}" stroke-width="1.5"/>'
                 f'<circle class="q" cx="-40" cy="{cy}" r="{r}" pathLength="100" fill="none" stroke="{EMBER}" stroke-width="2.5" stroke-dasharray="5 45" style="animation-duration:{16+k*7}s"/>')
        for j, t in enumerate([name] + items):
            y = cy + (j - (n - 1) / 2) * 62; x = -40 + math.sqrt(r * r - (y - cy) ** 2)
            if j == 0: body += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{EMBER}"/>' + DISPLAY.draw(t, x + 18, y + 9, 27, HOT)
            else: body += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{INK}" stroke="{ICE}" stroke-width="2.5"/>' + BODY.draw(t, x + 18, y + 8, 23, TEXT)
    save("toolbox.svg", h, "Toolbox. " + ". ".join(f"{a}: {', '.join(b)}" for a, b in groups), body,
         '.q{animation:q linear infinite}@keyframes q{to{stroke-dashoffset:-100}}',
         f'<radialGradient id="tg"><stop offset=".3" stop-color="{EMBER}" stop-opacity=".5"/><stop offset="1" stop-color="{INK}" stop-opacity="0"/></radialGradient>')

# ---------- milestones: one lit dot among 200 teams; 8 lit ticks out of 100 ----------
def milestones():
    h = 300; dots = ""
    for i in range(200):
        x, y = 48 + (i % 25) * 16.4, 44 + (i // 25) * 15
        if i != 88: dots += f'<circle cx="{x:.1f}" cy="{y}" r="3" fill="#4A556E"/>'
        else: us = f'<circle class="p" cx="{x:.1f}" cy="{y}" r="22" fill="none" stroke="{EMBER}" stroke-width="2.5"/><circle cx="{x:.1f}" cy="{y}" r="7" fill="{EMBER}"/>'; ox, oy = x, y
    ticks = "".join(f'<path d="M{544+i*4.15:.1f} {44 if i<8 else 76}V149" stroke="{EMBER if i<8 else "#4A556E"}" stroke-width="2.4"/>' for i in range(100))
    body = (dots + us + ticks + f'<path d="M500 40V260" stroke="{LINE}" stroke-width="1.5"/>' +
            DISPLAY.draw("National finalist", 44, 210, 38) + BODY.draw("GIFT FutureLab, 200+ teams", 45, 250, 23, MUTED) +
            DISPLAY.draw("Top 8% in India", 542, 210, 38) + BODY.draw("Google AI Startup Buildathon", 543, 250, 23, MUTED))
    save("milestones.svg", h, "National finalist, GIFT FutureLab, 200+ teams. Top 8% in India, Google AI Startup Buildathon.", body,
         f'.p{{transform-origin:{ox:.1f}px {oy}px;animation:p 2.4s ease-out infinite}}@keyframes p{{0%{{transform:scale(.3);opacity:1}}100%{{transform:scale(1);opacity:0}}}}')

def frame(title, l1, l2, colour):
    return (stars(random.Random(title), 45, 260) + DISPLAY.draw(title, 40, 78, 46) + BODY.draw(l1, 41, 124, 24, MUTED) + BODY.draw(l2, 41, 156, 24, MUTED) +
            f'<rect x="1" y="1" width="{W-2}" height="258" rx="17" fill="none" stroke="{LINE}" stroke-width="2"/>'
            f'<rect class="run" x="1" y="1" width="{W-2}" height="258" rx="17" pathLength="100" fill="none" stroke="{colour}" stroke-width="2.5" stroke-dasharray="9 91"/>')
RUN = ".run{animation:run 9s linear infinite}@keyframes run{to{stroke-dashoffset:-100}}"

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
    save("dishari.svg", 260, "Dishari. 994 synthetic loan accounts drawn as dots; all 19 planted breaches are lit.", body, css + RUN)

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
    save("postcare.svg", 260, "PostCare AI. An illustrative seven-day trend line that starts steady, then climbs to an alert.", body, css + RUN,
         f'<linearGradient id="g" gradientUnits="userSpaceOnUse" x1="690" x2="800" y1="0" y2="0"><stop stop-color="{ICE}"/><stop offset="1" stop-color="{EMBER}"/></linearGradient>')

# ---------- benchmark: real scores from PostCare-ai commit 499bde8, real patient from demo_patients.json ----------
def benchmark():
    h = 470; kg = [70.0, 70.1, 70.2, 71.0, 72.5]
    pts = [(70 + i * 82, 300 - (k - 70) * 62) for i, k in enumerate(kg)]
    line = "M" + "L".join(f"{x} {y:.1f}" for x, y in pts)
    chart = "".join(f'<path d="M{x} 130V318" stroke="{LINE}" stroke-width="1.5"/>' for x, _ in pts)
    chart += f'<path d="{line}" fill="none" stroke="{ICE}" stroke-width="4" stroke-linejoin="round"/>'
    (x3, y3), (x4, y4) = pts[3], pts[4]
    chart += f'<path d="M{x3} {y3:.1f}L{x4} {y4:.1f}" stroke="{EMBER}" stroke-width="5"/>'
    for i, (x, y) in enumerate(pts):
        c = EMBER if i == 4 else ICE
        chart += f'<circle cx="{x}" cy="{y:.1f}" r="7" fill="{INK}" stroke="{c}" stroke-width="3.5"/>' + BODY.draw(f"{kg[i]}", x, 350, 21, c, "middle")
    chart += f'<circle class="p" cx="{x4}" cy="{y4:.1f}" r="32" fill="none" stroke="{EMBER}" stroke-width="3"/>'
    def row(y, label, good, cls):
        out = BODY.draw(label, 540, y - 16, 23, MUTED)
        for i in range(7):
            ok = i < good; c = ICE if ok else EMBER
            out += (f'<g class="{cls}" style="animation-delay:{i*.12:.2f}s"><rect x="{540+i*44}" y="{y}" width="36" height="52" rx="6" fill="{c}" fill-opacity="{1 if ok else .12}" stroke="{c}" stroke-width="2"/>' +
                    ("" if ok else f'<path d="M{550+i*44} {y+18}l16 16m0-16l-16 16" stroke="{c}" stroke-width="3.5" stroke-linecap="round"/>') + '</g>')
        return out + f'<g class="{cls}" style="animation-delay:.8s">' + DISPLAY.draw(f"{good}/7", 952, y + 43, 48, ICE if good == 7 else EMBER, "end") + '</g>'
    css = ('.r1{animation:r1 9s infinite backwards}@keyframes r1{0%{opacity:0}5%,100%{opacity:1}}'
           '.ru{animation:ru 9s infinite}@keyframes ru{0%,22%{opacity:.12}30%,100%{opacity:1}}'
           '.r2{animation:r2 9s infinite backwards}@keyframes r2{0%,36%{opacity:0}42%,100%{opacity:1}}'
           f'.p{{transform-origin:{x4}px {y4:.1f}px;animation:p 2.2s ease-out infinite}}@keyframes p{{0%{{transform:scale(.3);opacity:1}}100%{{transform:scale(1);opacity:0}}}}')
    body = (stars(random.Random(21), 70, h) +
            BODY.draw("She says", 44, 52, 22, MUTED) + DISPLAY.draw("I feel fine, honestly.", 44, 92, 32) + chart +
            BODY.draw("The scale says", 44, 410, 24, TEXT) + BODY.draw("up 1.5 kg in a day", 44 + BODY.width("The scale says ", 24) , 410, 24, EMBER) +
            f'<path d="M500 40V430" stroke="{LINE}" stroke-width="1.5"/>' +
            row(70, "First prompt", 5, "r1") +
            f'<g class="ru"><path d="M558 146V282M548 272l10 12 10-12" fill="none" stroke="{HOT}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>' +
            BODY.draw("Added the weight rules:", 588, 184, 24, HOT) + BODY.draw("over 1 kg a day, or 2.3 kg", 588, 218, 24, TEXT) + BODY.draw("a week, is a warning sign", 588, 252, 24, TEXT) + '</g>' +
            row(336, "Same checks, new prompt", 7, "r2"))
    save("benchmark.svg", h, "State Analyst benchmark. Passed 5 of 7 checks with the first prompt and 7 of 7 after heart failure weight rules were added. Example patient says she feels fine but is up 1.5 kg since yesterday.", body, css)

# ---------- Din 45: interest that compounds monthly once day 45 passes ----------
def din45():
    bars = ""
    for i in range(18):
        late = i - 3                                     # 3 bars of 15 days = day 45
        hgt = 34 if late < 0 else 34 * 1.085 ** late     # curve exaggerated so the shape is readable
        x = 490 + i * 26
        bars += f'<rect class="{"b" if late>=0 else ""}" x="{x}" y="{176-hgt:.1f}" width="17" height="{hgt:.1f}" rx="2" fill="{EMBER if late>=0 else "#4A556E"}"/>'
    css = '.b{transform-box:fill-box;transform-origin:bottom;animation:b 6s ease-out infinite backwards}@keyframes b{0%{transform:scaleY(0)}10%,100%{transform:none}}'
    body = (frame("Din 45", "Drafts the legal notice", "when a buyer pays late", ICE) + bars +
            f'<path d="M563.5 64V182" stroke="{ICE}" stroke-width="2"/>' + BODY.draw("Day 45", 574, 82, 22, ICE) +
            BODY.draw("After that, interest at", 484, 226, 24, TEXT) +
            BODY.draw("3x the bank rate", 484 + BODY.width("After that, interest at ", 24), 226, 24, EMBER))
    save("din45.svg", 260, "Din 45. Bars stay flat until day 45, then interest compounds. Not to scale.", body, css + RUN)

def button(name, text):
    w = round(BODY.width(text, 20) + 44)
    save(name, 46, text, f'<rect x="1" y="1" width="{w-2}" height="44" rx="17" fill="none" stroke="{EMBER}" stroke-width="2"/>' + BODY.draw(text, w/2, 30, 20, TEXT, "middle"), w=w)

if __name__ == "__main__":
    hero(); verifier(); toolbox(); milestones(); dishari(); postcare(); benchmark(); din45()
    button("btn-linkedin.svg", "LinkedIn"); button("btn-email.svg", "Email me"); button("btn-demo.svg", "Try PostCare live")
    for f in sorted(OUT.glob("*.svg")): print(f"{f.name:20} {f.stat().st_size/1024:.0f} KB")
