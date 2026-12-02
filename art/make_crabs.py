"""Draws the Mokus crab crew as tiny pixel-art SVGs (and PNG previews with --png).

    python art/make_crabs.py          # writes assets/crabs/*.svg and assets/banner.svg
    python art/make_crabs.py --png    # also writes PNG previews to art/preview/

Every crab shares one 18x9 blocky body. Crabs differ only in their focus: a shade of green, one
piece of niche gear, and a backdrop of the place they work. Edit CREW to change a crab.
"""
import colorsys
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CW, CH = 30, 16        # card size, in pixels
OX, OY = 6, 5          # where the body's top-left sits on the card

# X body, L lit top, D shade, S deep shade, E eye. Light comes from the top left. Same body for every crab.
BODY = [
    "...XLLLLLLLLLLD...",
    "...XXXXXXXXXXXD...",
    "...XXEXXXXXXEXD...",
    "...XXEXXXXXXEXD...",
    ".LXXXXXXXXXXXXXDD.",
    "...XXXXXXXXXXXD...",
    "...DDDDDDDDDDDS...",
    "....S.S....S.S....",
    "....S.S....S.S....",
]

GEAR = {
    "k": "#0b1a10", "s": "#d4dbe3", "t": "#7d8590", "y": "#f5c542", "u": "#b8860b",
    "w": "#f4f1e8", "o": "#8b5a2b", "r": "#ff4d6d", "c": "#7df9ff", "v": "#c084fc",
    "e": "#d9ffb3", "b": "#60a5fa",
}


def rgb(h):
    return tuple(int(h.lstrip("#")[i:i + 2], 16) / 255 for i in (0, 2, 4))


def shade(hex_, dl=0.0, ds=0.0):
    hh, l, s = colorsys.rgb_to_hls(*rgb(hex_))
    r, g, b = colorsys.hls_to_rgb(hh, min(1, max(0, l + dl)), min(1, max(0, s + ds)))
    return "#%02x%02x%02x" % (round(r * 255), round(g * 255), round(b * 255))


def tone(hex_, l):
    """The crab's hue at a fixed lightness, so every backdrop sits equally dark."""
    hh, _, s = colorsys.rgb_to_hls(*rgb(hex_))
    r, g, b = colorsys.hls_to_rgb(hh, l, min(s, 0.5))
    return "#%02x%02x%02x" % (round(r * 255), round(g * 255), round(b * 255))


def put(px, x, y, rows, pal):
    for dy, row in enumerate(rows):
        for dx, ch in enumerate(row):
            if ch != ".":
                px[(x + dx, y + dy)] = pal[ch] if ch in pal else GEAR[ch]


# Backdrops: the niche each crab works in, drawn dim behind it. Each gets (px, line, accent).
def scene_throne(px, line, acc):
    for x in (1, 2, 27, 28):
        for y in range(3, 14):
            px[(x, y)] = acc if x in (2, 27) else line
    for x in range(1, 29, 2):
        px[(x, 1)] = acc


def scene_tidepool(px, line, acc):
    for y in (4, 7):
        for x in range(0, 30):
            if (x + y) % 6 in (0, 1, 2):
                px[(x, y)] = line
    for x, y in ((3, 2), (25, 3), (27, 6), (4, 6)):
        px[(x, y)] = acc


def scene_map(px, line, acc):
    for y in range(0, 14, 4):
        for x in range(30):
            px[(x, y)] = line
    for x in range(0, 30, 5):
        for y in range(14):
            px[(x, y)] = line
    put(px, 2, 2, ["r.r", ".r.", "r.r"], {"r": acc})


def scene_bricks(px, line, acc):
    for y in range(0, 14, 3):
        for x in range(30):
            px[(x, y)] = line
        off = 0 if (y // 3) % 2 else 3
        for x in range(off, 30, 6):
            for d in (1, 2):
                if y + d < 14:
                    px[(x, y + d)] = line
    put(px, 2, 4, ["aa", "aa"], {"a": acc})


def scene_circuit(px, line, acc):
    for x in range(0, 12):
        px[(x, 3)] = line
    for y in range(3, 8):
        px[(11, y)] = line
    for x in range(20, 30):
        px[(x, 6)] = line
    for y in range(1, 6):
        px[(20, y)] = line
    put(px, 2, 6, [".r.", "rrr", "r.r"], {"r": acc})          # the bug being hunted
    put(px, 6, 5, ["c.", ".c", "c."], {"c": GEAR["c"]})


def scene_checks(px, line, acc):
    for y in range(0, 14, 2):
        for x in range((y // 2) % 2 * 2, 30, 4):
            px[(x, y)] = line
            px[(x + 1, y)] = line
    put(px, 2, 3, ["....a", "a..a.", ".aa.."], {"a": acc})    # a passing check mark


def scene_diff(px, line, acc):
    for i, y in enumerate(range(1, 8, 2)):
        for x in range(1, 4 + (i * 5) % 9):
            px[(x, y)] = acc if i % 2 else GEAR["r"]
    for y in range(1, 8, 2):
        for x in range(24, 29):
            px[(x, y)] = line


def scene_wall(px, line, acc):
    for x in range(30):
        px[(x, 3)] = line
        if x % 4 < 2:
            px[(x, 1)] = line
            px[(x, 2)] = line
    for x in range(30):
        for y in range(4, 14):
            if (x + y * 3) % 7 == 0:
                px[(x, y)] = line
    put(px, 26, 5, ["a", "a", "a"], {"a": acc})


def scene_splats(px, line, acc):
    for (x, y), c in zip(((2, 2), (5, 6), (25, 2), (27, 7), (9, 1), (21, 5), (3, 10)),
                         (GEAR["r"], GEAR["b"], GEAR["y"], GEAR["v"], acc, GEAR["c"], GEAR["r"])):
        put(px, x, y, [".a.", "aaa", ".a."], {"a": c})


def scene_trimmings(px, line, acc):
    for i, (x, y) in enumerate(((2, 1), (7, 4), (24, 2), (26, 6), (4, 8), (18, 1))):
        for d in range(2 + i % 3):
            px[(x + d, y)] = acc if i % 2 else line


def scene_paper(px, line, acc):
    for y in range(2, 14, 2):
        for x in range(2, 28):
            px[(x, y)] = line
    for y in range(1, 14):
        px[(4, y)] = acc
    put(px, 25, 9, ["kk", "kk"], {"k": GEAR["k"]})            # an ink pot


CREW = [
    {"id": "mokus", "name": "Mokus", "hue": "#10b981", "model": "opus", "role": "Leader",
     "focus": "Sizes the job, calls the crew, holds the line on done.",
     "gear": "crown, third eye and scepter", "niche": "the throne room",
     "scene": scene_throne, "accent": "#b8860b",
     "patches": [(10, 2, ["y..yy..y", "yyyyyyyy", "yryyyyry"]),
                 (14, 6, ["vv"]),
                 (22, 1, [".y.", "yey", ".y.", ".u.", ".u.", ".u.", ".u.", ".u.", ".u."])]},
    {"id": "periscope", "name": "Periscope", "hue": "#6ee7b7", "model": "haiku", "role": "Scout",
     "focus": "Finds where the code lives and maps it.",
     "gear": "periscope", "niche": "a tide pool", "mutate": ["drool"],
     "scene": scene_tidepool, "accent": "#7df9ff",
     "patches": [(14, 0, ["tttc", "t...", "t...", "t...", "t..."])]},
    {"id": "plotter", "name": "Plotter", "hue": "#00a86b", "model": "opus", "role": "Planner",
     "focus": "Cuts work into slices with owners and done-checks.",
     "gear": "battle map", "niche": "the war table",
     "scene": scene_map, "accent": "#ff4d6d",
     "patches": [(22, 3, ["uwwwu", "uwrwu", "uwwkw", "ukwwu", "uwwwu", ".u.u."])]},
    {"id": "clamp", "name": "Clamp", "hue": "#84cc16", "model": "sonnet", "role": "Builder",
     "focus": "Bolts one slice in place and runs its check.",
     "gear": "hard hat and wrench", "niche": "the workshop", "mutate": ["drool"],
     "scene": scene_bricks, "accent": "#f5c542",
     "patches": [(11, 3, [".yyyyyy.", "yyyyyyyyyy"]),
                 (22, 3, ["s.s", "sss", ".t.", ".t.", ".t.", ".t."])]},
    {"id": "zapper", "name": "Zapper", "hue": "#b5e61d", "model": "sonnet", "role": "Debugger",
     "focus": "Reproduces the bug, zaps the root cause, proves it.",
     "gear": "bug blaster", "niche": "the circuit board", "mutate": ["spikes", "glow-eyes"],
     "scene": scene_circuit, "accent": "#ff4d6d",
     "patches": [(22, 8, ["ttttsc.c", "t....c..", "......c."])]},
    {"id": "prodder", "name": "Prodder", "hue": "#14b8a6", "model": "sonnet", "role": "Tester",
     "focus": "Writes the failing test first, then prods the edges.",
     "gear": "trident", "niche": "the test range", "mutate": ["drool"],
     "scene": scene_checks, "accent": "#4ade80",
     "patches": [(21, 0, ["s.s.s", "sssss", "..o..", "..o..", "..o..", "..o..", "..o..", "..o..", "..o.."])]},
    {"id": "pincer", "name": "Pincer", "hue": "#8a9a2b", "model": "sonnet", "role": "Reviewer",
     "focus": "Reads every hunk and cuts the bugs out of a diff.",
     "gear": "twin blades", "niche": "the diff pit", "mutate": ["spikes"],
     "scene": scene_diff, "accent": "#4ade80",
     "patches": [(2, 4, ["s....", ".s...", "..s..", "...s.", "....u"]),
                 (23, 4, ["....s", "...s.", "..s..", ".s...", "u...."])]},
    {"id": "bulwark", "name": "Bulwark", "hue": "#228b3c", "model": "sonnet", "role": "Security",
     "focus": "Guards every trust boundary the change crosses.",
     "gear": "tower shield", "niche": "the castle wall", "mutate": ["spikes"],
     "scene": scene_wall, "accent": "#f5c542",
     "patches": [(21, 6, ["sssss", "syrys", "syyys", "syyys", ".sys.", "..s.."])]},
    {"id": "glaze", "name": "Glaze", "hue": "#3ddc84", "model": "sonnet", "role": "Designer",
     "focus": "Paints UI in the project's own design system.",
     "gear": "beret and brush", "niche": "the paint studio",
     "scene": scene_splats, "accent": "#3ddc84",
     "patches": [(10, 3, ["...rr...", "rrrrrrrr"]),
                 (23, 2, ["v", "v", "s", "o", "o", "o", "o"])]},
    {"id": "snip", "name": "Snip", "hue": "#5ef000", "model": "sonnet", "role": "Simplifier",
     "focus": "Cuts dead code while the tests stay green.",
     "gear": "shears", "niche": "the cutting floor", "mutate": ["spikes"],
     "scene": scene_trimmings, "accent": "#ff4d6d",
     "patches": [(22, 4, ["s...s", ".s.s.", "..s..", ".r.r.", "r...r"])]},
    {"id": "quill", "name": "Quill", "hue": "#9caf88", "model": "haiku", "role": "Scribe",
     "focus": "Writes the docs, changelog and PR words.",
     "gear": "quill", "niche": "the scriptorium",
     "scene": scene_paper, "accent": "#ff4d6d",
     "patches": [(22, 3, ["..w", ".ww", ".wt", "wt.", "t..", "k.."])]},
]


SPARK = {GEAR["c"], GEAR["e"]}
EYES = [(OX + 5, OY + 2), (OX + 12, OY + 2), (OX + 5, OY + 3), (OX + 12, OY + 3)]
STYLE = ("<style>.bob{animation:bob 1.8s steps(1) infinite}"
         "@keyframes bob{0%,50%{transform:translateY(0)}50.01%,100%{transform:translateY(-1px)}}"
         ".lid{opacity:0;animation:blink 5s steps(1) infinite}"
         "@keyframes blink{0%,93%{opacity:0}94%,97%{opacity:1}98%,100%{opacity:0}}"
         ".spark{animation:spark 1.1s steps(1) infinite}@keyframes spark{0%,49%{opacity:1}50%,100%{opacity:.35}}"
         "@media (prefers-reduced-motion:reduce){.bob,.lid,.spark{animation:none}}</style>")


def layers(crab, scene=True):
    """The pieces of one crab: back (scene, floor, shadow), crab (body and gear), lids (for blinking)
    and spark (glowing gear pixels that flicker). Each is {(x, y): colour}."""
    base = crab["hue"]
    pal = {"X": base, "L": shade(base, +0.13), "D": shade(base, -0.12), "S": shade(base, -0.22), "E": GEAR["k"]}
    back, px = {}, {}
    if scene:
        for x in range(CW):                                       # dusk gradient, lit in the middle
            for y in range(CH):
                lit = 0.035 if 4 <= x <= 25 and 4 <= y <= 13 else 0
                back[(x, y)] = tone(base, 0.06 + 0.005 * y + lit)
        crab["scene"](back, tone(base, 0.17), shade(crab["accent"], -0.12, -0.2))
        for x in range(CW):
            back[(x, 14)] = tone(base, 0.27)
            back[(x, 15)] = tone(base, 0.19)
    for x in range(OX + 2, OX + 16):                              # contact shadow
        back[(x, OY + 9)] = tone(base, 0.11) if scene else "#00000066"
    put(px, OX, OY, BODY, pal)
    seed = sum(map(ord, crab["id"]))
    for i in range(2):                                            # mutant glow spots
        px[(OX + 4 + (seed * (i + 3)) % 10, OY + (1, 5)[i % 2])] = shade(base, +0.25)
    for m in crab.get("mutate", []):
        if m == "spikes":
            for x in (10, 13, 16, 19):
                px[(x, OY - 1)] = pal["D"]
        if m == "drool":
            px[(15, OY + 7)] = GEAR["e"]
            px[(15, OY + 8)] = GEAR["e"]
        if m == "glow-eyes":
            for e in EYES:
                px[e] = GEAR["c"]
    for x, y, rows in crab["patches"]:
        put(px, x, y, rows, pal)
    spark = {k: v for k, v in px.items() if v in SPARK}
    crab_px = {k: v for k, v in px.items() if k not in spark}
    lids = {e: pal["X"] for e in EYES if crab_px.get(e) == GEAR["k"]}
    return {"back": back, "crab": crab_px, "lids": lids, "spark": spark}


def crab_pixels(crab, scene=True):
    """All layers flattened, for previews."""
    lay = layers(crab, scene)
    return {**lay["back"], **lay["crab"], **lay["spark"]}


def rects(px, scale=1, dx=0, dy=0):
    """One rect per run of one colour along a row."""
    out, rows = [], {}
    for (x, y), c in px.items():
        rows.setdefault(y, {})[x] = c
    for y in sorted(rows):
        xs = sorted(rows[y])
        i = 0
        while i < len(xs):
            j = i
            while j + 1 < len(xs) and xs[j + 1] == xs[j] + 1 and rows[y][xs[j + 1]] == rows[y][xs[i]]:
                j += 1
            out.append(f'<rect x="{dx + xs[i] * scale}" y="{dy + y * scale}" width="{(j - i + 1) * scale}" '
                       f'height="{scale}" fill="{rows[y][xs[i]]}"/>')
            i = j + 1
    return "".join(out)


def animated(lay, delay):
    """The crab, bobbing, blinking and sparking, with its own phase so a crew never moves in step."""
    d = f'style="animation-delay:{delay:.2f}s"'
    return (f'<g class="bob" {d}>{rects(lay["crab"])}<g class="lid" {d}>{rects(lay["lids"])}</g>'
            f'<g class="spark" {d}>{rects(lay["spark"])}</g></g>')


def card_svg(crab, n):
    lay = layers(crab)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {CW} {CH}" width="{CW * 8}" height="{CH * 8}" '
            f'shape-rendering="crispEdges" role="img" aria-label="{crab["name"]}, the {crab["role"].lower()} '
            f'crab, with {crab["gear"]} in {crab["niche"]}"><title>{crab["name"]} - {crab["role"]}</title>{STYLE}'
            f'{rects(lay["back"])}{animated(lay, -0.37 * n)}</svg>\n')


def banner_svg():
    bw, bh, ground = 1280, 400, 344
    mono = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {bw} {bh}" width="{bw}" height="{bh}" '
         f'shape-rendering="crispEdges" role="img" aria-label="Mokus and the mutant crab crew: eleven green pixel crabs">',
         '<title>Mokus and the mutant crab crew</title>', STYLE,
         '<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#020c07"/>'
         '<stop offset="0.7" stop-color="#0a2716"/><stop offset="1" stop-color="#0f3a21"/></linearGradient>'
         '<radialGradient id="glow" cx="0.5" cy="0.5" r="0.5">'
         '<stop offset="0" stop-color="#34d399" stop-opacity="0.45"/><stop offset="1" stop-color="#34d399" '
         'stop-opacity="0"/></radialGradient></defs>',
         f'<rect width="{bw}" height="{bh}" fill="url(#sky)"/>']
    for i in range(18):                                   # far kelp, for depth
        x, h = 20 + (i * 71) % (bw - 40), 60 + (i * 37) % 120
        for k in range(0, h, 12):
            p.append(f'<rect x="{x + (6 if (k // 12) % 2 else 0)}" y="{ground - 58 - k}" width="6" height="12" '
                     f'fill="#0d3a22" opacity="0.8"/>')
    for i in range(34):                                   # rising bubbles
        x, y, s = (i * 137) % bw, 40 + (i * 71) % 240, 5 + (i % 3) * 5
        p.append(f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="#34d399" opacity="{0.1 + (i % 4) * 0.06:.2f}">'
                 f'<animate attributeName="y" values="{y};{y - 30};{y}" dur="{5 + i % 4}s" repeatCount="indefinite"/></rect>')
    p.append(f'<rect x="0" y="{ground}" width="{bw}" height="{bh - ground}" fill="#0f3d24"/>')
    for x in range(0, bw, 20):
        p.append(f'<rect x="{x}" y="{ground}" width="20" height="{(10 + (x * 7) % 22) if (x // 20) % 3 else 6}" fill="#1f7a45"/>')
    p.append(f'<rect x="0" y="{ground}" width="{bw}" height="5" fill="#4ade80"/>')
    p.append('<ellipse cx="640" cy="250" rx="300" ry="180" fill="url(#glow)"/>')
    p.append(f'<text x="640" y="68" text-anchor="middle" font-family="{mono}" font-size="58" font-weight="800" '
             'letter-spacing="12" fill="#a7f3d0">MOKUS</text>')
    p.append(f'<text x="640" y="102" text-anchor="middle" font-family="{mono}" font-size="17" letter-spacing="4" '
             'fill="#6ee7b7">&amp; THE MUTANT CRAB CREW FOR CLAUDE CODE</text>')
    for x0 in (60, 880):                                  # a back ledge for the rear tier
        p.append(f'<rect x="{x0}" y="{ground - 58}" width="340" height="58" fill="#0c3320"/>'
                 f'<rect x="{x0}" y="{ground - 58}" width="340" height="4" fill="#2f9e5c"/>')
    c = {k["id"]: k for k in CREW}
    tiers = [  # ids, pixel size, x of first crab, step, lift, mirrored
        (["periscope", "plotter"], 5, 110, 150, 58, False),
        (["quill", "snip"], 5, 110, 150, 58, True),
        (["clamp", "zapper", "prodder"], 6, 18, 150, 0, False),
        (["glaze", "bulwark", "pincer"], 6, 18, 150, 0, True),
        (["mokus"], 11, 640 - CW * 11 // 2, 0, 0, False),
    ]
    n = 0
    for ids, s, x0, step, lift, right in tiers:
        for j, cid in enumerate(ids):
            x = x0 + j * step
            if right:
                x = bw - x - CW * s
            lay = layers(c[cid], scene=False)
            p.append(f'<g transform="translate({x} {ground - (OY + 9) * s - lift}) scale({s})">'
                     f'{rects(lay["back"])}{animated(lay, -0.29 * n)}</g>')
            n += 1
    p.append('</svg>\n')
    return "".join(p)


def main():
    out = os.path.join(ROOT, "assets", "crabs")
    os.makedirs(out, exist_ok=True)
    for n, c in enumerate(CREW):
        with open(os.path.join(out, c["id"] + ".svg"), "w") as f:
            f.write(card_svg(c, n))
    with open(os.path.join(ROOT, "assets", "banner.svg"), "w") as f:
        f.write(banner_svg())
    if "--png" in sys.argv:
        from PIL import Image
        prev = os.path.join(ROOT, "art", "preview")
        os.makedirs(prev, exist_ok=True)
        k = 12
        sheet = Image.new("RGB", (CW * k * 4 + 30, CH * k * 3 + 20), (13, 17, 23))
        for n, c in enumerate(CREW):
            img = Image.new("RGB", (CW * k, CH * k))
            for (x, y), col in crab_pixels(c).items():
                img.paste(tuple(int(col[i:i + 2], 16) for i in (1, 3, 5)), (x * k, y * k, x * k + k, y * k + k))
            sheet.paste(img, ((n % 4) * (CW * k + 10), (n // 4) * (CH * k + 10)))
        sheet.save(os.path.join(prev, "sheet.png"))
    print(f"{len(CREW)} crabs drawn")


if __name__ == "__main__":
    main()
