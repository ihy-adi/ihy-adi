"""Builds card.svg from portrait.txt and the card below.
Edit CARD, then run: python3 generate.py"""
from html import escape

W = 62  # card width in characters
CARD = [
    ("title", "aditya@negi"),
    ("OS", "macOS"),
    ("Host", "NIT Delhi, B.Tech CS '26"),
    ("Kernel", "Backend & AI Engineer"),
    ("Previously", "SDE, Autodesk"),
    ("IDE", "Claude Code, Cursor"),
    None,
    ("Languages.Programming", "Java, Python, TypeScript, JS, C++"),
    ("Languages.Backend", "Spring Boot, Node.js, REST, MySQL"),
    ("Languages.Cloud", "AWS, Docker, Jenkins, Dynatrace"),
    ("Languages.Real", "English, Hindi, Bahasa Indonesia"),
    None,
    ("Research", "First author, IEEE ECTI-CON 2026"),
    ("Projects", "TalentLens, ADGNet, Locomo"),
    ("Problem.Solving", "500+ LeetCode problems"),
    None,
    ("head", "Contact"),
    ("Email", "negiaditya2004@gmail.com"),
    ("LinkedIn", "adityanegia2"),
    ("GitHub", "ihy-adi"),
    None,
    ("head", "GitHub Stats"),
    ("Repos", "16"),
    ("Stars", "2"),
]
THEMES = {
    "card.svg": dict(bg="#161b22", fg="#c9d1d9", key="#ffa657", val="#a5d6ff", dim="#616e7f", art="art"),
}

def span(text, color):
    return f'<tspan fill="{color}">{escape(text)}</tspan>'

def row(item, t):
    if item is None:
        return span(". ", t["dim"]), 2
    k, v = item
    if k in ("title", "head"):
        label = v if k == "title" else "- " + v
        return span(label, t["fg"]) + " " + span("-" + "\u2014" * (W - len(label) - 3) + "-", t["dim"]), W
    dots = W - len(k) - len(v) - 5
    assert dots > 0, f"line too long: {k}"
    return span(". ", t["dim"]) + span(k, t["key"]) + ":" + span(" " + "." * dots + " ", t["dim"]) + span(v, t["val"]), W

for name, t in THEMES.items():
    art = open(t["art"] + ".txt").read().rstrip("\n").split("\n")
    cols = max(map(len, art))
    aw, ah = 4.2, 7.4          # art cell size
    cw, lh = 8.4, 20           # card cell size
    art_w, art_h = cols * aw, len(art) * ah
    height = int(max(art_h, len(CARD) * lh) + 40)
    x = 15 + art_w + 22
    width = int(x + W * cw + 18)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" font-family="Menlo, Consolas, \'DejaVu Sans Mono\', monospace">',
           f'<rect width="{width}" height="{height}" rx="14" fill="{t["bg"]}"/>']
    top = (height - art_h) / 2
    # shading in grey, then glasses, moustache and other features in white on top
    ink = open("ink.txt").read().rstrip("\n").split("\n")
    for layer, color, weight in ((art, "#8b949e", "normal"), (ink, "#bcc5cf", "normal")):
        out.append(f'<g font-size="7" fill="{color}" font-weight="{weight}">')
        for i, line in enumerate(layer):
            line = escape(line.ljust(cols)).replace(" ", "&#160;")
            out.append(f'<text x="15" y="{top + (i + 1) * ah - 1.5:.1f}" textLength="{art_w:.1f}" lengthAdjust="spacingAndGlyphs">{line}</text>')
        out.append("</g>")
    out.append('<g font-size="14">')
    top = (height - len(CARD) * lh) / 2
    for i, item in enumerate(CARD):
        body, n = row(item, t)
        out.append(f'<text x="{x:.0f}" y="{top + (i + 1) * lh - 5:.0f}" fill="{t["fg"]}" textLength="{n * cw:.0f}" lengthAdjust="spacingAndGlyphs" xml:space="preserve">{body}</text>')
    out.append("</g></svg>")
    open(name, "w").write("\n".join(out))
