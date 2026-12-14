#!/usr/bin/env python3
"""Generates the animated SVG art in assets/. Edit the data and run: python3 scripts/build_assets.py"""
import random
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
SANS = "'Segoe UI','SF Pro Display',-apple-system,'Helvetica Neue',Arial,sans-serif"
MONO = "'JetBrains Mono','Fira Code','SF Mono',Menlo,Consolas,monospace"
BG1, BG2, BG3 = "#0a0e27", "#1c1048", "#2a0f4a"
PINK, LILAC, CYAN, MINT, YELLOW, PEACH = "#ff7ac6", "#b794ff", "#6ee7ff", "#7cf5c4", "#ffd36e", "#ffb38a"
TEXT, MUTED, INK = "#eef1ff", "#9aa3c7", "#2a2342"
CATS = [("#ffc27a", "#e08a3c"), ("#f4f0ff", "#c9bfe6"), ("#a7a9c9", "#6f7196")]  # orange, white, grey


def mix(c, o, t):
    a = [int(c[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(o[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(a, b))


def light(c, t=.35): return mix(c, "#ffffff", t)
def dark(c, t=.45): return mix(c, "#000000", t)


STYLE = """<style>
.blink{animation:blink 5s infinite;transform-box:fill-box;transform-origin:center}
@keyframes blink{0%,93%,100%{transform:scaleY(1)}96%{transform:scaleY(.1)}}
.tail{animation:tail 2.6s ease-in-out infinite;transform-box:fill-box;transform-origin:0% 100%}
@keyframes tail{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(12deg)}}
.float{animation:float 5s ease-in-out infinite}
@keyframes float{0%,100%{transform:translateY(0)}50%{transform:translateY(-12px)}}
.tw{animation:tw 3s ease-in-out infinite}
@keyframes tw{0%,100%{opacity:.15}50%{opacity:1}}
.caret{animation:caret 1s steps(1) infinite}
@keyframes caret{50%{opacity:0}}
.zz{animation:zz 3.6s ease-in infinite;opacity:0}
@keyframes zz{0%{opacity:0;transform:translate(0,0)}30%{opacity:1}100%{opacity:0;transform:translate(26px,-60px)}}
.paw{animation:paw 6s infinite;opacity:0}
@keyframes paw{0%{opacity:0}8%,60%{opacity:.9}75%,100%{opacity:0}}
.pulse{animation:pulse 2s ease-out infinite;transform-box:fill-box;transform-origin:center}
@keyframes pulse{0%{transform:scale(.6);opacity:.9}100%{transform:scale(2.2);opacity:0}}
.steam{animation:steam 3s ease-in-out infinite;opacity:0}
@keyframes steam{0%{opacity:0;transform:translateY(6px)}40%{opacity:.7}100%{opacity:0;transform:translateY(-18px)}}
.roll{animation:roll 4s ease-in-out infinite;transform-box:fill-box;transform-origin:center}
@keyframes roll{0%,100%{transform:translateX(0) rotate(0)}50%{transform:translateX(-30px) rotate(-200deg)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}.paw,.zz,.steam{opacity:.8}}
</style>"""

COMMON_DEFS = f"""
<linearGradient id="gtext" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{PINK}"/><stop offset=".5" stop-color="{LILAC}"/><stop offset="1" stop-color="{CYAN}"/></linearGradient>
<linearGradient id="win" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b1542"/><stop offset="1" stop-color="#0f0b27"/></linearGradient>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{BG1}"/><stop offset=".6" stop-color="{BG2}"/><stop offset="1" stop-color="{BG3}"/></linearGradient>
<radialGradient id="glowP"><stop offset="0" stop-color="{PINK}" stop-opacity=".35"/><stop offset="1" stop-color="{PINK}" stop-opacity="0"/></radialGradient>
<radialGradient id="glowL"><stop offset="0" stop-color="{LILAC}" stop-opacity=".3"/><stop offset="1" stop-color="{LILAC}" stop-opacity="0"/></radialGradient>
<radialGradient id="glowC"><stop offset="0" stop-color="{CYAN}" stop-opacity=".25"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></radialGradient>
<filter id="shadow" x="-20%" y="-20%" width="140%" height="170%"><feDropShadow dx="0" dy="16" stdDeviation="16" flood-color="#000" flood-opacity=".5"/></filter>
"""


def svg(w, h, body, title, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{escape(title)}"><title>{escape(title)}</title>'
            f'<defs>{COMMON_DEFS}{defs}</defs>{STYLE}{body}</svg>')


def grad(gid, c, kind="radial"):
    if kind == "radial":
        return (f'<radialGradient id="{gid}" cx="35%" cy="30%" r="80%"><stop offset="0" stop-color="{light(c, .5)}"/>'
                f'<stop offset=".55" stop-color="{c}"/><stop offset="1" stop-color="{dark(c, .3)}"/></radialGradient>')
    return (f'<linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{light(c, .35)}"/>'
            f'<stop offset="1" stop-color="{c}"/></linearGradient>')


# ---------- cute building blocks ----------

def cat_head(gid, stripe, sleep):
    eyes = (f'<path d="M31 43q7 6 14 0M55 43q7 6 14 0" stroke="{INK}" stroke-width="3.2" fill="none" stroke-linecap="round"/>'
            if sleep else
            f'<g class="blink"><ellipse cx="38" cy="42" rx="5.5" ry="7" fill="{INK}"/><ellipse cx="62" cy="42" rx="5.5" ry="7" fill="{INK}"/>'
            f'<circle cx="40.2" cy="39" r="2.3" fill="#fff"/><circle cx="64.2" cy="39" r="2.3" fill="#fff"/></g>')
    return (f'<path d="M20 38L25 4L48 22Z" fill="url(#{gid})"/><path d="M80 38L75 4L52 22Z" fill="url(#{gid})"/>'
            f'<path d="M26 31L28.5 13L41 23Z" fill="#ff9ec7"/><path d="M74 31L71.5 13L59 23Z" fill="#ff9ec7"/>'
            f'<ellipse cx="50" cy="44" rx="33" ry="27" fill="url(#{gid})"/>'
            f'<path d="M44 20q3 5 0 9M50 18v10M56 20q-3 5 0 9" stroke="{stripe}" stroke-width="3" fill="none" stroke-linecap="round" opacity=".85"/>'
            f'<ellipse cx="38" cy="29" rx="13" ry="6" fill="#fff" opacity=".25"/>{eyes}'
            f'<ellipse cx="27" cy="53" rx="6.5" ry="4" fill="#ff8fb8" opacity=".65"/><ellipse cx="73" cy="53" rx="6.5" ry="4" fill="#ff8fb8" opacity=".65"/>'
            f'<path d="M47 51h6l-3 3.5z" fill="#ff6fa3"/>'
            f'<path d="M50 54.5q-2.5 4.5-6.5 2M50 54.5q2.5 4.5 6.5 2" stroke="{INK}" stroke-width="1.8" fill="none" stroke-linecap="round"/>'
            f'<path d="M22 49l-14-3M22 54l-14 1M78 49l14-3M78 54l14 1" stroke="#fff" stroke-width="1.4" opacity=".75" stroke-linecap="round"/>')


def cat(x, y, s=1.0, n=0, sleep=False):
    """Sitting cat in a 100x106 box; paws rest on local y=100."""
    c, stripe = CATS[n % len(CATS)]
    gid = f"fur{n % len(CATS)}"
    return (f'<g transform="translate({x} {y}) scale({s})"><defs>{grad(gid, c)}</defs>'
            f'<ellipse cx="50" cy="104" rx="34" ry="6" fill="#000" opacity=".3"/>'
            f'<path class="tail" d="M70 90C98 90 106 62 90 48" fill="none" stroke="{c}" stroke-width="10" stroke-linecap="round"/>'
            f'<ellipse cx="50" cy="80" rx="28" ry="22" fill="url(#{gid})"/>'
            f'<ellipse cx="50" cy="86" rx="14" ry="12" fill="#fff6ea" opacity=".9"/>'
            f'<ellipse cx="37" cy="100" rx="9" ry="5.5" fill="#fff6ea"/><ellipse cx="63" cy="100" rx="9" ry="5.5" fill="#fff6ea"/>'
            f'{cat_head(gid, stripe, sleep)}</g>')


def peek(x, y, s=1.0, n=0):
    """Cat head peeking over an edge at y + 66*s. Returns (head, paws): draw head before the edge, paws after."""
    c, stripe = CATS[n % len(CATS)]
    gid = f"fur{n % len(CATS)}"
    head = f'<g transform="translate({x} {y}) scale({s})"><defs>{grad(gid, c)}</defs>{cat_head(gid, stripe, False)}</g>'
    paws = (f'<g transform="translate({x} {y}) scale({s})">'
            f'<ellipse cx="32" cy="70" rx="11" ry="7.5" fill="{light(c, .55)}"/><ellipse cx="68" cy="70" rx="11" ry="7.5" fill="{light(c, .55)}"/>'
            f'<path d="M28 66v6M32 65v7M36 66v6M64 66v6M68 65v7M72 66v6" stroke="{stripe}" stroke-width="1.4" stroke-linecap="round" opacity=".6"/></g>')
    return head, paws


def cube(x, y, s, c, delay=0):
    t, d = s * .58, s * 1.1
    return (f'<g transform="translate({x} {y})"><g class="float" style="animation-delay:{delay}s">'
            f'<path d="M0 0L{s} {t}L{s} {t + d}L0 {d}Z" fill="{c}"/>'
            f'<path d="M{2 * s} 0L{s} {t}L{s} {t + d}L{2 * s} {d}Z" fill="{dark(c, .3)}"/>'
            f'<path d="M0 0L{s} {-t}L{2 * s} 0L{s} {t}Z" fill="{light(c, .4)}"/>'
            f'<path d="M0 0L{s} {t}L{2 * s} 0M{s} {t}V{t + d}" stroke="#fff" stroke-opacity=".35" fill="none"/></g></g>')


def text3d(x, y, txt, size, font=SANS, depth=6, anchor="start", weight=900, side="#3b1d6e"):
    common = f'font-family="{font}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}"'
    layers = "".join(f'<text x="{x + i}" y="{y + i}" {common} fill="{mix(side, "#000000", i / (depth * 2))}">{escape(txt)}</text>'
                     for i in range(depth, 0, -1))
    return layers + f'<text x="{x}" y="{y}" {common} fill="url(#gtext)">{escape(txt)}</text>'


def pill(x, y, txt, c, size=15, h=34, font=MONO):
    w = len(txt) * size * .62 + 30
    gid = f"pl{c[1:]}"
    return (f'<defs>{grad(gid, c, "linear")}</defs><rect x="{x}" y="{y + 5}" width="{w:.0f}" height="{h}" rx="{h / 2}" fill="{dark(c, .45)}"/>'
            f'<rect x="{x}" y="{y}" width="{w:.0f}" height="{h}" rx="{h / 2}" fill="url(#{gid})"/>'
            f'<rect x="{x + 8}" y="{y + 4}" width="{w - 16:.0f}" height="{h * .3:.0f}" rx="{h * .15}" fill="#fff" opacity=".25"/>'
            f'<text x="{x + w / 2:.0f}" y="{y + h / 2 + size * .36:.1f}" font-family="{font}" font-size="{size}" font-weight="800" '
            f'text-anchor="middle" fill="#1a1033">{escape(txt)}</text>'), w


def window(x, y, w, h, title, accent=LILAC):
    return (f'<rect x="{x + 16}" y="{y + 16}" width="{w}" height="{h}" rx="20" fill="#05030f" opacity=".9"/>'
            f'<rect x="{x + 8}" y="{y + 8}" width="{w}" height="{h}" rx="20" fill="{dark(accent, .6)}"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="20" fill="url(#win)" stroke="{accent}" stroke-opacity=".55" stroke-width="2" filter="url(#shadow)"/>'
            f'<path d="M{x + 20} {y + 1}H{x + w - 20}a19 19 0 0 1 19 19V{y + 40}H{x + 1}V{y + 20}a19 19 0 0 1 19-19Z" fill="#241b52"/>'
            + "".join(f'<circle cx="{x + 26 + i * 22}" cy="{y + 20}" r="7" fill="{col}"/>' for i, col in enumerate(("#ff6b8b", YELLOW, MINT)))
            + f'<text x="{x + w / 2}" y="{y + 25}" font-family="{MONO}" font-size="14" fill="{MUTED}" text-anchor="middle">{escape(title)}</text>')


def stars(n, w, h, seed=7):
    r = random.Random(seed)
    return "".join(f'<circle class="tw" style="animation-delay:{r.uniform(-3, 0):.2f}s" cx="{r.uniform(0, w):.0f}" '
                   f'cy="{r.uniform(0, h):.0f}" r="{r.choice((1, 1.3, 1.8, 2.4))}" fill="{r.choice((TEXT, PINK, CYAN, YELLOW))}"/>'
                   for _ in range(n))


def code_line(x, y, parts, size=14.5):
    spans = "".join(f'<tspan fill="{c}">{escape(t)}</tspan>' for t, c in parts)
    return f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="{size}" xml:space="preserve">{spans}</text>'


# ---------- assets ----------

def hero():
    W, H, hz = 1280, 560, 455
    vx = W / 2
    grid = "".join(f"M{vx + i * 9:.0f} {hz}L{vx + i * 120:.0f} {H}" for i in range(-14, 15))
    grid += "".join(f"M0 {hz + (H - hz) * (k / 8) ** 1.8:.1f}H{W}" for k in range(1, 9))
    defs = (f'<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff"/></linearGradient>'
            f'<mask id="floorfade"><rect y="{hz}" width="{W}" height="{H - hz}" fill="url(#fade)"/></mask>'
            f'<linearGradient id="floorfill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a0f4a"/><stop offset="1" stop-color="#3b0f4f"/></linearGradient>')
    b = [f'<rect width="{W}" height="{H}" fill="url(#sky)"/>',
         f'<circle cx="1010" cy="220" r="340" fill="url(#glowP)"/><circle cx="220" cy="120" r="300" fill="url(#glowL)"/>',
         stars(60, W, hz - 20),
         f'<rect y="{hz}" width="{W}" height="{H - hz}" fill="url(#floorfill)"/>',
         f'<path d="{grid}" stroke="{PINK}" stroke-width="1.4" fill="none" mask="url(#floorfade)"/>',
         f'<path d="M0 {hz}H{W}" stroke="{PINK}" stroke-width="2" opacity=".7"/>']

    # left: name + tagline
    b.append(f'<text x="70" y="150" font-family="{MONO}" font-size="22" fill="{CYAN}">// hello world, I\'m Muhammad</text>')
    b.append(text3d(70, 245, "Bilal Ashiq", 88, depth=7))
    b.append(f'<text x="72" y="298" font-family="{SANS}" font-size="28" font-weight="600" fill="{TEXT}">AI · ML · Software Engineer</text>')
    px = 72
    for t, c in (("AI/ML", PINK), ("DATA ENG", CYAN), ("FULL-STACK", MINT)):
        p, w = pill(px, 326, t, c)
        b.append(p)
        px += w + 14
    prompt = [("bilal@elevex", PINK), (":", TEXT), ("~", CYAN), ("$ ", TEXT), ("make coffee && make magic", TEXT)]
    b.append(code_line(72, 412, prompt, 19))
    b.append(f'<rect class="caret" x="{72 + 42 * 19 * .6:.0f}" y="396" width="11" height="21" fill="{PINK}"/>')

    # right: 3D editor with typing code and a cat on top
    ex, ey, ew, eh = 730, 140, 490, 290
    b.append(window(ex, ey, ew, eh, "bilal.py"))
    S, K, F, N, C, Y = TEXT, PINK, CYAN, MINT, MUTED, YELLOW
    code = [
        [("class", K), (" Bilal", Y), ("(Engineer):", S)],
        [("    stack = [", S), ('"PyTorch"', N), (", ", S), ('"Next.js"', N), (", ", S), ('"Airflow"', N), ("]", S)],
        [("    focus = ", S), ('"AI · RAG · Vision"', N)],
        [],
        [("    def", K), (" build", F), ("(self, idea):", S)],
        [("        model = ", S), ("train", F), ("(idea, data=", S), ('"real"', N), (")", S)],
        [("        return", K), (" ship", F), ("(model)  ", S), ("# with love", C)],
        [("Bilal().", S), ("build", F), ("(", S), ('"cool stuff"', N), (")", S)],
    ]
    for i, parts in enumerate(code):
        y = ey + 70 + i * 27
        b.append(f'<text x="{ex + 24}" y="{y}" font-family="{MONO}" font-size="13" fill="#5b5f8c">{i + 1}</text>')
        t0, t1 = .04 + i * .075, .1 + i * .075
        b.append(f'<clipPath id="ln{i}"><rect x="{ex + 52}" y="{y - 18}" height="26" width="0">'
                 f'<animate attributeName="width" values="0;0;420;420" keyTimes="0;{t0:.3f};{t1:.3f};1" dur="11s" repeatCount="indefinite"/></rect></clipPath>')
        b.append(f'<g clip-path="url(#ln{i})">{code_line(ex + 56, y, parts)}</g>')
    b.append(f'<rect class="caret" x="{ex + 56 + 27 * 8.7:.0f}" y="{ey + 70 + 7 * 27 - 15}" width="9" height="19" fill="{CYAN}"/>')
    b.append(cat(1092, ey - 104 * 1.05 + 4, 1.05, 0))

    # coffee mug with steam
    b.append(f'<ellipse cx="700" cy="436" rx="26" ry="5" fill="#000" opacity=".35"/>'
             f'<defs>{grad("mug", PINK, "linear")}</defs><path d="M716 404a12 12 0 0 1 0 22" stroke="{dark(PINK, .2)}" stroke-width="6" fill="none"/>'
             f'<rect x="680" y="396" width="38" height="40" rx="8" fill="url(#mug)"/><rect x="685" y="400" width="6" height="28" rx="3" fill="#fff" opacity=".35"/>'
             f'<path d="M688 412q4 4 0 8M698 412q4 4 0 8" stroke="#1a1033" stroke-width="2" fill="none" opacity=".4"/>'
             + "".join(f'<path class="steam" style="animation-delay:{d}s" d="M{x} 388q-6-8 0-16t0-16" stroke="#fff" stroke-width="3" fill="none" stroke-linecap="round"/>'
                       for x, d in ((690, 0), (700, 1), (710, 2))))

    # floating cubes + a little cat with a yarn ball
    b += [cube(640, 105, 22, LILAC, 0), cube(1228, 330, 17, CYAN, -1.5), cube(590, 480, 20, PINK, -2.5), cube(1150, 478, 24, MINT, -3.5)]
    b.append(cat(410, 468, .62, 1))
    b.append(f'<g class="roll"><circle cx="520" cy="515" r="17" fill="{PEACH}"/>'
             f'<path d="M505 508q15 10 30 0M506 520q14-8 28 3M512 501q8 14 0 28" stroke="{dark(PEACH, .25)}" stroke-width="2" fill="none"/></g>'
             f'<path d="M503 522q-30 10-60 8" stroke="{PEACH}" stroke-width="2" fill="none"/>')
    return svg(W, H, "".join(b), "Muhammad Bilal Ashiq: AI, ML and Software Engineer", defs)


def whoami():
    W, H = 1280, 500
    b = [window(40, 24, 1200, 440, "bilal@lahore: ~ — zsh"),
         code_line(72, 100, [("bilal@lahore", PINK), (" ~ $ ", CYAN), ("neofetch", TEXT)], 19),
         f'<circle cx="225" cy="270" r="170" fill="url(#glowL)"/>',
         cat(110, 135, 2.3, 0)]
    x = 470
    b.append(f'<text x="{x}" y="112" font-family="{MONO}" font-size="22" font-weight="800" fill="{PINK}">bilal<tspan fill="{TEXT}">@</tspan>ELEVEX</text>')
    b.append(f'<text x="{x}" y="138" font-family="{MONO}" font-size="19" fill="{MUTED}">{"-" * 19}</text>')
    rows = [("OS", "Lahore, Pakistan"),
            ("Host", "Associate Software Engineer @ ELEVEX"),
            ("Kernel", "BS Computer Science · FAST NUCES '26"),
            ("Shell", "AI · ML · RAG · Computer Vision · LLMs"),
            ("Packages", "Python · PyTorch · Next.js · Airflow · Docker"),
            ("Awards", "1st Idea Comp · 3rd GDG Hackathon · ICPC R2"),
            ("Honors", "Dean's List · ex-TA · ex-Research Assistant"),
            ("Status", "open to work & cool collabs")]
    for i, (k, v) in enumerate(rows):
        y = 174 + i * 31
        b.append(f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="19" font-weight="800" fill="{CYAN}">{k}<tspan fill="{TEXT}">:</tspan></text>')
        vx = x + 130
        if k == "Status":
            b.append(f'<circle class="tw" cx="{vx + 7}" cy="{y - 6}" r="7" fill="{MINT}"/>')
            vx += 24
        b.append(f'<text x="{vx}" y="{y}" font-family="{MONO}" font-size="19" fill="{TEXT}">{escape(v)}</text>')
    for i, c in enumerate((PINK, PEACH, YELLOW, MINT, CYAN, LILAC, "#ff6b8b", TEXT)):
        b.append(f'<rect x="{x + i * 40}" y="{416}" width="32" height="10" rx="3" fill="{dark(c, .45)}"/>'
                 f'<rect x="{x + i * 40}" y="{404}" width="32" height="18" rx="5" fill="{c}"/>')
    b.append(code_line(72, 440, [("bilal@lahore", PINK), (" ~ $ ", CYAN)], 19))
    b.append(f'<rect class="caret" x="{72 + 17 * 19 * .6:.0f}" y="424" width="11" height="21" fill="{PINK}"/>')
    return svg(W, H, "".join(b), "whoami: neofetch-style summary of Bilal Ashiq")


def header(title, comment, n):
    W, H = 1280, 125
    tw = len(title) * 46 * .6
    head, _ = peek(640 - tw / 2 - 110, 18, .8, n)
    paws = "".join(f'<g transform="translate({640 + tw / 2 + 40 + i * 30} {58 + (i % 2) * 16}) rotate(90)">'
                   f'<g class="paw" style="animation-delay:{i * .4}s" fill="{(PINK, LILAC, CYAN)[i]}">'
                   f'<ellipse cx="0" cy="4" rx="7" ry="6"/><circle cx="-7" cy="-5" r="3"/><circle cx="-2.5" cy="-9.5" r="3"/>'
                   f'<circle cx="2.5" cy="-9.5" r="3"/><circle cx="7" cy="-5" r="3"/></g></g>' for i in range(3))
    b = [f'<g class="float">{head}</g>', paws, text3d(640, 72, title, 46, MONO, 5, "middle", 800),
         f'<text x="640" y="110" font-family="{MONO}" font-size="18" fill="{MUTED}" text-anchor="middle">{escape(comment)}</text>']
    return svg(W, H, "".join(b), title)


def divider():
    W, H = 1280, 60
    cols = (PINK, LILAC, CYAN, MINT, YELLOW, PEACH)
    b = "".join(f'<g transform="translate({60 + i * 89} {22 + (i % 2) * 16}) rotate(90)">'
                f'<g class="paw" style="animation-delay:{i * .3:.1f}s" fill="{cols[i % 6]}">'
                f'<ellipse cx="0" cy="4" rx="7" ry="6"/><circle cx="-7" cy="-5" r="3"/><circle cx="-2.5" cy="-9.5" r="3"/>'
                f'<circle cx="2.5" cy="-9.5" r="3"/><circle cx="7" cy="-5" r="3"/></g></g>' for i in range(14))
    return svg(W, H, b, "paw print divider")


PROJECTS = [
    dict(id="neurohire", title="NeuroHire", sub="AI hiring + webcam proctoring", emoji="🧠", accent="#c084fc",
         tags=["Next.js", "MERN", "PyTorch", "OpenCV"], badge="★ FEATURED", foot="live · source",
         url="https://neurohireofficial.vercel.app"),
    dict(id="neurosecure", title="NeuroSecure", sub="Stops shoulder-surfers in real time", emoji="🛡️", accent="#22d3ee",
         tags=["Python", "YOLO", "MediaPipe", "OpenCV"], badge="🏆 1ST PLACE", foot="live · source",
         url="https://github.com/thecallmeBilalAshiq/NeuroSecure"),
    dict(id="rag-diagnostic", title="RAG Diagnostics", sub="Clinical reasoning on MIMIC-IV notes", emoji="🩺", accent="#2dd4bf",
         tags=["RAG", "FAISS", "Flan-T5", "Gradio"], badge="HEALTH AI", foot="source · article",
         url="https://github.com/thecallmeBilalAshiq/RAG-for-Diagnostic-Reasoning-on-Clinical-Notes-DiReCT-"),
    dict(id="urdu-chatbot", title="Urdu Chatbot", sub="Transformer for low-resource Urdu", emoji="💬", accent="#34d399",
         tags=["PyTorch", "Transformer", "Gradio"], badge="NLP", foot="source · article",
         url="https://github.com/thecallmeBilalAshiq/Urdu_Conversational_Chatbot-Transformer_with_Multi_Head_Attention"),
    dict(id="viewtoverse", title="ViewToVerse", sub="Image captioning · BLEU-4 0.64", emoji="📸", accent="#fb7185",
         tags=["ResNet50", "LSTM", "PyTorch"], badge="🤗 HF SPACE", foot="live demo",
         url="https://huggingface.co/spaces/methebilalashiq/storyteller_image_caption_generator"),
    dict(id="phishing-hunter", title="Phishing Hunter", sub="GPT-2 URL threat classifier", emoji="🎣", accent="#38bdf8",
         tags=["GPT-2", "NLP", "Security"], badge="INFOSEC", foot="source · kaggle",
         url="https://github.com/thecallmeBilalAshiq/Phishing-Hunter"),
    dict(id="comfort-studio", title="Comfort Studio UK", sub="Luxury furniture e-commerce", emoji="🛋️", accent="#f59e0b",
         tags=["Next.js", "Supabase", "TypeScript"], badge="💼 CLIENT", foot="live · source",
         url="https://comfortstudio.co.uk"),
    dict(id="career-proserve", title="Career ProServe", sub="Recruitment & B2B platform", emoji="💼", accent="#8b5cf6",
         tags=["Next.js", "Supabase", "Cloudinary"], badge="💼 CLIENT", foot="live · source",
         url="https://sapphireproserve.vercel.app"),
]


def card(p, n):
    W, H = 620, 330
    x, y, w, h = 10, 60, 590, 250
    a = p["accent"]
    defs = (f'<linearGradient id="cb" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{LILAC}" stop-opacity=".4"/></linearGradient>'
            f'<radialGradient id="cg"><stop offset="0" stop-color="{a}" stop-opacity=".45"/><stop offset="1" stop-color="{a}" stop-opacity="0"/></radialGradient>'
            f'<clipPath id="cc"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="24"/></clipPath>{grad("tile", a, "linear")}')
    head, paws = peek(470, y - 66 * .8, .8, n)
    b = [f'<rect x="{x + 10}" y="{y + 10}" width="{w}" height="{h}" rx="24" fill="{dark(a, .6)}"/>', head,
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="24" fill="url(#win)" filter="url(#shadow)"/>',
         f'<g clip-path="url(#cc)"><circle cx="{x + 60}" cy="{y + 40}" r="220" fill="url(#cg)"/>'
         f'<text x="{x + w - 20}" y="{y + h - 20}" font-family="{MONO}" font-size="150" font-weight="900" fill="{a}" opacity=".07" text-anchor="end">&lt;/&gt;</text>'
         f'<path d="M{x} {y + 24}a24 24 0 0 1 24-24H{x + w - 24}a24 24 0 0 1 24 24v30H{x}Z" fill="#fff" opacity=".04"/></g>',
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="24" fill="none" stroke="url(#cb)" stroke-width="2.5"/>',
         f'<rect x="40" y="{y + 46}" width="74" height="74" rx="20" fill="{dark(a, .4)}"/>'
         f'<rect x="40" y="{y + 38}" width="74" height="74" rx="20" fill="url(#tile)"/>'
         f'<ellipse cx="66" cy="{y + 52}" rx="20" ry="8" fill="#fff" opacity=".3"/>'
         f'<text x="77" y="{y + 89}" font-size="38" text-anchor="middle">{p["emoji"]}</text>',
         f'<text x="136" y="{y + 76}" font-family="{SANS}" font-size="31" font-weight="800" fill="{TEXT}">{escape(p["title"])}</text>',
         f'<text x="137" y="{y + 105}" font-family="{SANS}" font-size="18" fill="{MUTED}">{escape(p["sub"])}</text>']
    tx = 40
    for t in p["tags"]:
        pl, tw = pill(tx, y + 142, t, light(a, .15), 13, 28)
        b.append(pl)
        tx += tw + 10
    b.append(f'<text x="42" y="{y + 222}" font-family="{MONO}" font-size="15" fill="{MUTED}"><tspan fill="{a}">→</tspan> {escape(p["foot"])}</text>')
    bw = len(p["badge"]) * 13 * .62 + 30
    bp, _ = pill(x + w - bw - 26, y + 200, p["badge"], YELLOW if "🏆" in p["badge"] or "★" in p["badge"] else LILAC, 13, 28)
    b += [bp, paws]
    return svg(W, H, "".join(b), f'{p["title"]}: {p["sub"]}', defs)


JOURNEY = [("2023", "Teaching Assistant", "FAST NUCES"),
           ("2024", "Tech Lead", "entracloud"),
           ("2025", "AI (Python) Intern", "NICF"),
           ("2025", "President", "Amnesty Int'l FAST"),
           ("2025", "Research Assistant", "FAST NUCES"),
           ("2026", "Automation Intern", "COLABS"),
           ("NOW", "Associate SWE", "ELEVEX")]


def timeline():
    W, H, ry = 1280, 420, 225
    cols = (PINK, PEACH, YELLOW, MINT, CYAN, LILAC, PINK)
    defs = (f'<linearGradient id="road" gradientUnits="userSpaceOnUse" x1="40" y1="0" x2="1250" y2="0"><stop offset="0" stop-color="{PINK}"/>'
            f'<stop offset=".5" stop-color="{LILAC}"/><stop offset="1" stop-color="{CYAN}"/></linearGradient>'
            + "".join(grad(f"ball{i}", c) for i, c in enumerate(cols)))
    b = [f'<rect x="10" y="10" width="{W - 20}" height="{H - 20}" rx="30" fill="url(#sky)" stroke="{LILAC}" stroke-opacity=".35" stroke-width="2"/>',
         stars(30, W, H - 30, 3),
         f'<path d="M40 {ry + 7}H1250" stroke="#140c33" stroke-width="26" stroke-linecap="round"/>',
         f'<path d="M40 {ry}H1250" stroke="url(#road)" stroke-width="18" stroke-linecap="round"/>',
         f'<path d="M40 {ry}H1250" stroke="#fff" stroke-opacity=".6" stroke-width="2" stroke-dasharray="14 12">'
         f'<animate attributeName="stroke-dashoffset" from="0" to="-52" dur="1.5s" repeatCount="indefinite"/></path>']
    for i, (yr, role, org) in enumerate(JOURNEY):
        x = 100 + i * 168
        up = i % 2 == 1
        c = cols[i]
        ly = 72 if up else 270
        b.append(f'<path d="M{x} {ry + (-18 if up else 18)}V{ly + (94 if up else 0)}" stroke="{c}" stroke-width="2" stroke-dasharray="3 5" opacity=".7"/>')
        p, pw = pill(x - (len(yr) * 14 * .62 + 30) / 2, ly, yr, c, 14, 30)
        b.append(p)
        b.append(f'<text x="{x}" y="{ly + 62}" font-family="{SANS}" font-size="18" font-weight="800" fill="{TEXT}" text-anchor="middle">{escape(role)}</text>'
                 f'<text x="{x}" y="{ly + 86}" font-family="{MONO}" font-size="14" fill="{MUTED}" text-anchor="middle">{escape(org)}</text>')
        if yr == "NOW":
            b.append(f'<circle class="pulse" cx="{x}" cy="{ry}" r="16" fill="none" stroke="{YELLOW}" stroke-width="3"/>')
        b.append(f'<ellipse cx="{x}" cy="{ry + 20}" rx="14" ry="4" fill="#000" opacity=".4"/>'
                 f'<circle cx="{x}" cy="{ry}" r="16" fill="url(#ball{i})" stroke="#fff" stroke-opacity=".5" stroke-width="2"/>')
    b.append(cat(1150, ry - 100 * .9, .9, 2))
    return svg(W, H, "".join(b), "Career journey timeline", defs)


def footer():
    W, H = 1280, 330
    b = [f'<rect x="20" y="10" width="1240" height="300" rx="30" fill="url(#sky)" stroke="{LILAC}" stroke-opacity=".35" stroke-width="2"/>',
         f'<g clip-path="url(#fc)">{stars(40, W, H, 11)}<circle cx="980" cy="200" r="260" fill="url(#glowC)"/></g>',
         text3d(80, 120, "thanks for visiting!", 46, depth=6),
         code_line(82, 175, [("while", PINK), (" (alive) {", TEXT)], 19),
         code_line(82, 205, [("    eat", CYAN), ("(); ", TEXT), ("sleep", CYAN), ("(); ", TEXT), ("code", CYAN), ("(); ", TEXT), ("pet_cat", CYAN), ("();", TEXT)], 19),
         code_line(82, 235, [("}", TEXT), ("  // see you in the next commit", MUTED)], 19),
         f'<rect class="caret" x="{82 + 34 * 19 * .6:.0f}" y="220" width="11" height="21" fill="{PINK}"/>']
    # 3D keyboard with a sleeping cat
    kx, ky = 760, 206
    b.append(f'<rect x="{kx}" y="{ky + 14}" width="420" height="80" rx="16" fill="#120a2e"/>'
             f'<rect x="{kx}" y="{ky}" width="420" height="80" rx="16" fill="#2b2360" stroke="{LILAC}" stroke-opacity=".4"/>')
    keycols = (PINK, CYAN, MINT, YELLOW)
    for r in range(3):
        for k in range(12):
            c = keycols[(r * 12 + k) % 4] if (r * 7 + k) % 9 == 0 else "#4a3f8f"
            x0, y0 = kx + 14 + k * 33, ky + 12 + r * 22
            b.append(f'<rect x="{x0}" y="{y0 + 3}" width="27" height="16" rx="4" fill="{dark(c, .4)}"/>'
                     f'<rect x="{x0}" y="{y0}" width="27" height="15" rx="4" fill="{c}"/>')
    b.append(cat(905, ky - 104 * 1.15 + 34, 1.15, 0, sleep=True))
    b += [f'<text class="zz" style="animation-delay:{d}s" x="{1040 + i * 8}" y="{ky - 70}" font-family="{MONO}" font-size="{22 + i * 6}" '
          f'font-weight="900" fill="{LILAC}">z</text>' for i, d in enumerate((0, 1.2, 2.4))]
    defs = '<clipPath id="fc"><rect x="20" y="10" width="1240" height="300" rx="30"/></clipPath>'
    return svg(W, H, "".join(b), "Thanks for visiting", defs)


HEADERS = [("whoami", "~/whoami", "// a little about me"),
           ("stack", "~/tech-stack", "// tools I code with"),
           ("projects", "~/projects", "// things I've built & shipped"),
           ("journey", "~/journey", "// where I've been"),
           ("stats", "~/github-stats", "// commits, streaks & stuff"),
           ("connect", "~/connect", "// say hi, I don't bite (the cat might)")]


def main():
    (OUT / "projects").mkdir(parents=True, exist_ok=True)
    files = {"hero.svg": hero(), "whoami.svg": whoami(), "divider.svg": divider(),
             "timeline.svg": timeline(), "footer.svg": footer()}
    for i, (key, title, comment) in enumerate(HEADERS):
        files[f"h-{key}.svg"] = header(title, comment, i)
    for i, p in enumerate(PROJECTS):
        files[f"projects/{p['id']}.svg"] = card(p, i)
    for name, content in files.items():
        (OUT / name).write_text(content, encoding="utf-8")
    print(f"wrote {len(files)} files to {OUT}")


if __name__ == "__main__":
    main()
