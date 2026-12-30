"""Builds every image of Montassar's profile page into ../assets/.

    python scripts/build.py         # draws signature, buttons, Smart Agri shot and the two project cards

Inputs kept next to this file:
  - fonts/Archivo.ttf, fonts/JetBrainsMono.ttf (SIL OFL, licences in the same folder)
  - inputs/verify_desktop_1200.png + inputs/verify_monitoring.png (real Smart Agri demo screens)
  - texts and palette below (sources: work/facts.md in the working folder)
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from svgkit import Font, text, svg, save, glyphs, width, fit, bounds, image, cut  # noqa: E402

ASSETS = HERE.parent / "assets"
PFE = HERE / "inputs"

# ------------------------------------------------------------------ palette

THEMES = {
    "dark": dict(ink="#EAF2FF", muted="#9DB2CC", primary="#5AB0FF", accent="#FBBF24", accentInk="#0B1526",
                 panel="#0D1C31", panelEdge="#27476E", card="#11233C", cardEdge="#2E517D", trace="#2F5F9C",
                 dot="#1E3A5C", grid="#1B2C44", pulse="#FFFFFF", shadow="#000000", shadowOp=".42",
                 screenEdge="#2E517D", sel="#2563EB", bezel="#0B1526", bezelEdge="#3B5F8C"),
    "light": dict(ink="#0B1526", muted="#4A607C", primary="#0B5FD7", accent="#D97706", accentInk="#FFFFFF",
                  panel="#E9F2FC", panelEdge="#BFD5EC", card="#FFFFFF", cardEdge="#C4D8EE", trace="#8FB5E0",
                  dot="#BBD3ED", grid="#D5E3F3", pulse="#FFFFFF", shadow="#0B1526", shadowOp=".15",
                  screenEdge="#BFD5EC", sel="#2563EB", bezel="#0B1526", bezelEdge="#0B5FD7"),
}


# ================================================================== 1. signature (final: circuit traces)

SIG_CSS = """
.tr{stroke-dasharray:1 1;stroke-dashoffset:0;animation:tr .9s cubic-bezier(.45,.05,.3,1) both}
@keyframes tr{from{stroke-dashoffset:1}}
.pd{animation:pd .42s cubic-bezier(.2,1.6,.4,1) both}
@keyframes pd{from{opacity:0;stroke-width:0}}
.pl{stroke-dasharray:.055 .945;stroke-dashoffset:1;opacity:0;animation:pl 3.6s linear infinite both}
@keyframes pl{0%{stroke-dashoffset:1;opacity:0}7%{opacity:.95}93%{opacity:.95}100%{stroke-dashoffset:0;opacity:0}}
"""
S_PATH = "M102 30L76 4H30L4 30V76L30 102H78L104 128V190L78 216H30L4 190"
SIG_LETTERS = [
    (150, ["M0 220L0 0L75 114L150 0L150 220"], [(0, 220), (150, 220)], [(75, 114)]),
    (116, ["M34 0H82L116 34V186L82 220H34L0 186V34Z"], [], []),
    (128, ["M0 220L0 0L128 220L128 0"], [(0, 220), (128, 0)], []),
    (124, ["M0 0H124", "M62 0V220"], [(0, 0), (124, 0), (62, 220)], [(62, 0)]),
    (136, ["M0 220L68 0L136 220", "M25 152H111"], [(0, 220), (136, 220)], [(68, 0)]),
    (108, [S_PATH], [(102, 30), (4, 190)], []),
    (108, [S_PATH], [(102, 30), (4, 190)], []),
    (136, ["M0 220L68 0L136 220", "M25 152H111"], [(0, 220), (136, 220)], [(68, 0)]),
    (124, ["M0 220L0 0L78 0L114 36V86L78 122L0 122", "M62 122L120 220"], [(0, 220), (120, 220)], [(78, 122)]),
]


def signature(t):
    W, H = 1520, 440
    cap, gap, n = 220, 36, len(SIG_LETTERS)
    total = sum(w for w, _, _, _ in SIG_LETTERS) + gap * (n - 1)
    x0, y0, sw = (W - total) / 2, 108, 26
    s = []
    dots = []
    for row, gy in enumerate(range(36, 420, 72)):
        for gx in range(38 + (row % 2) * 37, W, 74):
            dots.append(f'<circle cx="{gx}" cy="{gy}" r="2.2" fill="{t["grid"]}"/>')
    s.append("".join(dots))

    gx = x0
    letters, pads, vias, cuts = [], [], [], []
    for i, (w, paths, terms, vs) in enumerate(SIG_LETTERS):
        dl = 0.10 + i * 0.075
        letters.append(f'<g transform="translate({gx:.1f} {y0})">')
        for p in paths:
            letters.append(f'<path class="tr" style="animation-delay:{dl:.2f}s" pathLength="1" d="{p}" fill="none" stroke="{t["primary"]}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>')
            letters.append(f'<path class="pl" style="animation-delay:{dl + 1.25:.2f}s" pathLength="1" d="{p}" fill="none" stroke="{t["pulse"]}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>')
        letters.append("</g>")
        for tx, ty in terms:
            px, py = gx + tx, y0 + ty
            d = dl + 0.78 + (tx / max(w, 1)) * 0.12
            pads.append(f'<circle class="pd" style="animation-delay:{d:.2f}s" cx="{px:.1f}" cy="{py:.1f}" r="12" fill="none" stroke="{t["accent"]}" stroke-width="10"/>')
            cuts.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="7.2" fill="#000"/>')
        for vx, vy in vs:
            px, py = gx + vx, y0 + vy
            vias.append(f'<circle class="pd" style="animation-delay:{dl + 0.76:.2f}s" cx="{px:.1f}" cy="{py:.1f}" r="10.5" fill="none" stroke="{t["accent"]}" stroke-width="5"/>')
            cuts.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="5.6" fill="#000"/>')
        gx += w + gap

    s.append(cut("cuts", W, H, *cuts))
    s.append(f'<g mask="url(#cuts)">{"".join(letters)}</g>')
    s += vias + pads
    return W, H, "".join(s)


def build_signature():
    title = "Montassar, drawn as circuit board traces: pads at every terminal, vias at the junctions, and a signal pulse running through the letters"
    save(ASSETS, "signature", 1520, 440, lambda t: signature(t)[2], THEMES, title, SIG_CSS)


# ================================================================== 2. link buttons (36 px tall)

BTN_SPECS = [
    # file key, label, kind, icon
    ("btn-email", "Email me", "filled", "mail"),
    ("btn-servicehub", "ServiceHub", "outline", "pad"),
    ("btn-meteoscore", "MeteoScore", "outline", "pad"),
]


def button(label, kind, icon, t):
    H = 36
    f = Font("Archivo", wght=700)
    size = 15.5
    tw = width(f, label, size)
    x_icon, icon_w = 15, 16
    gap = 8
    tx = x_icon + icon_w + gap
    W = int(round(tx + tw + 18))
    cy = 18
    if kind == "filled":
        bg = t["accent"] if t["accent"] != "#D97706" else "#F59E0B"
        fg = t["accentInk"] if t["accent"] != "#D97706" else "#0B1526"
        body = [f'<rect x="0.75" y="0.75" width="{W - 1.5:.1f}" height="{H - 1.5:.1f}" rx="17.25" fill="{bg}"/>']
    else:
        fg = t["primary"]
        body = [f'<rect x="0.9" y="0.9" width="{W - 1.8:.1f}" height="{H - 1.8:.1f}" rx="17.1" fill="none" stroke="{fg}" stroke-width="1.8"/>']
    if icon == "mail":
        body.append(f'<rect x="{x_icon}" y="{cy - 6}" width="16" height="12" rx="2.6" fill="none" stroke="{fg}" stroke-width="1.9"/>')
        body.append(f'<path d="M{x_icon + 1.2} {cy - 4.6}L{x_icon + 8} {cy + 1.2}L{x_icon + 14.8} {cy - 4.6}" fill="none" stroke="{fg}" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/>')
    else:
        body.append(f'<circle cx="{x_icon + 8}" cy="{cy}" r="5.2" fill="none" stroke="{fg}" stroke-width="3.2"/>')
    body.append(text(f, label, size, tx, 23.6, fg))
    return W, H, "".join(body)


def build_buttons():
    for key, label, kind, icon in BTN_SPECS:
        W, H, dark = button(label, kind, icon, THEMES["dark"])
        _, _, light = button(label, kind, icon, THEMES["light"])
        for theme, body in (("dark", dark), ("light", light)):
            doc = svg(W, H, body, label, size=(W, H))
            (ASSETS / f"{key}-{theme}.svg").write_text(doc, "utf-8", newline="\n")
        print(f"{key}-dark.svg / -light.svg  {W}x{H}")


# ================================================================== 3. Smart Agri Greenhouse product shot

HERO_W, HERO_H = 1520, 780
DESK = dict(x=646, y=102, w=794, h=540, rot=-1.4, cx=1043, cy=372)
PHONE = dict(bx=463, by=385, bw=164, bh=339, x=470, y=392, w=150, h=325, rot=1.5, cx=545, cy=554.5)


def build_hero(desk_uri, phone_uri):
    W, H = HERO_W, HERO_H

    def draw(t):
        s = []
        # --- product world panel
        s.append(f'<rect x="520" y="50" width="950" height="676" rx="34" fill="{t["panel"]}" stroke="{t["panelEdge"]}" stroke-width="2"/>')
        # corner traces clipped to the panel
        s.append(f'<clipPath id="pnl"><rect x="521" y="51" width="948" height="674" rx="33"/></clipPath>')
        s.append('<g clip-path="url(#pnl)">')
        s.append(f'<path d="M566 40 V86 L590 110 H614" fill="none" stroke="{t["trace"]}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
        s.append(f'<circle cx="614" cy="110" r="9" fill="none" stroke="{t["accent"]}" stroke-width="4.5"/>')
        s.append(f'<path d="M672 702 H1338 L1362 678 H1430" fill="none" stroke="{t["trace"]}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
        s.append(f'<circle cx="1430" cy="678" r="9" fill="none" stroke="{t["accent"]}" stroke-width="4.5"/>')
        # small grid dots, left margin of the panel
        for gy in range(206, 350, 24):
            for gx in (556, 580):
                s.append(f'<circle cx="{gx}" cy="{gy}" r="2.4" fill="{t["dot"]}"/>')
        s.append("</g>")

        # --- desktop screenshot, tilted a little, with a soft shadow
        d = DESK
        s.append(f'<g transform="rotate({d["rot"]} {d["cx"]} {d["cy"]})">')
        s.append(f'<rect x="{d["x"] + 2}" y="{d["y"] + 14}" width="{d["w"]}" height="{d["h"]}" rx="20" fill="{t["shadow"]}" opacity="{t["shadowOp"]}"/>')
        s.append(f'<clipPath id="desk"><rect x="{d["x"]}" y="{d["y"]}" width="{d["w"]}" height="{d["h"]}" rx="16"/></clipPath>')
        s.append(f'<image href="{desk_uri}" x="{d["x"]}" y="{d["y"]}" width="{d["w"]}" height="{d["h"]}" preserveAspectRatio="none" clip-path="url(#desk)"/>')
        s.append(f'<rect x="{d["x"]}" y="{d["y"]}" width="{d["w"]}" height="{d["h"]}" rx="16" fill="none" stroke="{t["screenEdge"]}" stroke-width="2"/>')
        s.append("</g>")

        # --- phone in front of the panel's left edge (never over the desktop screen)
        p = PHONE
        s.append(f'<g transform="rotate({p["rot"]} {p["cx"]} {p["cy"]})">')
        s.append(f'<rect x="{p["bx"] + 4}" y="{p["by"] + 14}" width="{p["bw"]}" height="{p["bh"]}" rx="26" fill="{t["shadow"]}" opacity="{t["shadowOp"]}"/>')
        s.append(f'<rect x="{p["bx"]}" y="{p["by"]}" width="{p["bw"]}" height="{p["bh"]}" rx="24" fill="{t["bezel"]}" stroke="{t["bezelEdge"]}" stroke-width="1.6"/>')
        s.append(f'<clipPath id="phn"><rect x="{p["x"]}" y="{p["y"]}" width="{p["w"]}" height="{p["h"]}" rx="17"/></clipPath>')
        s.append(f'<image href="{phone_uri}" x="{p["x"]}" y="{p["y"]}" width="{p["w"]}" height="{p["h"]}" preserveAspectRatio="none" clip-path="url(#phn)"/>')
        s.append("</g>")

        # --- left column
        x0 = 64
        f_eye = Font("JetBrainsMono", wght=700)
        f_title = Font("Archivo", wght=900, wdth=88)
        f_prom = Font("Archivo", wght=600)
        f_mono = Font("JetBrainsMono", wght=500)
        f_mono_b = Font("JetBrainsMono", wght=700)
        f_lab = Font("Archivo", wght=500)

        # eyebrow
        s.append(f'<circle cx="72" cy="144" r="7" fill="none" stroke="{t["accent"]}" stroke-width="4"/>')
        s.append(text(f_eye, "PERSONAL PROJECT · AGRI-IOT PLATFORM", 14.2, 92, 148.6, t["primary"]))
        # title
        tsize = min(fit(f_title, "Greenhouse", 388), fit(f_title, "Smart Agri", 388), 66)
        b1 = 240
        b2 = b1 + tsize * 1.05
        s.append(text(f_title, "Smart Agri", tsize, x0, b1, t["ink"]))
        s.append(text(f_title, "Greenhouse", tsize, x0, b2, t["ink"]))
        # promise
        psize = 27
        p1 = b2 + 52
        p2 = p1 + 35
        s.append(text(f_prom, "Predictive control for", psize, x0, p1, t["muted"]))
        s.append(text(f_prom, "your greenhouse, live.", psize, x0, p2, t["muted"]))

        # readings card (sample values taken from the Cyber-Brain screen of the demo)
        cy0 = p2 + 28
        cw, ch = 384, 180
        s.append(f'<rect x="{x0}" y="{cy0}" width="{cw}" height="{ch}" rx="18" fill="{t["card"]}" stroke="{t["cardEdge"]}" stroke-width="1.5"/>')
        s.append(f'<circle cx="{x0 + 20}" cy="{cy0 + 27}" r="4.5" fill="{t["accent"]}"/>')
        s.append(text(f_eye, "SAMPLE READINGS · DEMO DATA", 12.6, x0 + 33, cy0 + 31.6, t["muted"]))
        s.append(f'<line x1="{x0 + 18}" y1="{cy0 + 45}" x2="{x0 + cw - 18}" y2="{cy0 + 45}" stroke="{t["cardEdge"]}" stroke-width="1"/>')
        cells = [("24.8", "°C", "Temperature"), ("62", "%", "Humidity"), ("6.1", "", "pH"), ("1.9", "mS/cm", "EC")]
        for i, (val, unit, lab) in enumerate(cells):
            cx = x0 + (20 if i % 2 == 0 else 200)
            vy = cy0 + (88 if i < 2 else 144)
            ly = vy + 21
            s.append(text(f_mono_b, val, 26, cx, vy, t["ink"]))
            if unit:
                s.append(text(f_mono, unit, 14.5, cx + width(f_mono_b, val, 26) + 5, vy, t["muted"]))
            s.append(text(f_lab, lab, 15.2, cx, ly, t["muted"]))

        # stack line under the card
        stack = "ESP32 · MQTT · Node.js · SQLite · React Native"
        st_size = min(14.0, 370 / width(f_mono, stack, 100) * 100)
        s.append(text(f_mono, stack, st_size, x0, cy0 + ch + 32, t["muted"]))
        return W, H, "".join(s)

    title = ("Smart Agri Greenhouse product shot: the live dashboard with its 3D greenhouse and the tagline "
             "“Le pilotage prédictif de votre serre, en direct.”, sample readings 24.8 °C, 62 %, pH 6.1 and "
             "EC 1.9 mS/cm, and the analytics screen on a phone")
    save(ASSETS, "smartagri", W, H, lambda t: draw(t)[2], THEMES, title)


# ================================================================== 4. two project cards (same size, text only)

CARD_W, CARD_H = 720, 420

CARDS = {
    "servicehub": dict(
        eyebrow="COURSE PROJECT",
        title="ServiceHub",
        line="Local-services marketplace: requests, quotes, reviews.",
        stack="Laravel · PHP · Pest",
        alt="ServiceHub, a course project: a local-services marketplace in Laravel with requests, competing quotes, messaging, reviews and admin moderation",
    ),
    "meteoscore": dict(
        eyebrow="COURSE PROJECT",
        title="MeteoScore",
        line="Scores 7 days of weather and air for running, hiking, picnics.",
        stack="Java · Android · Open-Meteo",
        alt="MeteoScore, a course project: an Android app scoring 7 days of weather and air quality for running, hiking and picnics",
    ),
}


def card(spec, t):
    W, H = CARD_W, CARD_H
    s = []
    s.append(f'<rect x="4" y="4" width="{W - 8}" height="{H - 8}" rx="28" fill="{t["panel"]}" stroke="{t["panelEdge"]}" stroke-width="2"/>')
    # decor clipped to the panel: dot grid + two traces with pads
    s.append(f'<clipPath id="crd"><rect x="5" y="5" width="{W - 10}" height="{H - 10}" rx="27"/></clipPath>')
    s.append('<g clip-path="url(#crd)">')
    for gy in range(124, 213, 24):
        for gx in range(556, 677, 24):
            s.append(f'<circle cx="{gx}" cy="{gy}" r="2.3" fill="{t["dot"]}"/>')
    s.append(f'<path d="M548 0 V40 L580 72 H640" fill="none" stroke="{t["trace"]}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    s.append(f'<circle cx="640" cy="72" r="9" fill="none" stroke="{t["accent"]}" stroke-width="4.5"/>')
    s.append(f'<path d="M724 290 H682 L654 318 V424" fill="none" stroke="{t["trace"]}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    s.append(f'<circle cx="682" cy="290" r="7.5" fill="none" stroke="{t["primary"]}" stroke-width="4"/>')
    s.append("</g>")

    f_eye = Font("JetBrainsMono", wght=700)
    f_title = Font("Archivo", wght=900, wdth=88)
    f_desc = Font("Archivo", wght=500)
    f_mono = Font("JetBrainsMono", wght=500)

    x0 = 48
    s.append(f'<circle cx="56" cy="88" r="7" fill="none" stroke="{t["accent"]}" stroke-width="4"/>')
    s.append(text(f_eye, spec["eyebrow"], 17, 74, 94.2, t["primary"]))
    tsize = min(fit(f_title, spec["title"], 600), 66)
    s.append(text(f_title, spec["title"], tsize, x0, 190, t["ink"]))
    budget = W - 2 * x0
    dsize = min(25.0, 25.0 * budget / width(f_desc, spec["line"], 25))
    s.append(text(f_desc, spec["line"], dsize, x0, 250, t["muted"]))
    s.append(f'<circle cx="56" cy="356" r="6" fill="none" stroke="{t["primary"]}" stroke-width="3.5"/>')
    s.append(text(f_mono, spec["stack"], 17, 74, 362.2, t["muted"]))
    return W, H, "".join(s)


def build_cards():
    for key, spec in CARDS.items():
        save(ASSETS, key, CARD_W, CARD_H, lambda t, sp=spec: card(sp, t)[2], THEMES, spec["alt"])


def main():
    ASSETS.mkdir(parents=True, exist_ok=True)
    build_signature()
    build_buttons()
    desk = image(PFE / "verify_desktop_1200.png", DESK["w"], DESK["h"], quality=82)
    phone = image(PFE / "verify_monitoring.png", PHONE["w"], PHONE["h"], quality=82)
    build_hero(desk, phone)
    build_cards()
    total = sum(p.stat().st_size for p in ASSETS.glob("*.svg")) // 1024
    print(f"assets total: {total} KB in {len(list(ASSETS.glob('*.svg')))} files")


if __name__ == "__main__":
    main()
