#!/usr/bin/env python3
"""Draw the optional 180px storefront tile from the same design as icon.svg.

Maintainer helper only; Pillow is not needed to build or install the plugin.
Usage: python scripts/make_icon.py
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
SIZE, S = 180, 8
N = SIZE * S
U = N / 36  # design units -> supersampled pixels


def layer():
    return Image.new("RGBA", (N, N), (0, 0, 0, 0))


def main():
    # Warm paper-to-blush backdrop with a soft radial light in the upper left.
    bg = Image.new("RGB", (N, N), "#f9d8e2")
    pix = bg.load()
    for y in range(N):
        for x in range(N):
            t = min(1.0, max(0.0, y / N))
            glow = max(0.0, 1.0 - (((x / N - 0.27) ** 2 + (y / N - 0.20) ** 2) ** 0.5) / 0.88)
            pix[x, y] = (
                int(250 + t * 0 + glow * 5),
                int(216 + t * 4 + glow * 25),
                int(226 + t * 6 + glow * 22),
            )

    tile = layer()
    d = ImageDraw.Draw(tile)
    box = lambda x0, y0, x1, y1: tuple(int(round(v * U)) for v in (x0, y0, x1, y1))
    rx = lambda v: int(round(v * U))
    # Blush backing sheet and wine album cover.
    d.rounded_rectangle(box(4.9, 5.2, 32.7, 32.0), radius=rx(6.0), fill="#e8a5ba")
    d.rounded_rectangle(box(5.3, 3.9, 31.0, 31.5), radius=rx(5.5), fill="#8e3154")
    # Cream inset and the little rose emblem.
    d.rounded_rectangle(box(8.7, 7.2, 27.4, 27.8), radius=rx(3.0), fill="#fff2e7")
    cx, cy = 18.0 * U, 17.6 * U
    for r, fill in [(6.2, "#c75d82")]:
        d.ellipse((cx - r * U, cy - r * U, cx + r * U, cy + r * U), fill=fill)
    # Hand-drawn rose spiral: two nested arcs with rounded ends.
    w = rx(1.5)
    for r, a0, a1 in [(4.9, 150, 435), (2.6, -25, 245)]:
        d.arc((cx - r * U, cy - r * U, cx + r * U, cy + r * U), a0, a1, fill="#ffe3e8", width=w)
    for r, a in [(4.95, 150), (2.65, -25)]:
        import math
        px = cx + r * U * math.cos(math.radians(a))
        py = cy + r * U * math.sin(math.radians(a))
        d.ellipse((px - w / 2, py - w / 2, px + w / 2, py + w / 2), fill="#ffe3e8")
    d.line((rx(12.9), rx(25.1), rx(22.7), rx(25.1)), fill="#ba7890", width=rx(1.1))

    tile = tile.rotate(7, resample=Image.Resampling.BICUBIC, center=(N / 2, N / 2))
    bg = bg.convert("RGBA")

    # Soft blush shadow under the tilted album.
    shadow = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    alpha = tile.getchannel("A").filter(ImageFilter.GaussianBlur(rx(1.2)))
    shadow.putalpha(alpha.point(lambda a: int(a * 0.25)))
    shadow = Image.composite(Image.new("RGBA", (N, N), "#8e3154"), shadow, shadow.getchannel("A").point(lambda a: int(a * 1.7)))
    bg.alpha_composite(shadow, (0, rx(1.0)))
    bg.alpha_composite(tile)

    # Cream-gold four point star and a tiny dot.
    d = ImageDraw.Draw(bg)
    sx, sy, a = 29.4 * U, 6.8 * U, 2.6 * U
    d.polygon([(sx, sy - a * 1.25), (sx + a * 0.28, sy - a * 0.28), (sx + a, sy), (sx + a * 0.28, sy + a * 0.28), (sx, sy + a), (sx - a * 0.28, sy + a * 0.28), (sx - a, sy), (sx - a * 0.28, sy - a * 0.28)], fill="#fff3dd")
    d.ellipse((5.7 * U, 29.3 * U, 8.0 * U, 31.6 * U), fill="#fff3dd")

    out = bg.convert("RGB").resize((SIZE, SIZE), Image.Resampling.LANCZOS)
    out.save(ROOT / "assets" / "icon-180.png", optimize=True)
    print("Wrote assets/icon-180.png (180 × 180)")


if __name__ == "__main__":
    main()
