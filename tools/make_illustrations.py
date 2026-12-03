"""產生每道菜的插圖（SVG），輸出到 assets/dishes/<食譜檔名>.svg。
這些是自己畫的插圖，可以自由公開使用。有實際照片時，在食譜加上 image: 欄位即可取代插圖。
執行：python3 tools/make_illustrations.py
"""
import math, random, pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "dishes"
W, H = 400, 260

def rnd(seed):
    r = random.Random(seed); return r

def bg(color):
    return f'<rect width="{W}" height="{H}" fill="{color}"/>' \
           f'<circle cx="60" cy="40" r="90" fill="#ffffff" opacity="0.18"/>' \
           f'<circle cx="360" cy="230" r="110" fill="#000000" opacity="0.04"/>'

def plate(cx=200, cy=145, rx=160, ry=82):
    return (f'<ellipse cx="{cx}" cy="{cy+10}" rx="{rx}" ry="{ry}" fill="#000" opacity="0.10"/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#fbfaf7" stroke="#e3ddd2" stroke-width="2"/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{rx-26}" ry="{ry-16}" fill="#f2efe8"/>')

def bowl(liquid, cx=200, top=110, rx=135, ry=38, depth=95, rim="#fbfaf7"):
    return (f'<ellipse cx="{cx}" cy="{top+depth+8}" rx="{rx*0.8}" ry="16" fill="#000" opacity="0.10"/>'
            f'<path d="M{cx-rx},{top} A{rx},{depth} 0 0 0 {cx+rx},{top} Z" fill="{rim}" stroke="#e3ddd2" stroke-width="2"/>'
            f'<path d="M{cx-rx+20},{top+depth*0.55} Q{cx},{top+depth*0.75} {cx+rx-20},{top+depth*0.55}" stroke="#2f6b55" stroke-width="5" fill="none" opacity="0.55"/>'
            f'<ellipse cx="{cx}" cy="{top}" rx="{rx}" ry="{ry}" fill="{rim}" stroke="#e3ddd2" stroke-width="2"/>'
            f'<ellipse cx="{cx}" cy="{top+2}" rx="{rx-12}" ry="{ry-8}" fill="{liquid}"/>')

def scatter(r, n, cx, cy, rx, ry):
    pts = []
    for _ in range(n):
        a = r.uniform(0, 2*math.pi); d = math.sqrt(r.uniform(0, 1))
        pts.append((cx + math.cos(a)*rx*d, cy + math.sin(a)*ry*d))
    return sorted(pts, key=lambda p: p[1])

def cubes(r, n, color, top, cx=200, cy=140, rx=105, ry=48, s=34, fat=None):
    out = []
    for x, y in scatter(r, n, cx, cy, rx, ry):
        a = r.uniform(-25, 25); w = s*r.uniform(0.85, 1.15)
        out.append(f'<g transform="translate({x:.0f},{y:.0f}) rotate({a:.0f})">'
                   f'<rect x="{-w/2:.0f}" y="{-w/2:.0f}" width="{w:.0f}" height="{w*0.85:.0f}" rx="7" fill="{color}"/>'
                   f'<rect x="{-w/2:.0f}" y="{-w/2:.0f}" width="{w:.0f}" height="{w*0.3:.0f}" rx="6" fill="{top}"/>'
                   + (f'<rect x="{-w/2+3:.0f}" y="{w*0.05:.0f}" width="{w-6:.0f}" height="4" rx="2" fill="{fat}" opacity="0.8"/>' if fat else '')
                   + f'<ellipse cx="{-w/5:.0f}" cy="{-w/3:.0f}" rx="{w/6:.0f}" ry="2.5" fill="#fff" opacity="0.35"/></g>')
    return ''.join(out)

def garnish(r, n, cx=200, cy=140, rx=110, ry=50, green="#5aa04a", red="#d23a2a", reds=0):
    out = []
    for x, y in scatter(r, n, cx, cy, rx, ry):
        a = r.uniform(0, 180)
        out.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="9" height="4" rx="2" fill="{green}" transform="rotate({a:.0f} {x:.0f} {y:.0f})"/>')
    for x, y in scatter(r, reds, cx, cy, rx, ry):
        out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="3.5" fill="{red}"/>')
    return ''.join(out)

def leaves(r, n, cx=200, cy=140, rx=110, ry=50, colors=("#4f9a3c", "#76b84f", "#3d7f2f", "#a6d07a")):
    out = []
    for x, y in scatter(r, n, cx, cy, rx, ry):
        a = r.uniform(0, 180); c = r.choice(colors); L = r.uniform(26, 40)
        out.append(f'<g transform="translate({x:.0f},{y:.0f}) rotate({a:.0f})">'
                   f'<ellipse rx="{L:.0f}" ry="{L*0.42:.0f}" fill="{c}"/>'
                   f'<line x1="{-L*0.8:.0f}" y1="0" x2="{L*0.8:.0f}" y2="0" stroke="#e8f3d8" stroke-width="2" opacity="0.7"/></g>')
    return ''.join(out)

def shrimp(x, y, a, s=1.0):
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate({a:.0f}) scale({s})">'
            f'<path d="M-18,4 A18,18 0 1 1 14,10" fill="none" stroke="#f08a4b" stroke-width="12" stroke-linecap="round"/>'
            f'<path d="M-16,4 A16,16 0 1 1 12,8" fill="none" stroke="#ffd2b0" stroke-width="3" stroke-dasharray="4 5" stroke-linecap="round"/>'
            f'<path d="M14,10 l12,-2 l-4,10 z" fill="#e5602b"/></g>')

def svg(body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{title}插圖">'
            f'<title>{title}</title>{body}</svg>\n')

def dish(slug, title, seed):
    r = rnd(seed)
    if slug == "braised-pork":
        b = bg("#f3e3cf") + plate() + cubes(r, 11, "#8a3b1c", "#c98a5c", fat="#f3d2a8") + garnish(r, 10)
    elif slug == "braised-pig-trotters":
        b = bg("#efdccb") + plate()
        for x, y in scatter(r, 8, 200, 140, 100, 45):
            a = r.uniform(0, 180)
            b += (f'<g transform="translate({x:.0f},{y:.0f}) rotate({a:.0f})"><ellipse rx="32" ry="22" fill="#6e2b12"/>'
                  f'<ellipse rx="26" ry="15" fill="#8d3d1b"/><circle cx="8" cy="-2" r="7" fill="#f4e3c8"/><circle cx="8" cy="-2" r="3" fill="#d9bf98"/>'
                  f'<ellipse cx="-12" cy="-10" rx="10" ry="3" fill="#fff" opacity="0.35"/></g>')
        b += garnish(r, 8, reds=2)
    elif slug == "pig-head-skin":
        b = bg("#f6e7dc") + plate()
        for x, y in scatter(r, 14, 200, 140, 105, 48):
            a = r.uniform(0, 180)
            b += (f'<g transform="translate({x:.0f},{y:.0f}) rotate({a:.0f})"><path d="M-26,-6 Q0,-16 26,-6 L22,8 Q0,0 -22,8 Z" fill="#f1cdb2"/>'
                  f'<path d="M-26,-6 Q0,-16 26,-6" stroke="#b9774e" stroke-width="4" fill="none"/></g>')
        b += garnish(r, 22, reds=8)
    elif slug == "white-cut-chicken":
        b = bg("#f2ead6") + plate()
        for i, (x, y) in enumerate(scatter(r, 9, 200, 140, 100, 44)):
            a = r.uniform(-20, 20)
            b += (f'<g transform="translate({x:.0f},{y:.0f}) rotate({a:.0f})"><rect x="-26" y="-14" width="52" height="28" rx="10" fill="#f7f1df"/>'
                  f'<rect x="-26" y="-14" width="52" height="10" rx="6" fill="#f2d98f"/></g>')
        b += garnish(r, 10)
    elif slug == "green-beans-chicken":
        b = bg("#e9efd9") + plate() + cubes(r, 8, "#e3b77d", "#c88b45", s=26)
        for x, y in scatter(r, 16, 200, 140, 110, 50):
            a = r.uniform(0, 180)
            b += f'<rect x="{x-24:.0f}" y="{y-5:.0f}" width="48" height="10" rx="5" fill="#4f9a3c" transform="rotate({a:.0f} {x:.0f} {y:.0f})"/>'
        b += garnish(r, 0, reds=6)
    elif slug == "pan-fried-salmon":
        b = bg("#f7e2d6") + plate()
        for x, y, a in [(150, 140, -8), (250, 145, 6)]:
            b += (f'<g transform="translate({x},{y}) rotate({a})"><rect x="-52" y="-30" width="104" height="60" rx="14" fill="#f2864f"/>'
                  f'<rect x="-52" y="18" width="104" height="12" rx="6" fill="#9c4a24"/>'
                  + ''.join(f'<path d="M{-40+i*16},-26 q8,22 0,42" stroke="#ffd9c2" stroke-width="3" fill="none"/>' for i in range(6))
                  + '</g>')
        b += '<circle cx="300" cy="105" r="22" fill="#f6e04a"/><circle cx="300" cy="105" r="16" fill="#fbf096"/>'
        b += garnish(r, 6)
    elif slug == "white-boiled-shrimp":
        b = bg("#f8e6d8") + plate()
        for x, y in scatter(r, 10, 200, 140, 100, 44):
            b += shrimp(x, y, r.uniform(0, 360), 0.95)
        b += garnish(r, 6)
    elif slug == "shrimp-omelette":
        b = bg("#f8f0cf") + plate()
        b += '<path d="M90,140 C90,90 310,85 312,138 C315,190 92,195 90,140 Z" fill="#f6c63d"/><path d="M110,138 C112,104 292,100 294,136" fill="none" stroke="#e1a826" stroke-width="5" opacity="0.6"/>'
        for x, y in scatter(r, 7, 200, 140, 85, 32):
            b += shrimp(x, y, r.uniform(0, 360), 0.6)
        b += garnish(r, 18, cx=200, cy=140, rx=90, ry=34)
    elif slug == "garlic-greens":
        b = bg("#e6efda") + plate() + leaves(r, 22, colors=("#cfe3a4", "#a7cf7a", "#e1edc4", "#8dbb5e"))
        for x, y in scatter(r, 10, 200, 140, 100, 45):
            b += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="6" ry="4" fill="#fff6dc" stroke="#e2c98a"/>'
    elif slug == "cucumber-salad":
        b = bg("#e3f0e3") + plate()
        for x, y in scatter(r, 16, 200, 140, 105, 48):
            a = r.uniform(0, 180)
            b += (f'<g transform="translate({x:.0f},{y:.0f}) rotate({a:.0f})"><path d="M-22,0 L-10,-14 L14,-12 L22,4 L6,14 L-16,10 Z" fill="#3f8a3a"/>'
                  f'<path d="M-14,0 L-6,-8 L10,-6 L14,3 L4,8 L-10,6 Z" fill="#dff0c8"/></g>')
        b += garnish(r, 4, reds=10)
    elif slug == "tomato-beef-radish-soup":
        b = bg("#f6e1d3") + bowl("#d9643a")
        for x, y in scatter(r, 12, 200, 112, 100, 22):
            kind = r.choice(["beef", "radish", "tomato"])
            c = {"beef": "#6b3016", "radish": "#f7f0de", "tomato": "#e2392a"}[kind]
            b += f'<rect x="{x-11:.0f}" y="{y-8:.0f}" width="22" height="16" rx="5" fill="{c}" transform="rotate({r.uniform(-30,30):.0f} {x:.0f} {y:.0f})"/>'
        b += garnish(r, 14, cy=110, rx=100, ry=22)
    elif slug == "sweet-rice-balls":
        b = bg("#f4e4da") + bowl("#a5622f")
        for x, y in scatter(r, 16, 200, 112, 100, 22):
            c = r.choice(["#ffffff", "#ffffff", "#f6b5c0"])
            b += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="9" fill="{c}"/><circle cx="{x-3:.0f}" cy="{y-3:.0f}" r="3" fill="#fff" opacity="0.7"/>'
    elif slug == "steamed-rice":
        b = bg("#efeadf") + bowl("#ffffff", top=125, ry=34)
        b += '<path d="M78,125 Q200,40 322,125 Z" fill="#ffffff"/>'
        for x, y in scatter(r, 70, 200, 105, 105, 22):
            b += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="4" ry="2" fill="#ece7da" transform="rotate({r.uniform(0,180):.0f} {x:.0f} {y:.0f})"/>'
    elif slug == "seasonal-fruit":
        b = bg("#fbeed8") + plate()
        for x, y in [(140, 130), (200, 112), (255, 135)]:
            b += f'<circle cx="{x}" cy="{y}" r="32" fill="#f39a1e"/><circle cx="{x-10}" cy="{y-10}" r="8" fill="#ffc56b" opacity="0.7"/><ellipse cx="{x+6}" cy="{y-32}" rx="9" ry="4" fill="#4f9a3c"/>'
        for x, y in [(175, 170), (230, 172)]:
            b += f'<path d="M{x-24},{y} Q{x},{y-22} {x+24},{y} Q{x},{y+16} {x-24},{y} Z" fill="#a8d16f"/><path d="M{x-16},{y} Q{x},{y-10} {x+16},{y} Q{x},{y+8} {x-16},{y} Z" fill="#f8f4e4"/>'
        for x, y in [(300, 165), (110, 170)]:
            b += f'<path d="M{x-16},{y+16} Q{x-22},{y-14} {x},{y-20} Q{x+22},{y-14} {x+16},{y+16} Z" fill="#c8263a"/><ellipse cx="{x-5}" cy="{y-6}" rx="4" ry="8" fill="#fff" opacity="0.3"/>'
    elif slug == "roast-beef":
        b = bg("#f0ddd0") + plate()
        for i in range(6):
            x = 120 + i*32; y = 140 + (i % 2)*6
            b += (f'<g transform="translate({x},{y}) rotate({-15+i*6})"><ellipse rx="34" ry="46" fill="#6a2e15"/>'
                  f'<ellipse rx="28" ry="40" fill="#b8555a"/><ellipse rx="18" ry="28" fill="#d9767a"/></g>')
        b += '<path d="M250,190 q20,-10 40,0" stroke="#3f7f2f" stroke-width="5" fill="none"/>' + garnish(r, 6, green="#3f7f2f")
        b += ''.join(f'<rect x="{x}" y="{y}" width="14" height="3" rx="1.5" fill="#3f7f2f" transform="rotate({a} {x} {y})"/>' for x, y, a in [(260,186,-30),(272,182,30),(284,186,-30)])
    else:
        b = bg("#eee8dc") + plate() + garnish(r, 20)
    return svg(b, title)

if __name__ == "__main__":
    import re
    OUT.mkdir(parents=True, exist_ok=True)
    recipes = pathlib.Path(__file__).resolve().parent.parent / "_recipes"
    for f in sorted(recipes.glob("*.md")):
        title = re.search(r"^title:\s*(.+)$", f.read_text(encoding="utf-8"), re.M).group(1).strip()
        (OUT / f"{f.stem}.svg").write_text(dish(f.stem, title, f.stem), encoding="utf-8")
        print("wrote", f.stem)
