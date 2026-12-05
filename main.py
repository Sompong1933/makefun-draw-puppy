#!/usr/bin/env python3
"""Draw the Cutest Puppy — make.fun bounty u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8.

A Python + PIL program that draws ONE cute puppy portrait, entirely with code
(shapes, gradients, procedural drawing), and writes it to /output/entry.png.

Design: a big-eyed golden puppy face, front-on, filling the frame — floppy
ears, huge glossy eyes, pink nose, happy tongue, blush cheeks — on a warm
peach background with soft bokeh and floating hearts. Drawn at 2x resolution
and downscaled for smooth anti-aliased edges.
"""

import math
import os
import random

from PIL import Image, ImageDraw, ImageFilter

S = 2  # supersampling factor
W = H = 1024 * S

# Palette
CREAM = (255, 244, 230)
PEACH_TOP = (255, 226, 196)
PEACH_BOT = (255, 205, 178)
FUR = (232, 176, 106)          # golden tan
FUR_DARK = (198, 138, 74)      # darker ear fur
FUR_LIGHT = (246, 205, 146)    # light muzzle / chest
BROWN = (94, 58, 38)           # eyes / nose outline
DARK = (58, 38, 28)
PINK = (244, 150, 160)         # nose / tongue / blush
PINK_SOFT = (250, 185, 190)
WHITE = (255, 255, 255)
BOW = (235, 92, 102)

random.seed(7)


def vgrad(size, top, bottom):
    """Vertical linear gradient."""
    base = Image.new("RGB", (1, size[1]))
    for y in range(size[1]):
        t = y / max(1, size[1] - 1)
        base.putpixel((0, y), tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3)))
    return base.resize(size)


def heart(draw, cx, cy, r, fill):
    """A small heart centred at (cx, cy) with radius r."""
    draw.ellipse([cx - r * 0.55, cy - r * 0.75, cx - r * 0.02, cy - r * 0.05], fill=fill)
    draw.ellipse([cx + r * 0.02, cy - r * 0.75, cx + r * 0.55, cy - r * 0.05], fill=fill)
    draw.polygon([(cx - r * 0.58, cy - r * 0.28), (cx + r * 0.58, cy - r * 0.28),
                  (cx, cy + r * 0.72)], fill=fill)


def rotated_ellipse_layer(size, box, fill, angle, cx, cy):
    """An ellipse on its own layer, rotated about (cx, cy) of the canvas."""
    layer = Image.new("RGBA", size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse(box, fill=fill + (255,))
    layer = layer.rotate(angle, center=(cx, cy), resample=Image.BICUBIC)
    return layer


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.png")

    img = vgrad((W, H), PEACH_TOP, PEACH_BOT).convert("RGBA")

    # --- soft bokeh dots -------------------------------------------------
    bokeh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bd = ImageDraw.Draw(bokeh)
    for _ in range(26):
        x = random.randint(60, W - 60)
        y = random.randint(60, H - 60)
        r = random.randint(18, 70)
        alpha = random.randint(18, 55)
        bd.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, alpha))
    bokeh = bokeh.filter(ImageFilter.GaussianBlur(14))
    img.alpha_composite(bokeh)

    d = ImageDraw.Draw(img)

    # --- floating hearts --------------------------------------------------
    hearts = [(150, 300, 46), (1890, 260, 40), (1900, 1650, 52), (130, 1700, 44),
              (330, 1180, 30), (1740, 1050, 30)]
    for x, y, r in hearts:
        heart(d, x, y, r, PINK_SOFT + (150,))

    # --- ears (floppy, behind the head) ----------------------------------
    # left ear: long droopy ellipse, rotated outward
    img.alpha_composite(rotated_ellipse_layer(
        (W, H), [330, 620, 700, 1560], FUR_DARK, -18, 520, 1000))
    img.alpha_composite(rotated_ellipse_layer(
        (W, H), [1348, 620, 1718, 1560], FUR_DARK, 18, 1530, 1000))
    # inner ear shading
    img.alpha_composite(rotated_ellipse_layer(
        (W, H), [400, 760, 640, 1420], (170, 112, 62), -18, 520, 1000))
    img.alpha_composite(rotated_ellipse_layer(
        (W, H), [1408, 760, 1648, 1420], (170, 112, 62), 18, 1530, 1000))
    d = ImageDraw.Draw(img)

    # --- head -------------------------------------------------------------
    d.ellipse([470, 560, 1578, 1640], fill=FUR + (255,))
    # forehead tuft: three soft spikes, same fur colour
    d.polygon([(955, 590), (1000, 490), (1045, 590)], fill=FUR + (255,))
    d.polygon([(1040, 588), (1100, 500), (1140, 595)], fill=FUR + (255,))
    d.polygon([(890, 595), (925, 515), (965, 595)], fill=FUR + (255,))

    # --- muzzle + chin ----------------------------------------------------
    d.ellipse([760, 1230, 1288, 1620], fill=FUR_LIGHT + (255,))
    d.ellipse([880, 1420, 1168, 1620], fill=(252, 224, 180, 255))  # chin patch

    # --- eyes: huge, glossy ----------------------------------------------
    for cx in (800, 1248):
        cy = 1030
        d.ellipse([cx - 132, cy - 142, cx + 132, cy + 142], fill=DARK + (255,))
        # big sparkle
        d.ellipse([cx - 78, cy - 108, cx + 6, cy - 24], fill=WHITE + (255,))
        # tiny second sparkle
        d.ellipse([cx + 42, cy + 52, cx + 92, cy + 102], fill=(255, 255, 255, 200))
    # eyebrows: soft curved strokes above the eyes
    d.arc([660, 800, 940, 960], start=200, end=340, fill=BROWN + (255,), width=16)
    d.arc([1108, 800, 1388, 960], start=200, end=340, fill=BROWN + (255,), width=16)

    # --- nose -------------------------------------------------------------
    d.polygon([(930, 1300), (1118, 1300), (1024, 1410)], fill=(122, 62, 52, 255))
    d.rounded_rectangle([930, 1288, 1118, 1360], radius=38, fill=(122, 62, 52, 255))
    d.ellipse([958, 1300, 1006, 1332], fill=(255, 255, 255, 170))  # nose shine

    # --- mouth + tongue ---------------------------------------------------
    d.arc([930, 1380, 1024, 1520], start=0, end=180, fill=BROWN + (255,), width=14)
    d.arc([1024, 1380, 1118, 1520], start=0, end=180, fill=BROWN + (255,), width=14)
    # tongue peeking out, happy open mouth
    d.rounded_rectangle([968, 1470, 1080, 1640], radius=56, fill=PINK + (255,))
    d.line([1024, 1500, 1024, 1620], fill=(214, 110, 122, 255), width=8)

    # --- blush ------------------------------------------------------------
    blush = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bd = ImageDraw.Draw(blush)
    bd.ellipse([560, 1240, 760, 1340], fill=(244, 140, 150, 110))
    bd.ellipse([1288, 1240, 1488, 1340], fill=(244, 140, 150, 110))
    blush = blush.filter(ImageFilter.GaussianBlur(18))
    img.alpha_composite(blush)

    # --- little bow sitting on the right ear --------------------------------
    d = ImageDraw.Draw(img)
    bx, by = 1620, 900
    d.polygon([(bx, by), (bx + 110, by - 62), (bx + 110, by + 62)], fill=BOW + (255,))
    d.polygon([(bx, by), (bx - 110, by - 62), (bx - 110, by + 62)], fill=BOW + (255,))
    d.ellipse([bx - 34, by - 34, bx + 34, by + 34], fill=(205, 62, 74, 255))

    # --- paws tucked under the chin -----------------------------------------
    d.ellipse([560, 1560, 940, 1760], fill=FUR_LIGHT + (255,))
    d.ellipse([1108, 1560, 1488, 1760], fill=FUR_LIGHT + (255,))
    for cx in (700, 1348):
        for dx in (-46, 0, 46):
            d.line([cx + dx, 1620, cx + dx, 1680], fill=(214, 168, 118, 255), width=10)

    # --- soft vignette ----------------------------------------------------
    vig = Image.new("L", (W, H), 0)
    vd = ImageDraw.Draw(vig)
    vd.ellipse([-220, -220, W + 220, H + 220], fill=255)
    vig = vig.filter(ImageFilter.GaussianBlur(220))
    dark = Image.new("RGBA", (W, H), (120, 60, 30, 255))
    img = Image.composite(img, Image.alpha_composite(img, dark),
                          vig.point(lambda p: 255 - int(p * 0.28)))

    # downscale to final size and save
    img = img.convert("RGB").resize((1024, 1024), Image.LANCZOS)
    os.makedirs(out_dir, exist_ok=True)
    img.save(out_path, "PNG", optimize=True)

    size = os.path.getsize(out_path)
    print(f"Wrote {out_path}: 1024x1024 PNG, {size} bytes")
    assert size <= 1_048_576, "PNG over the 1 MiB gate!"
    print("Gate OK: PNG, 1024x1024, under 1 MiB.")


if __name__ == "__main__":
    main()
