"""Draw the Monster Street home-screen icon: Pom (the round pink one-eyed
monster from the page) on a sky-blue tile.

Usage: python make_icon.py <output dir>

Writes icon-192.png and icon-512.png.
"""
import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw

SS = 4  # draw big, then shrink, for smooth edges


def fuzz(cx, cy, r, n, d):
    """Points for a furry circle outline: n little tufts of depth d."""
    pts = []
    for i in range(n):
        a = i / n * math.tau
        b = (i + 0.62) / n * math.tau
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
        pts.append((cx + (r + d) * math.cos(b), cy + (r + d) * math.sin(b)))
    return pts


def draw(size):
    s = size * SS
    u = s / 100.0  # the icon is designed on a 100 x 100 grid
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    g = ImageDraw.Draw(img)

    def circle(cx, cy, r, fill):
        g.ellipse([(cx - r) * u, (cy - r) * u, (cx + r) * u, (cy + r) * u], fill=fill)

    def oval(cx, cy, rx, ry, fill):
        g.ellipse([(cx - rx) * u, (cy - ry) * u, (cx + rx) * u, (cy + ry) * u], fill=fill)

    # tile: sky over grass
    g.rounded_rectangle([0, 0, s - 1, s - 1], radius=18 * u, fill="#58b4f5")
    mask = Image.new("L", (s, s), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, s - 1, s - 1], radius=18 * u, fill=255)
    grass = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    ImageDraw.Draw(grass).ellipse([-20 * u, 78 * u, 120 * u, 130 * u], fill="#8bd450")
    img.paste(grass, (0, 0), Image.composite(grass.split()[3], Image.new("L", (s, s), 0), mask))

    # antennae
    for x0, x1 in ((42, 32), (58, 68)):
        g.line([x0 * u, 24 * u, x1 * u, 11 * u], fill="#c2267a", width=int(3 * u))
        circle(x1, 11, 4.5, "#ffd23f")
    # feet
    oval(38, 88, 10, 5.5, "#c2267a")
    oval(62, 88, 10, 5.5, "#c2267a")
    # furry body
    g.polygon([(x * u, y * u) for x, y in fuzz(50, 54, 31, 30, 5)], fill="#ff5fa8")
    circle(50, 54, 31, "#ff5fa8")
    # cheeks, eye, mouth
    circle(27, 62, 4.5, "#ff9cc8")
    circle(73, 62, 4.5, "#ff9cc8")
    circle(50, 46, 15, "#ffffff")
    circle(50, 47, 8, "#3a2a8c")
    circle(50, 47, 4.2, "#111111")
    circle(47, 44, 2.5, "#ffffff")
    g.pieslice([38 * u, 56 * u, 62 * u, 80 * u], 0, 180, fill="#8a1040")

    return img.resize((size, size), Image.LANCZOS)


def main():
    out = Path(sys.argv[1])
    for size in (192, 512):
        draw(size).save(out / f"icon-{size}.png")
        print("wrote", out / f"icon-{size}.png")


if __name__ == "__main__":
    main()
