"""Generates the 3D burgundy SVG assets for Rahmah's GitHub profile README."""
import os, sys
from xml.sax.saxutils import escape as esc

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

FONT = "'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "'Cascadia Code', 'Fira Code', Consolas, 'Courier New', monospace"

# Burgundy palette
BG0, BG1, BG2 = "#12030a", "#24050f", "#3a0816"
BURG, BURG2, ROSE = "#800020", "#a4133c", "#c9184a"
PINK, BLUSH, CREAM = "#ffb3c1", "#e8a0b0", "#fbeff1"
GOLD, GOLD2 = "#e9c46a", "#f4dfa3"
DEEP = "#3d0914"


def save(name, body, w, h, extra_defs=""):
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="{FONT}">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{BG0}"/><stop offset="0.55" stop-color="{BG1}"/><stop offset="1" stop-color="{BG2}"/>
  </linearGradient>
  <linearGradient id="face" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#b5173f"/><stop offset="1" stop-color="#6e0f25"/>
  </linearGradient>
  <linearGradient id="panel" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#2c0712"/><stop offset="1" stop-color="#1a040b"/>
  </linearGradient>
  <linearGradient id="gold" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{GOLD}"/><stop offset="0.5" stop-color="{GOLD2}"/><stop offset="1" stop-color="{GOLD}"/>
  </linearGradient>
  <linearGradient id="titleFill" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#ffffff"/><stop offset="0.6" stop-color="{PINK}"/><stop offset="1" stop-color="{BLUSH}"/>
  </linearGradient>
  <linearGradient id="extrude" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{BURG2}"/><stop offset="1" stop-color="{DEEP}"/>
  </linearGradient>
  <linearGradient id="cubeTop" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#ff7a9a"/><stop offset="1" stop-color="{ROSE}"/>
  </linearGradient>
  <linearGradient id="cubeL" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{BURG2}"/><stop offset="1" stop-color="#5a0b1d"/>
  </linearGradient>
  <linearGradient id="cubeR" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#6a0f24"/><stop offset="1" stop-color="#2e0610"/>
  </linearGradient>
  <filter id="shadow" x="-20%" y="-20%" width="140%" height="160%">
    <feDropShadow dx="0" dy="10" stdDeviation="10" flood-color="#000" flood-opacity="0.55"/>
  </filter>
  <filter id="glow" x="-50%" y="-50%" width="200%" height="200%">
    <feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  {extra_defs}
</defs>
{body}
</svg>'''
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(svg)


def cube(cx, cy, s, label="", float_dy=0, dur=5, begin=0):
    """Isometric cube; (cx, cy) is the centre vertex where the three faces meet."""
    k = 0.866 * s
    top = f"{cx},{cy-s} {cx+k},{cy-s/2} {cx},{cy} {cx-k},{cy-s/2}"
    left = f"{cx-k},{cy-s/2} {cx},{cy} {cx},{cy+s} {cx-k},{cy+s/2}"
    right = f"{cx},{cy} {cx+k},{cy-s/2} {cx+k},{cy+s/2} {cx},{cy+s}"
    g = [f'<polygon points="{left}" fill="url(#cubeL)"/>',
         f'<polygon points="{right}" fill="url(#cubeR)"/>',
         f'<polygon points="{top}" fill="url(#cubeTop)"/>',
         f'<polyline points="{cx-k},{cy-s/2} {cx},{cy} {cx+k},{cy-s/2}" fill="none" stroke="{PINK}" stroke-opacity="0.55" stroke-width="1"/>',
         f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy+s}" stroke="{PINK}" stroke-opacity="0.25" stroke-width="1"/>']
    if label:
        fs = s * 0.48
        g.append(f'<text transform="matrix(0.866,-0.5,0.866,0.5,{cx},{cy-s/2})" text-anchor="middle" '
                 f'dominant-baseline="central" font-size="{fs:.1f}" font-weight="800" fill="{CREAM}">{esc(label)}</text>')
    inner = "\n".join(g)
    anim = ""
    if float_dy:
        anim = (f'<animateTransform attributeName="transform" type="translate" values="0 0;0 {-float_dy};0 0" '
                f'dur="{dur}s" begin="{begin}s" repeatCount="indefinite" calcMode="spline" '
                f'keySplines="0.45 0 0.55 1;0.45 0 0.55 1"/>')
    return f'<g filter="url(#shadow)">{inner}{anim}</g>'


def text3d(x, y, txt, size, depth=8, anchor="start", weight=800, spacing=0):
    layers = []
    for i in range(depth, 0, -1):
        op = 0.35 + 0.65 * (1 - i / depth)
        layers.append(f'<text x="{x+i*0.6:.1f}" y="{y+i:.1f}" font-size="{size}" font-weight="{weight}" '
                      f'letter-spacing="{spacing}" text-anchor="{anchor}" fill="{DEEP if i > depth/2 else BURG}" '
                      f'fill-opacity="{op:.2f}">{esc(txt)}</text>')
    layers.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" letter-spacing="{spacing}" '
                  f'text-anchor="{anchor}" fill="url(#titleFill)" stroke="#ffffff" stroke-opacity="0.15" '
                  f'stroke-width="0.8">{esc(txt)}</text>')
    return "\n".join(layers)


def keycap(x, y, label, h=44, depth=7, fs=16, mono=False):
    w = int(len(label) * fs * 0.56 + 36)
    return (f'<g><rect x="{x}" y="{y+depth}" width="{w}" height="{h}" rx="11" fill="#2a050f"/>'
            f'<rect x="{x}" y="{y+depth/2}" width="{w}" height="{h}" rx="11" fill="#4e0a1b"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="11" fill="url(#face)" stroke="{ROSE}" stroke-width="1"/>'
            f'<rect x="{x+5}" y="{y+3}" width="{w-10}" height="{h*0.38:.0f}" rx="8" fill="#ffffff" fill-opacity="0.10"/>'
            f'<text x="{x+w/2}" y="{y+h/2+1}" text-anchor="middle" dominant-baseline="central" font-size="{fs}" '
            f'font-weight="650" fill="{CREAM}"{" font-family=" + chr(34) + MONO + chr(34) if mono else ""}>{esc(label)}</text></g>'), w


def slab(x, y, w, h, depth=10, rx=18, stroke=BURG):
    """A 3D panel: an extruded edge to the bottom-right plus the face."""
    return (f'<rect x="{x+depth}" y="{y+depth}" width="{w}" height="{h}" rx="{rx}" fill="#0c0206"/>'
            f'<rect x="{x+depth/2}" y="{y+depth/2}" width="{w}" height="{h}" rx="{rx}" fill="#3a0714"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="url(#panel)" stroke="{stroke}" stroke-width="1.5"/>'
            f'<rect x="{x+1.5}" y="{y+1.5}" width="{w-3}" height="{min(56, h/3):.0f}" rx="{rx-2}" fill="#ffffff" fill-opacity="0.035"/>')


def fade_in(delay, dur=0.8):
    return (f'<animate attributeName="opacity" from="0" to="1" dur="{dur}s" begin="{delay}s" fill="freeze"/>'
            f'<animateTransform attributeName="transform" type="translate" from="0 14" to="0 0" dur="{dur}s" '
            f'begin="{delay}s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="0.2 0.8 0.2 1"/>')


# ---------------------------------------------------------------- banner
def banner():
    W, H = 1200, 440
    b = [f'<rect width="{W}" height="{H}" rx="24" fill="url(#bg)"/>',
         f'<rect width="{W}" height="{H}" rx="24" fill="url(#glowR)"/>',
         f'<rect width="{W}" height="{H}" rx="24" fill="url(#glowL)"/>']
    # perspective grid floor
    grid = []
    vx, hy = 900, 250
    for i in range(-14, 26):
        x2 = vx + i * 95
        grid.append(f'<line x1="{vx}" y1="{hy}" x2="{x2}" y2="{H}"/>')
    yy, step = hy + 8, 6
    while yy < H:
        grid.append(f'<line x1="0" y1="{yy:.1f}" x2="{W}" y2="{yy:.1f}"/>')
        step *= 1.35
        yy += step
    b.append(f'<g clip-path="url(#floor)" stroke="{ROSE}" stroke-width="1" opacity="0.22">{"".join(grid)}</g>')
    # stars
    import random
    random.seed(7)
    for _ in range(46):
        x, y = random.randint(20, W - 20), random.randint(18, 230)
        r = random.choice([0.8, 1, 1.2, 1.6])
        d = random.uniform(2, 5)
        b.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{PINK}"><animate attributeName="opacity" '
                 f'values="0.15;0.9;0.15" dur="{d:.1f}s" begin="{random.uniform(0,3):.1f}s" repeatCount="indefinite"/></circle>')

    # database stack (3D cylinders)
    cx, rx, ry = 905, 105, 34
    db = []
    disks = [(282, 46), (222, 46), (162, 46)]
    for idx, (cy, h) in enumerate(disks):
        db.append(f'<path d="M{cx-rx},{cy} L{cx-rx},{cy+h} A{rx},{ry} 0 0 0 {cx+rx},{cy+h} L{cx+rx},{cy} Z" fill="url(#cyl)"/>')
        db.append(f'<ellipse cx="{cx}" cy="{cy+h}" rx="{rx}" ry="{ry}" fill="none" stroke="{GOLD}" stroke-opacity="0.35"/>')
        db.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="url(#cylTop)" stroke="{GOLD}" stroke-width="1.6"/>')
        for j in range(3):
            lx = cx - 60 + j * 18
            db.append(f'<circle cx="{lx}" cy="{cy+h/2+14}" r="3.5" fill="{GOLD if j==0 else PINK}">'
                      f'<animate attributeName="opacity" values="1;0.25;1" dur="{1.2+j*0.5+idx*0.3:.1f}s" repeatCount="indefinite"/></circle>')
        db.append(f'<rect x="{cx+18}" y="{cy+h/2+10}" width="62" height="7" rx="3.5" fill="#000" fill-opacity="0.35"/>')
    b.append(f'<ellipse cx="{cx}" cy="350" rx="150" ry="34" fill="#000" fill-opacity="0.45" filter="url(#glow)"/>')
    b.append('<g filter="url(#shadow)">' + "".join(db) +
             '<animateTransform attributeName="transform" type="translate" values="0 0;0 -10;0 0" dur="6s" '
             'repeatCount="indefinite" calcMode="spline" keySplines="0.45 0 0.55 1;0.45 0 0.55 1"/></g>')
    # orbit ring
    orbit = f"M{cx-185},215 A185,58 0 1,0 {cx+185},215 A185,58 0 1,0 {cx-185},215"
    b.append(f'<path d="{orbit}" fill="none" stroke="{GOLD}" stroke-opacity="0.35" stroke-dasharray="4 7"/>')
    b.append(f'<circle r="6" fill="{GOLD}" filter="url(#glow)"><animateMotion dur="9s" repeatCount="indefinite" path="{orbit}"/></circle>')
    b.append(f'<circle r="4" fill="{PINK}" filter="url(#glow)"><animateMotion dur="9s" begin="-4.5s" repeatCount="indefinite" path="{orbit}"/></circle>')
    # floating cubes
    b.append(cube(735, 118, 34, "C#", 9, 5.2, 0))
    b.append(cube(1095, 104, 30, "SQL", 8, 4.6, 0.8))
    b.append(cube(1118, 318, 36, "{ }", 10, 5.8, 0.4))
    b.append(cube(722, 328, 26, "API", 7, 4.2, 1.2))
    b.append(cube(1040, 400 - 10, 16, "", 5, 3.8, 0.3))
    b.append(cube(800, 40 + 20, 14, "", 5, 4.4, 0.6))

    # left: identity
    b.append(f'<text x="72" y="92" font-size="17" font-weight="700" letter-spacing="5" fill="{GOLD}">HELLO, I\'M</text>')
    b.append(f'<rect x="72" y="102" width="54" height="3" rx="1.5" fill="url(#gold)"/>')
    b.append(text3d(68, 182, "Rahmah Rababah", 74, depth=9, spacing=-1))
    b.append(f'<text x="72" y="232" font-size="27" font-weight="650" fill="{PINK}">Full-Stack Developer '
             f'<tspan fill="{GOLD}">·</tspan> Database Administrator</text>')
    b.append(f'<text x="72" y="268" font-size="17.5" fill="{BLUSH}" fill-opacity="0.9">Backend-focused  •  ASP.NET Core  •  '
             f'SQL Server  •  Oracle DBA  •  AI Agents</text>')
    # chips
    chips = [("Amman, Jordan", "pin"), ("B.Sc. CS · Yarmouk University", "cap"), ("Open to opportunities", "dot")]
    x = 72
    for label, icon in chips:
        w = int(len(label) * 8.3 + 50)
        y = 300
        b.append(f'<rect x="{x}" y="{y+5}" width="{w}" height="38" rx="19" fill="#0c0206"/>')
        b.append(f'<rect x="{x}" y="{y}" width="{w}" height="38" rx="19" fill="#2b0611" stroke="{BURG2}"/>')
        ix, iy = x + 20, y + 19
        if icon == "pin":
            b.append(f'<path d="M{ix},{iy+8} C{ix-7},{iy} {ix-7},{iy-3} {ix-7},{iy-4} A7,7 0 1,1 {ix+7},{iy-4} '
                     f'C{ix+7},{iy-3} {ix+7},{iy} {ix},{iy+8} Z" fill="{ROSE}"/><circle cx="{ix}" cy="{iy-4}" r="2.6" fill="{CREAM}"/>')
        elif icon == "cap":
            b.append(f'<polygon points="{ix-9},{iy-2} {ix},{iy-7} {ix+9},{iy-2} {ix},{iy+3}" fill="{GOLD}"/>'
                     f'<path d="M{ix-5},{iy} L{ix-5},{iy+5} Q{ix},{iy+8} {ix+5},{iy+5} L{ix+5},{iy}" fill="{GOLD}" fill-opacity="0.75"/>')
        else:
            b.append(f'<circle cx="{ix}" cy="{iy}" r="5" fill="#4ade80"><animate attributeName="r" values="4;6;4" dur="1.8s" repeatCount="indefinite"/></circle>'
                     f'<circle cx="{ix}" cy="{iy}" r="9" fill="none" stroke="#4ade80" stroke-opacity="0.4"/>')
        b.append(f'<text x="{ix+16}" y="{iy+5.5}" font-size="15" font-weight="600" fill="{CREAM}">{esc(label)}</text>')
        x += w + 14
    b.append(f'<rect x="1.5" y="1.5" width="{W-3}" height="{H-3}" rx="23" fill="none" stroke="{BURG2}" stroke-opacity="0.7" stroke-width="2"/>')

    defs = f'''<radialGradient id="glowR" cx="0.76" cy="0.45" r="0.45"><stop offset="0" stop-color="{ROSE}" stop-opacity="0.38"/><stop offset="1" stop-color="{ROSE}" stop-opacity="0"/></radialGradient>
  <radialGradient id="glowL" cx="0.12" cy="0.1" r="0.5"><stop offset="0" stop-color="{BURG}" stop-opacity="0.45"/><stop offset="1" stop-color="{BURG}" stop-opacity="0"/></radialGradient>
  <linearGradient id="cyl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3d0914"/><stop offset="0.35" stop-color="{BURG2}"/><stop offset="0.55" stop-color="#d1335c"/><stop offset="1" stop-color="#4a0b18"/></linearGradient>
  <radialGradient id="cylTop" cx="0.45" cy="0.4" r="0.7"><stop offset="0" stop-color="#ff8fa8"/><stop offset="0.6" stop-color="{ROSE}"/><stop offset="1" stop-color="{BURG}"/></radialGradient>
  <clipPath id="floor"><rect x="0" y="250" width="{W}" height="{H-250}" rx="24"/></clipPath>'''
    save("banner.svg", "\n".join(b), W, H, defs)


# ---------------------------------------------------------------- section headers
def header(name, title, sub):
    W, H = 1200, 110
    b = [cube(52, 58, 26, "", 5, 4.5),
         text3d(100, 66, title, 40, depth=6),
         f'<text x="102" y="94" font-size="15" fill="{BLUSH}" letter-spacing="1">{esc(sub)}</text>']
    tw = len(title) * 40 * 0.58 + 130
    b.append(f'<line x1="{tw:.0f}" y1="52" x2="{W-20}" y2="52" stroke="url(#fadeLine)" stroke-width="2"/>')
    b.append(f'<rect x="{W-34}" y="45" width="14" height="14" transform="rotate(45 {W-27} 52)" fill="{GOLD}"/>')
    defs = (f'<linearGradient id="fadeLine" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{ROSE}"/>'
            f'<stop offset="1" stop-color="{BURG}" stop-opacity="0.2"/></linearGradient>')
    save(f"h-{name}.svg", "\n".join(b), W, H, defs)


# ---------------------------------------------------------------- about (code window)
def about():
    W, H = 1200, 430
    b = [slab(20, 14, W - 60, H - 52, depth=12, rx=20)]
    b.append(f'<rect x="20" y="14" width="{W-60}" height="46" rx="20" fill="#3a0816"/>'
             f'<rect x="20" y="40" width="{W-60}" height="20" fill="#3a0816"/>')
    for i, c in enumerate(["#ff5f57", "#febc2e", "#28c840"]):
        b.append(f'<circle cx="{52+i*24}" cy="37" r="7" fill="{c}"/>')
    b.append(f'<text x="{W/2-10}" y="43" text-anchor="middle" font-size="15" fill="{BLUSH}" font-family="{MONO}">RahmahRababah.cs</text>')
    K, T, S, P, C, G = "#ff7aa2", "#f4dfa3", "#ffc2cf", "#fbeff1", "#a8707d", GOLD
    lines = [
        [(K, "public class "), (T, "RahmahRababah"), (P, " : "), (T, "Developer")],
        [(P, "{")],
        [(K, "    public string "), (P, "Role      "), (K, "=> "), (S, '"Full-Stack Developer | Database Administrator"'), (P, ";")],
        [(K, "    public string "), (P, "Location  "), (K, "=> "), (S, '"Amman, Jordan"'), (P, ";")],
        [(K, "    public string "), (P, "Education "), (K, "=> "), (S, '"B.Sc. Computer Science, Yarmouk University"'), (P, ";")],
        [(K, "    public string[] "), (P, "Backend  "), (K, "= "), (P, "{ "), (S, '"C#"'), (P, ", "), (S, '"ASP.NET Core"'), (P, ", "), (S, '"EF Core"'), (P, ", "), (S, '"REST"'), (P, ", "), (S, '"JWT"'), (P, " };")],
        [(K, "    public string[] "), (P, "Databases"), (K, "= "), (P, "{ "), (S, '"SQL Server"'), (P, ", "), (S, '"Oracle"'), (P, ", "), (S, '"MySQL"'), (P, ", "), (S, '"PL/SQL"'), (P, ", "), (S, '"RMAN"'), (P, " };")],
        [(K, "    public string "), (P, "Learning  "), (K, "=> "), (S, '"AI Agents · RAG · LLMs · Vector DBs"'), (P, ";")],
        [(C, "    // I build secure, scalable backends and keep databases fast & recoverable.")],
        [(P, "}")],
    ]
    y0, lh = 96, 30
    for i, segs in enumerate(lines):
        y = y0 + i * lh
        b.append(f'<text x="50" y="{y}" font-size="14" fill="{C}" font-family="{MONO}" text-anchor="end">{i+1}</text>'.replace('x="50"', 'x="62"'))
        spans = "".join(f'<tspan fill="{c}">{esc(t)}</tspan>' for c, t in segs)
        b.append(f'<g opacity="0"><text x="84" y="{y}" font-size="17" font-family="{MONO}" xml:space="preserve">{spans}</text>'
                 f'<animate attributeName="opacity" from="0" to="1" dur="0.35s" begin="{0.3+i*0.28:.2f}s" fill="freeze"/></g>')
    last = y0 + (len(lines) - 1) * lh
    b.append(f'<rect x="100" y="{last-15}" width="10" height="20" fill="{ROSE}"><animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect>')
    b.append(cube(1085, 330, 30, "C#", 7, 5))
    save("about.svg", "\n".join(b), W, H)


# ---------------------------------------------------------------- tech stack
def stack():
    rows = [
        ("LANGUAGES", ["C#", "Python", "C++", "JavaScript", "HTML5", "CSS3"]),
        ("BACKEND", ["ASP.NET Core", "Entity Framework Core", "RESTful APIs", "JWT", "LINQ", "Bootstrap"]),
        ("DATABASES", ["SQL Server", "Oracle Database", "MySQL", "PL/SQL"]),
        ("DBA", ["RMAN", "Backup & Recovery", "Performance Tuning", "Security & Roles"]),
        ("AI & DATA", ["AI Agents", "RAG", "LLMs", "Prompt Engineering", "Vector DBs"]),
        ("TOOLS", ["Git", "GitHub", "VS Code", "Visual Studio", "Playwright"]),
    ]
    W = 1200
    rh = 68
    H = 50 + len(rows) * rh + 40
    b = [slab(20, 14, W - 60, H - 52, depth=12)]
    for r, (label, items) in enumerate(rows):
        y = 52 + r * rh
        g = [f'<rect x="54" y="{y+6}" width="6" height="32" rx="3" fill="url(#gold)"/>',
             f'<text x="74" y="{y+28}" font-size="15" font-weight="800" letter-spacing="2.5" fill="{GOLD}">{esc(label)}</text>']
        x = 250
        for it in items:
            svg, w = keycap(x, y, it)
            g.append(svg)
            x += w + 14
        b.append(f'<g opacity="0">{"".join(g)}{fade_in(0.2 + r*0.18)}</g>')
    save("tech-stack.svg", "\n".join(b), W, H)


# ---------------------------------------------------------------- experience timeline
def experience():
    items = [
        ("AUG – NOV 2026", "Applied AI Solutions Development", "Cyborg Academy · Ministry of Youth (Techno Youth) · Certified, 120 hours",
         ["AI agents, prompt engineering, Retrieval-Augmented Generation & LLMs",
          "Machine learning, deep learning, vector databases & embeddings"]),
        ("JUL – NOV 2025", "Database Administrator Intern (DBA)", "Luminus College · Oracle Database Administration Diploma · 300 hours",
         ["Administered Oracle Database & SQL Server environments in hands-on labs",
          "RMAN backup, recovery & disaster recovery · PL/SQL · roles & migrations"]),
        ("JUN – SEP 2024", "Full-Stack Developer (Backend-Focused)", "Tahaluf Al Emarat · Technical Internship",
         ["Built a hotel booking platform backend with ASP.NET Core & EF Core, with RBAC",
          "Optimized SQL Server, LINQ & EF Core queries · admin dashboard · email alerts"]),
        ("2021 – 2025", "B.Sc. in Computer Science", "Yarmouk University · GPA 78.6% (Very Good)",
         ["Database Systems, Software Engineering, Data Structures & Algorithms",
          "Object-Oriented Programming and Web Development"]),
    ]
    W, ch, gap = 1200, 138, 26
    H = 30 + len(items) * (ch + gap) + 20
    b = [f'<line x1="92" y1="40" x2="92" y2="{H-40}" stroke="url(#rail)" stroke-width="4" stroke-linecap="round"/>',
         f'<circle r="5" fill="{GOLD}" filter="url(#glow)"><animateMotion dur="5s" repeatCount="indefinite" path="M92,40 L92,{H-40}"/></circle>']
    for i, (date, title, org, bullets) in enumerate(items):
        y = 26 + i * (ch + gap)
        g = [cube(92, y + ch / 2 - 6, 22, "", 0)]
        x0, w = 150, W - 200
        g.append(slab(x0, y, w, ch, depth=9, rx=16))
        g.append(f'<text x="{x0+30}" y="{y+42}" font-size="23" font-weight="750" fill="{CREAM}">{esc(title)}</text>')
        dw = len(date) * 9 + 30
        g.append(f'<rect x="{x0+w-dw-24}" y="{y+20}" width="{dw}" height="32" rx="16" fill="{BURG}" stroke="{ROSE}"/>'
                 f'<text x="{x0+w-24-dw/2}" y="{y+41}" text-anchor="middle" font-size="13.5" font-weight="750" letter-spacing="1.2" fill="{GOLD2}">{date}</text>')
        g.append(f'<text x="{x0+30}" y="{y+70}" font-size="16" font-weight="600" fill="{GOLD}">{esc(org)}</text>')
        for j, bl in enumerate(bullets):
            by = y + 98 + j * 25
            g.append(f'<rect x="{x0+32}" y="{by-9}" width="8" height="8" transform="rotate(45 {x0+36} {by-5})" fill="{ROSE}"/>'
                     f'<text x="{x0+52}" y="{by}" font-size="16" fill="{BLUSH}">{esc(bl)}</text>')
        b.append(f'<g opacity="0">{"".join(g)}{fade_in(0.2 + i*0.25)}</g>')
    defs = (f'<linearGradient id="rail" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{GOLD}"/>'
            f'<stop offset="0.5" stop-color="{ROSE}"/><stop offset="1" stop-color="{BURG}" stop-opacity="0.3"/></linearGradient>')
    save("experience.svg", "\n".join(b), W, H, defs)


# ---------------------------------------------------------------- project cards
def project(name, title, sub, tags, bullets, cta, badge=None, metrics=None, icon="DB"):
    W, H = 590, 360
    b = [slab(14, 10, W - 44, H - 40, depth=12, rx=20)]
    b.append(cube(70, 74, 30, icon, 5, 4.8))
    b.append(f'<text x="122" y="62" font-size="24" font-weight="800" fill="{CREAM}">{esc(title)}</text>')
    b.append(f'<text x="122" y="88" font-size="15" font-weight="600" fill="{GOLD}">{esc(sub)}</text>')
    if badge:
        b.append(f'<rect x="{W-112}" y="30" width="70" height="26" rx="13" fill="#14532d" stroke="#4ade80"/>'
                 f'<circle cx="{W-96}" cy="43" r="4" fill="#4ade80"><animate attributeName="opacity" values="1;0.3;1" dur="1.4s" repeatCount="indefinite"/></circle>'
                 f'<text x="{W-86}" y="48" font-size="12.5" font-weight="800" letter-spacing="1" fill="#bbf7d0">{badge}</text>')
    y = 132
    if metrics:
        mx = 40
        for num, lab in metrics:
            b.append(f'<text x="{mx}" y="{y+4}" font-size="28" font-weight="850" fill="url(#gold)">{num}</text>'
                     f'<text x="{mx}" y="{y+24}" font-size="12" font-weight="700" letter-spacing="1.5" fill="{BLUSH}">{lab}</text>')
            mx += 172
        y += 52
    else:
        y += 4
    for bl in bullets:
        b.append(f'<rect x="42" y="{y-9}" width="8" height="8" transform="rotate(45 46 {y-5})" fill="{ROSE}"/>'
                 f'<text x="62" y="{y}" font-size="15.5" fill="{BLUSH}">{esc(bl)}</text>')
        y += 27
    x = 40
    ty = H - 86
    for t in tags:
        w = int(len(t) * 7.4 + 24)
        b.append(f'<rect x="{x}" y="{ty+4}" width="{w}" height="28" rx="14" fill="#0c0206"/>'
                 f'<rect x="{x}" y="{ty}" width="{w}" height="28" rx="14" fill="{BURG}" stroke="{ROSE}"/>'
                 f'<text x="{x+w/2}" y="{ty+19}" text-anchor="middle" font-size="13" font-weight="650" fill="{CREAM}">{esc(t)}</text>')
        x += w + 9
    b.append(f'<text x="{W-48}" y="{H-42}" text-anchor="end" font-size="14" font-weight="700" fill="{GOLD}">{esc(cta)} →</text>')
    save(f"project-{name}.svg", "\n".join(b), W, H)


# ---------------------------------------------------------------- certifications
def certs():
    items = [("300", "HOURS", "Oracle Database", "Administration Diploma", "Luminus College · MoDEE"),
             ("120", "HOURS", "Applied AI Solutions", "Development", "Cyborg Academy · Certified"),
             ("130", "HOURS", "Full Stack Web", "Development", "Digital Opportunity Trust"),
             ("36", "HOURS", "Digital Empowerment", "Microsoft Office", "Social Development Dir.")]
    W, H = 1200, 300
    b = []
    cw, gap = 262, 24
    for i, (num, unit, t1, t2, org) in enumerate(items):
        x = 30 + i * (cw + gap)
        y = 18
        g = [slab(x, y, cw, 250, depth=10, rx=18)]
        cx = x + cw / 2
        # medal: hexagon prism
        r = 46
        import math
        pts = lambda rr, oy: " ".join(f"{cx+rr*math.cos(math.radians(a)):.1f},{y+78+oy+rr*math.sin(math.radians(a)):.1f}" for a in range(30, 390, 60))
        g.append(f'<polygon points="{pts(r, 8)}" fill="#3a0714"/>')
        g.append(f'<polygon points="{pts(r, 0)}" fill="url(#face)" stroke="{GOLD}" stroke-width="2"/>')
        g.append(f'<polygon points="{pts(r-9, 0)}" fill="none" stroke="{GOLD}" stroke-opacity="0.45"/>')
        g.append(f'<text x="{cx}" y="{y+84}" text-anchor="middle" font-size="27" font-weight="850" fill="{CREAM}">{num}</text>')
        g.append(f'<text x="{cx}" y="{y+101}" text-anchor="middle" font-size="10" font-weight="800" letter-spacing="2" fill="{GOLD2}">{unit}</text>')
        g.append(f'<text x="{cx}" y="{y+160}" text-anchor="middle" font-size="17" font-weight="750" fill="{CREAM}">{esc(t1)}</text>')
        g.append(f'<text x="{cx}" y="{y+182}" text-anchor="middle" font-size="17" font-weight="750" fill="{CREAM}">{esc(t2)}</text>')
        g.append(f'<line x1="{cx-40}" y1="{y+200}" x2="{cx+40}" y2="{y+200}" stroke="{ROSE}" stroke-opacity="0.6"/>')
        g.append(f'<text x="{cx}" y="{y+224}" text-anchor="middle" font-size="13" font-weight="600" fill="{GOLD}">{esc(org)}</text>')
        b.append(f'<g opacity="0">{"".join(g)}{fade_in(0.2 + i*0.2)}</g>')
    save("certifications.svg", "\n".join(b), W, H)


# ---------------------------------------------------------------- footer
def footer():
    W, H = 1200, 170
    b = [f'<path d="M0,70 C200,20 400,120 600,70 C800,20 1000,120 1200,70 L1200,170 L0,170 Z" fill="{BURG}" fill-opacity="0.35">'
         f'<animate attributeName="d" dur="8s" repeatCount="indefinite" values="M0,70 C200,20 400,120 600,70 C800,20 1000,120 1200,70 L1200,170 L0,170 Z;'
         f'M0,70 C200,120 400,20 600,70 C800,120 1000,20 1200,70 L1200,170 L0,170 Z;M0,70 C200,20 400,120 600,70 C800,20 1000,120 1200,70 L1200,170 L0,170 Z"/></path>',
         f'<path d="M0,95 C250,55 450,135 700,95 C900,60 1050,125 1200,95 L1200,170 L0,170 Z" fill="url(#bg)"/>',
         f'<text x="600" y="140" text-anchor="middle" font-size="20" font-weight="700" fill="{PINK}" letter-spacing="2">'
         f'THANKS FOR VISITING  <tspan fill="{GOLD}">◆</tspan>  LET\'S BUILD SOMETHING GREAT</text>']
    save("footer.svg", "\n".join(b), W, H)


banner()
for n, t, s in [("about", "About Me", "who I am & what I do"),
                ("stack", "Tech Stack", "tools I use to build secure, scalable systems"),
                ("experience", "Experience & Education", "where I have learned and worked"),
                ("projects", "Featured Projects", "things I have built"),
                ("certs", "Certifications", "580+ hours of certified, hands-on training"),
                ("stats", "GitHub Stats", "activity & languages"),
                ("contact", "Let's Connect", "open to backend, full-stack & DBA roles")]:
    header(n, t, s)
about()
stack()
experience()
certs()
footer()
project("moallem", "Al-Moallem Driving Center", "Arabic RTL driving-theory learning platform",
        ["HTML", "CSS", "JavaScript", "Python", "Playwright"],
        ["Timed exam room: 60 Qs / 60 min, auto-submit, flag-for-review",
         "Arabic search, filters, instant feedback, cross-tab sync",
         "PyMuPDF pipeline to extract questions & images from books"],
        "al-moallem.pages.dev", badge="LIVE", metrics=[("458", "QUESTIONS"), ("12", "EXAM MODELS"), ("11", "SCREEN SIZES")], icon="AR")
project("hotel", "Hotel Booking Platform", "Backend · Tahaluf Al Emarat internship",
        ["ASP.NET Core", "EF Core", "SQL Server", "Bootstrap"],
        ["Secure authentication with role-based access control (RBAC)",
         "Admin dashboard for hotels, images, reviews & messages",
         "Optimized EF Core & LINQ queries, plus email notifications",
         "Team workflow on GitHub with a responsive Bootstrap UI"],
        "Backend case study", icon="C#")
project("farm", "Farm Booking System", "Full-stack reservation web app",
        ["ASP.NET Core", "C#", "SQL Server"],
        ["Browse, book and manage farm reservations end-to-end",
         "Backend services for booking logic, auth & validation",
         "Relational database design with availability tracking"],
        "View on GitHub", icon="DB")
project("finance", "Personal Finance Tracker", "RESTful API secured with JWT",
        ["REST API", "JWT", "C#", "SQL"],
        ["Track personal income & expenses in one place",
         "RESTful APIs secured with JWT authentication",
         "Scalable backend & database for fast transactions"],
        "View on GitHub", icon="$")
print("ok", sorted(os.listdir(OUT)))
