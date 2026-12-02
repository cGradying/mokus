"""Draws the Mokus crab crew as tiny pixel-art SVGs (and PNG previews with --png).

    python art/make_crabs.py          # writes assets/crabs/*.svg and assets/banner.svg
    python art/make_crabs.py --png    # also writes PNG previews to art/preview/

Every crab shares one 18x5 blocky body. Crabs differ only in their focus: a shade of green, one
piece of niche gear, and a backdrop of the place they work. Edit CREW to change a crab.
"""
import colorsys
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CW, CH = 30, 16        # card size, in pixels
OX, OY = 6, 9          # where the body's top-left sits on the card

# X body, E eye, D underside. The same body for every crab.
BODY = [
    "...XXXXXXXXXXXX...",
    "...XXEXXXXXXEXX...",
    ".XXXXXXXXXXXXXXXX.",
    "...DDDDDDDDDDDD...",
    "....D.D....D.D....",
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
     "patches": [(10, 6, ["y..yy..y", "yyyyyyyy", "yryyyyry"]),
                 (14, 10, ["vv"]),
                 (22, 3, [".y.", "yey", ".y.", ".u.", ".u.", ".u.", ".u.", ".u.", ".u."])]},
    {"id": "periscope", "name": "Periscope", "hue": "#6ee7b7", "model": "haiku", "role": "Scout",
     "focus": "Finds where the code lives and maps it.",
     "gear": "periscope", "niche": "a tide pool", "mutate": ["drool"],
     "scene": scene_tidepool, "accent": "#7df9ff",
     "patches": [(14, 2, ["tttc", "t...", "t...", "t...", "t...", "t...", "t..."])]},
    {"id": "plotter", "name": "Plotter", "hue": "#00a86b", "model": "opus", "role": "Planner",
     "focus": "Cuts work into slices with owners and done-checks.",
     "gear": "battle map", "niche": "the war table",
     "scene": scene_map, "accent": "#ff4d6d",
     "patches": [(22, 5, ["uwwwu", "uwrwu", "uwwkw", "ukwwu", "uwwwu", ".u.u."])]},
    {"id": "clamp", "name": "Clamp", "hue": "#84cc16", "model": "sonnet", "role": "Builder",
     "focus": "Bolts one slice in place and runs its check.",
     "gear": "hard hat and wrench", "niche": "the workshop", "mutate": ["drool"],
     "scene": scene_bricks, "accent": "#f5c542",
     "patches": [(11, 7, [".yyyyyy.", "yyyyyyyyyy"]),
                 (22, 5, ["s.s", "sss", ".t.", ".t.", ".t.", ".t."])]},
    {"id": "zapper", "name": "Zapper", "hue": "#b5e61d", "model": "sonnet", "role": "Debugger",
     "focus": "Reproduces the bug, zaps the root cause, proves it.",
     "gear": "bug blaster", "niche": "the circuit board", "mutate": ["spikes", "glow-eyes"],
     "scene": scene_circuit, "accent": "#ff4d6d",
     "patches": [(22, 10, ["ttttsc.c", "t....c..", "......c."])]},
    {"id": "prodder", "name": "Prodder", "hue": "#14b8a6", "model": "sonnet", "role": "Tester",
     "focus": "Writes the failing test first, then prods the edges.",
     "gear": "trident", "niche": "the test range", "mutate": ["drool"],
     "scene": scene_checks, "accent": "#4ade80",
     "patches": [(21, 2, ["s.s.s", "sssss", "..o..", "..o..", "..o..", "..o..", "..o..", "..o..", "..o.."])]},
    {"id": "pincer", "name": "Pincer", "hue": "#8a9a2b", "model": "sonnet", "role": "Reviewer",
     "focus": "Reads every hunk and cuts the bugs out of a diff.",
     "gear": "twin blades", "niche": "the diff pit", "mutate": ["spikes"],
     "scene": scene_diff, "accent": "#4ade80",
     "patches": [(2, 6, ["s....", ".s...", "..s..", "...s.", "....u"]),
                 (23, 6, ["....s", "...s.", "..s..", ".s...", "u...."])]},
    {"id": "bulwark", "name": "Bulwark", "hue": "#228b3c", "model": "sonnet", "role": "Security",
     "focus": "Guards every trust boundary the change crosses.",
     "gear": "tower shield", "niche": "the castle wall", "mutate": ["spikes"],
     "scene": scene_wall, "accent": "#f5c542",
     "patches": [(21, 8, ["sssss", "syrys", "syyys", "syyys", ".sys.", "..s.."])]},
    {"id": "glaze", "name": "Glaze", "hue": "#3ddc84", "model": "sonnet", "role": "Designer",
     "focus": "Paints UI in the project's own design system.",
     "gear": "beret and brush", "niche": "the paint studio",
     "scene": scene_splats, "accent": "#3ddc84",
     "patches": [(10, 7, ["...rr...", "rrrrrrrr"]),
                 (23, 4, ["v", "v", "s", "o", "o", "o", "o"])]},
    {"id": "snip", "name": "Snip", "hue": "#5ef000", "model": "sonnet", "role": "Simplifier",
     "focus": "Cuts dead code while the tests stay green.",
     "gear": "shears", "niche": "the cutting floor", "mutate": ["spikes"],
     "scene": scene_trimmings, "accent": "#ff4d6d",
     "patches": [(22, 6, ["s...s", ".s.s.", "..s..", ".r.r.", "r...r"])]},
    {"id": "quill", "name": "Quill", "hue": "#9caf88", "model": "haiku", "role": "Scribe",
     "focus": "Writes the docs, changelog and PR words.",
     "gear": "quill", "niche": "the scriptorium",
     "scene": scene_paper, "accent": "#ff4d6d",
     "patches": [(22, 5, ["..w", ".ww", ".wt", "wt.", "t..", "k.."])]},
]


def crab_pixels(crab, scene=True):
    """{(x, y): colour} for one card; scene=False gives the crab alone on a transparent ground."""
    base = crab["hue"]
    pal = {"X": base, "D": shade(base, -0.14), "E": GEAR["k"]}
    px = {}
    if scene:
        bg, line, floor = tone(base, 0.09), tone(base, 0.16), tone(base, 0.22)
        for x in range(CW):
            for y in range(CH):
                px[(x, y)] = bg
        crab["scene"](px, line, shade(crab["accent"], -0.12, -0.2))
        for x in range(CW):
            for y in (14, 15):
                px[(x, y)] = floor
    put(px, OX, OY, BODY, pal)
    seed = sum(map(ord, crab["id"]))
    for i in range(2):                                   # mutant spots
        px[(OX + 4 + (seed * (i + 3)) % 10, OY + (i % 2) * 2)] = shade(base, +0.25)
    for m in crab.get("mutate", []):
        if m == "spikes":
            for x in (10, 13, 16, 19):
                px[(x, OY - 1)] = pal["D"]
        if m == "drool":
            px[(15, OY + 4)] = GEAR["e"]
            px[(15, OY + 5)] = GEAR["e"]
        if m == "glow-eyes":
            px[(OX + 5, OY + 1)] = GEAR["c"]
            px[(OX + 12, OY + 1)] = GEAR["c"]
    for x, y, rows in crab["patches"]:
        put(px, x, y, rows, pal)
    return px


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


def card_svg(crab):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {CW} {CH}" width="{CW * 8}" height="{CH * 8}" '
            f'shape-rendering="crispEdges" role="img" aria-label="{crab["name"]}, the {crab["role"].lower()} '
            f'crab, with {crab["gear"]} in {crab["niche"]}"><title>{crab["name"]} - {crab["role"]}</title>'
            f'{rects(crab_pixels(crab))}</svg>\n')


def banner_svg():
    bw, bh, ground = 1280, 400, 344
    mono = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {bw} {bh}" width="{bw}" height="{bh}" '
         f'shape-rendering="crispEdges" role="img" aria-label="Mokus and the mutant crab crew: eleven green pixel crabs">',
         '<title>Mokus and the mutant crab crew</title>',
         '<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#03110a"/>'
         '<stop offset="1" stop-color="#0b2a18"/></linearGradient><radialGradient id="glow" cx="0.5" cy="0.5" r="0.5">'
         '<stop offset="0" stop-color="#34d399" stop-opacity="0.4"/><stop offset="1" stop-color="#34d399" '
         'stop-opacity="0"/></radialGradient></defs>',
         f'<rect width="{bw}" height="{bh}" fill="url(#sky)"/>']
    for i in range(34):                                   # rising bubbles
        x, y, s = (i * 137) % bw, 40 + (i * 71) % 240, 5 + (i % 3) * 5
        p.append(f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="#34d399" opacity="{0.1 + (i % 4) * 0.06:.2f}">'
                 f'<animate attributeName="y" values="{y};{y - 30};{y}" dur="{5 + i % 4}s" repeatCount="indefinite"/></rect>')
    p.append(f'<rect x="0" y="{ground}" width="{bw}" height="{bh - ground}" fill="#0f3d24"/>')
    for x in range(0, bw, 20):
        p.append(f'<rect x="{x}" y="{ground}" width="20" height="{(10 + (x * 7) % 22) if (x // 20) % 3 else 6}" fill="#1f7a45"/>')
    p.append(f'<rect x="0" y="{ground}" width="{bw}" height="5" fill="#4ade80"/>')
    p.append('<ellipse cx="640" cy="250" rx="280" ry="170" fill="url(#glow)"/>')
    p.append(f'<text x="640" y="68" text-anchor="middle" font-family="{mono}" font-size="58" font-weight="800" '
             'letter-spacing="12" fill="#a7f3d0">MOKUS</text>')
    p.append(f'<text x="640" y="102" text-anchor="middle" font-family="{mono}" font-size="17" letter-spacing="4" '
             'fill="#6ee7b7">&amp; THE MUTANT CRAB CREW FOR CLAUDE CODE</text>')
    for x0 in (60, 880):                                  # a back ledge for the rear tier
        p.append(f'<rect x="{x0}" y="{ground - 58}" width="340" height="58" fill="#0c3320"/>'
                 f'<rect x="{x0}" y="{ground - 58}" width="340" height="4" fill="#2f9e5c"/>')
    # Two tiers each side: two in the back, three in front, Mokus big in the middle.
    c = {k["id"]: k for k in CREW}
    tiers = [  # (ids, pixel size, x of first card, step, lift)
        (["periscope", "plotter"], 5, 110, 150, 58, False),
        (["quill", "snip"], 5, 110, 150, 58, True),
        (["clamp", "zapper", "prodder"], 6, 18, 150, 0, False),
        (["glaze", "bulwark", "pincer"], 6, 18, 150, 0, True),
    ]
    for ids, s, x0, step, lift, right in tiers:
        for j, cid in enumerate(ids):
            x = x0 + j * step
            if right:
                x = bw - x - CW * s
            p.append(rects(crab_pixels(c[cid], scene=False), s, x, ground - (OY + 5) * s - lift))
    big = 12
    p.append(rects(crab_pixels(CREW[0], scene=False), big, 640 - CW * big // 2, ground - (OY + 5) * big + big))
    p.append('</svg>\n')
    return "".join(p)


def main():
    out = os.path.join(ROOT, "assets", "crabs")
    os.makedirs(out, exist_ok=True)
    for c in CREW:
        with open(os.path.join(out, c["id"] + ".svg"), "w") as f:
            f.write(card_svg(c))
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
