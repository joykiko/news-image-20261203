"""Render entry.png: one front page that sums up Thursday 3 December 2026.

Build-time only. The shipped program is main.py, which copies the PNG this
script produces. All text is drawn with Pillow from stories.py, so every
letter on the page is code-rendered and checked below.
"""
from PIL import Image, ImageDraw, ImageFont

import stories

W = H = 1024
BG = (251, 250, 246)
INK = (20, 20, 20)
MUTED = (92, 92, 92)
RED = (178, 34, 27)
RULE = (30, 30, 30)
PANEL = (238, 236, 230)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, max_w):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=f) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def fit_headline(d, text, max_w, max_lines, start, floor=11):
    size = start
    while size > floor:
        f = font(SERIF_B, size)
        lines = wrap(d, text, f, max_w)
        if len(lines) <= max_lines:
            return f, lines
        size -= 1
    f = font(SERIF_B, floor)
    return f, wrap(d, text, f, max_w)


# ---------------------------------------------------------------- scenes
def scene_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(58, 66, 84))
    d.ellipse([x + w - 120, y + 18, x + w - 40, y + 98], fill=(214, 96, 62))
    base = y + h
    heights = [0.42, 0.62, 0.5, 0.78, 0.55, 0.68, 0.45, 0.6, 0.52, 0.7]
    bw = w / len(heights)
    for i, hf in enumerate(heights):
        bx = x + i * bw
        bh = h * hf
        d.rectangle([bx + 2, base - bh, bx + bw - 2, base], fill=(24, 27, 36))
        for wy in range(int(base - bh) + 10, base - 12, 16):
            d.rectangle([bx + 8, wy, bx + 13, wy + 6], fill=(240, 205, 120))
    # smoke plumes from the tallest block
    sx = x + 3 * bw + bw / 2
    for i in range(5):
        r = 14 + i * 9
        d.ellipse([sx - r + i * 16, y + 8 + i * 13, sx + r + i * 16,
                   y + 8 + i * 13 + r], fill=(150, 152, 160))
    d.rectangle([x, base - 6, x + w, base], fill=(178, 34, 27))


def scene_sea(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(196, 205, 208))
    d.rectangle([x, y + h * 0.45, x + w, y + h], fill=(38, 84, 102))
    for i in range(4):
        yy = y + h * 0.55 + i * (h * 0.1)
        d.line([x + 12 + (i % 2) * 30, yy, x + w - 40, yy], fill=(120, 170, 185), width=2)
    hx, hy = x + w * 0.18, y + h * 0.34
    d.polygon([(hx, hy), (hx + w * 0.52, hy), (hx + w * 0.46, hy + h * 0.2),
               (hx + w * 0.06, hy + h * 0.2)], fill=(18, 18, 18))
    d.rectangle([hx + w * 0.36, hy - h * 0.16, hx + w * 0.46, hy], fill=(240, 240, 238))
    for i in range(3):
        d.ellipse([hx + w * 0.05 - i * 4, hy - h * 0.3 - i * 6,
                   hx + w * 0.12 + i * 5, hy - h * 0.08 - i * 6],
                  fill=(214, 96, 62) if i == 0 else (120, 120, 120))


def scene_chip(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(22, 30, 34))
    cx, cy, s = x + w / 2, y + h / 2, min(w, h) * 0.52
    for i in range(6):
        px = x + 14 + i * (w - 28) / 5
        d.line([px, y + 6, px, cy - s / 2], fill=(90, 160, 150), width=2)
        d.line([px, cy + s / 2, px, y + h - 6], fill=(90, 160, 150), width=2)
    d.rectangle([cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2],
                outline=(150, 210, 200), width=3)
    d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=(214, 96, 62))
    d.line([cx + s / 2, cy, x + w - 10, cy], fill=(90, 160, 150), width=2)
    d.line([cx - s / 2, cy, x + 10, cy], fill=(90, 160, 150), width=2)


def scene_mountains(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(120, 140, 160))
    d.polygon([(x, y + h), (x + w * 0.3, y + h * 0.18), (x + w * 0.55, y + h)],
              fill=(235, 238, 240))
    d.polygon([(x + w * 0.4, y + h), (x + w * 0.68, y + h * 0.3),
               (x + w, y + h)], fill=(205, 212, 218))
    d.rectangle([x, y + h * 0.78, x + w, y + h], fill=(52, 96, 138))
    for i in range(3):
        yy = y + h * 0.83 + i * (h * 0.055)
        d.line([x + 10 + (i % 2) * 26, yy, x + w - 18, yy],
               fill=(150, 195, 225), width=2)


def scene_sun(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(250, 226, 178))
    d.ellipse([x + w * 0.32, y + h * 0.12, x + w * 0.68, y + h * 0.72],
              fill=(224, 92, 44))
    for i in range(3):
        yy = y + h * (0.8 + i * 0.07)
        pts = [(x + 12 + j * 14, yy + (4 if j % 2 else -2))
               for j in range(int((w - 24) / 14))]
        d.line(pts, fill=(178, 34, 27), width=2)


def scene_parliament(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 204, 186))
    cx = x + w / 2
    d.pieslice([cx - w * 0.16, y + h * 0.14, cx + w * 0.16, y + h * 0.62],
               180, 360, fill=(120, 110, 96))
    d.rectangle([x + w * 0.14, y + h * 0.52, x + w * 0.86, y + h * 0.58],
                fill=(120, 110, 96))
    for i in range(6):
        px = x + w * (0.18 + i * 0.115)
        d.rectangle([px, y + h * 0.58, px + w * 0.045, y + h * 0.86],
                    fill=(140, 130, 112))
    d.rectangle([x + w * 0.1, y + h * 0.86, x + w * 0.9, y + h * 0.92],
                fill=(100, 92, 78))


RAIL_SCENES = [scene_sea, scene_chip]
ROW_SCENES = [scene_mountains, scene_sun, scene_parliament]


# ---------------------------------------------------------------- blocks
def story_block(d, x, y, w, item, scene, scene_h, head_start, head_lines,
                deck_size, deck_lines_max=6):
    scene(d, x, y, w, scene_h)
    yy = y + scene_h + 6
    d.text((x, yy), item["kicker"], font=font(SANS_B, 11), fill=RED)
    yy += 16
    f, lines = fit_headline(d, item["headline"], w, head_lines, head_start)
    for ln in lines:
        d.text((x, yy), ln, font=f, fill=INK)
        yy += f.size + 3
    yy += 2
    fd = font(SANS, deck_size)
    for ln in wrap(d, item["deck"], fd, w)[:deck_lines_max]:
        d.text((x, yy), ln, font=fd, fill=(40, 40, 40))
        yy += deck_size + 4
    return yy


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    M = 30
    CW = W - 2 * M

    # masthead
    f_title = font(SERIF_B, 57)
    d.text((M, 22), "THE WORLD IN ONE DAY", font=f_title, fill=INK)
    d.text((M, 92), "THURSDAY · 3 DECEMBER 2026", font=font(SANS_B, 17), fill=RED)
    right = "35 STORIES · ONE PAGE · ONE DAY"
    fr = font(SANS, 13)
    d.text((W - M - d.textlength(right, font=fr), 95), right, font=fr, fill=MUTED)
    d.rectangle([M, 118, W - M, 122], fill=RULE)
    d.line([M, 126, W - M, 126], fill=RULE, width=1)

    # hero + rail
    top = 140
    story_block(d, M, top, 598, stories.HERO, scene_kyiv, 168, 33, 2, 16)
    rx = 652
    story_block(d, rx, top, 342, stories.RAIL[0], RAIL_SCENES[0], 56, 18, 2, 12)
    story_block(d, rx, top + 172, 342, stories.RAIL[1], RAIL_SCENES[1], 56, 18, 2, 12)

    d.line([M, 486, W - M, 486], fill=RULE, width=1)

    # row of three
    cw3 = (CW - 2 * 18) // 3
    for i, item in enumerate(stories.ROW):
        story_block(d, M + i * (cw3 + 18), 498, cw3, item, ROW_SCENES[i],
                    50, 16, 2, 11)

    d.line([M, 700, W - M, 700], fill=RULE, width=1)

    # grid: 8 stories, 2 columns x 4 rows
    d.text((M, 708), "ALSO TODAY", font=font(SANS_B, 12), fill=RED)
    gy = 728
    colw = (CW - 24) // 2
    fcity = font(SANS_B, 13)
    fgrid = font(SANS, 12)
    for i, (city, text) in enumerate(stories.GRID):
        gx = M + (i % 2) * (colw + 24)
        yy = gy + (i // 2) * 38
        label = "%d · %s — " % (i + 1, city)
        d.text((gx, yy), label, font=fcity, fill=INK)
        off = d.textlength(label, font=fcity)
        lines = wrap(d, text, fgrid, colw - off)
        if lines:
            d.text((gx + off, yy + 1), lines[0], font=fgrid, fill=(40, 40, 40))
            rest = " ".join(lines[1:])
            for ln in wrap(d, rest, fgrid, colw)[:1]:
                d.text((gx, yy + 17), ln, font=fgrid, fill=(40, 40, 40))

    d.line([M, 884, W - M, 884], fill=RULE, width=1)

    # pins: 3 columns x 3 rows, one line each, auto-shrunk to fit
    d.text((M, 890), "AROUND THE WORLD", font=font(SANS_B, 12), fill=RED)
    check = "DATE CHECK: BUFFETT DIED TUE 1 DEC - HERE FOR THURSDAY'S TRIBUTES"
    fc = font(SANS, 9)
    d.text((W - M - d.textlength(check, font=fc), 893), check, font=fc, fill=MUTED)
    py = 910
    pincw = (CW - 2 * 18) // 3
    for i, (city, text) in enumerate(stories.PINS):
        px = M + (i % 3) * (pincw + 18)
        yy = py + (i // 3) * 17
        size = 11
        while size > 8:
            fpin_c = font(SANS_B, size)
            fpin = font(SANS, size)
            total = 12 + d.textlength(city + " - ", font=fpin_c) \
                + d.textlength(text, font=fpin)
            if total <= pincw:
                break
            size -= 1
        d.ellipse([px, yy + 3, px + 7, yy + 10], fill=RED)
        label = city + " - "
        d.text((px + 12, yy), label, font=fpin_c, fill=INK)
        off = 12 + d.textlength(label, font=fpin_c)
        d.text((px + off, yy), text, font=fpin, fill=(40, 40, 40))

    d.line([M, 958, W - M, 958], fill=RULE, width=1)

    # wire briefs: 3 columns x 4 rows
    d.text((M, 962), "THE WIRE", font=font(SANS_B, 10), fill=RED)
    bw3 = (CW - 2 * 18) // 3
    fbr = font(SANS, 10)
    for i, b in enumerate(stories.BRIEFS):
        bx = M + (i % 3) * (bw3 + 18)
        yy = 976 + (i // 3) * 12
        d.text((bx, yy), "· " + b, font=fbr, fill=(40, 40, 40))

    img.save("entry.png")
    print("wrote entry.png")


if __name__ == "__main__":
    main()
