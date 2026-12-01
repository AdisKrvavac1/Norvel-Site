"""Norvel post images in the fractal-glass style.

For every post in data.POSTS (or the slugs passed on the command line) this writes:
  public/assets/img/posts/<slug>.jpg           1600x900  blog thumbnail / cover
  public/assets/img/posts/<slug>-og.jpg        1200x630  link preview (og:image)
  public/assets/img/posts/<slug>-linkedin.jpg  1080x1350 LinkedIn / Instagram image post

Each post gets its own two-colour palette (same mapping as the page headers).
Run locally (needs numpy + Pillow + rsvg-convert):  python3 build/post_images.py [slug ...]
The images are committed, so the Render build does not need these tools.
"""
import os
import subprocess
import sys
import textwrap
import zlib

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(HERE, "..", "public")
OUT = os.path.join(PUB, "assets/img/posts")
sys.path.insert(0, HERE)
from data import POSTS  # noqa: E402

FONT_DIRS = ["/usr/share/fonts/opentype/inter", "/usr/share/fonts/truetype/inter", os.path.join(HERE, "fonts")]
CYCLE = [("#9a7cff", "#7fd4ff"), ("#ffb347", "#ff5fa2"), ("#3fe0b0", "#c8f03c"), ("#5ab8ff", "#a98bff"), ("#ff6fae", "#ffb347"), ("#c8f03c", "#7fd4ff")]
INK = np.array([5, 8, 13]) / 255
LIME = (200, 240, 60)


def font(weight, size):
    names = {"bold": "InterDisplay-SemiBold.otf", "medium": "InterDisplay-Medium.otf", "regular": "InterDisplay-Regular.otf"}
    for d in FONT_DIRS:
        f = os.path.join(d, names[weight])
        if os.path.exists(f):
            return ImageFont.truetype(f, size)
    return ImageFont.load_default(size)


def hexrgb(h):
    return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)]) / 255


def palette(a, b, n=2048):
    A, B, W = hexrgb(a), hexrgb(b), np.ones(3)
    P = [0, .12, .22, .3, .37, .44, .54, .62, .7, .77, .84, .92, 1]
    C = np.array([INK, INK + (A - INK) * .18, INK + (A - INK) * .5, A, A + (W - A) * .62, INK + (A - INK) * .3, INK,
                  INK + (B - INK) * .22, INK + (B - INK) * .6, B, B + (W - B) * .66, INK + (B - INK) * .3, INK])
    x = np.linspace(0, 1, n, endpoint=False)
    return np.stack([np.interp(x, P, C[:, c]) for c in range(3)], -1)


def glass(W, H, a, b, seed, light=(.78, .3), strip=None):
    """Reeded-glass refraction over a flowing two-colour gradient (same maths as the site shader)."""
    m = min(W, H)
    S = strip or 46 * m / 900
    X, Y = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32))
    idx = np.floor(X / S)
    f = (X - idx * S) / S
    U = (idx + .5 + (f - .5) * .5) * S / W
    V = (Y - f * S * 1.75) / H
    sh = .80 + .32 * f ** 1.6 - .18 * np.exp(-(f / .06) ** 2) + .10 * np.exp(-((f - .93) / .04) ** 2)
    p = (seed % 1000) / 1000 * 2 * np.pi
    wu = U + .06 * np.sin(1.8 * V * np.pi + p) + .03 * np.sin(5.1 * U + 3.2 * V - 2 * p)
    wv = V + .04 * np.cos(2.4 * U * np.pi - p)
    s = .62 * wu * (W / H) ** .3 - .52 * wv + .09 * np.sin(2.6 * wv + 1.7 * wu + p) + .62 + (seed % 97) / 97
    lut = palette(a, b)
    col = lut[(np.mod(s, 1) * len(lut)).astype(int)]
    A = W / H
    lx, ly = light
    glow = np.exp(-(((X / W - lx) * A) ** 2 + (Y / H - ly) ** 2) / .75 ** 2)
    col = col * (sh * (.16 + .84 * np.minimum(1, 1.25 * glow)))[..., None]
    col += np.random.default_rng(seed).normal(0, .012, (H, W, 1))
    return Image.fromarray((np.clip(col, 0, 1) * 255).astype(np.uint8)).convert("RGBA")


def logo(width):
    svg = os.path.join(PUB, "assets/img/norvel-logo-fog.svg")
    tmp = "/tmp/norvel-logo-post.png"
    subprocess.run(["rsvg-convert", "-w", str(width), svg, "-o", tmp], check=True)
    return Image.open(tmp).convert("RGBA")


def rounded(size, r, fill, outline=None, width=1):
    im = Image.new("RGBA", size, (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle([0, 0, size[0] - 1, size[1] - 1], r, fill=fill, outline=outline, width=width)
    return im


def glass_panel(bg, box, r):
    """Frosted dark glass: blur what is behind the panel, tint it, add a light rim."""
    x0, y0, x1, y1 = box
    crop = bg.crop(box).filter(ImageFilter.GaussianBlur(28))
    tint = Image.new("RGBA", crop.size, (12, 16, 22, 165))
    crop = Image.alpha_composite(crop, tint)
    mask = rounded(crop.size, r, (255, 255, 255, 255)).split()[3]
    bg.paste(crop, (x0, y0), mask)
    bg.alpha_composite(rounded(crop.size, r, None, (255, 255, 255, 46), 2), (x0, y0))


def wrap_lines(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    return lines


def chip(draw, xy, text, fnt, fill=(255, 255, 255, 30), color=(255, 255, 255, 220), pad=(18, 10)):
    w = draw.textlength(text, font=fnt)
    x, y = xy
    h = fnt.size + pad[1] * 2
    draw.rounded_rectangle([x, y, x + w + pad[0] * 2, y + h], h // 2, fill=fill)
    draw.text((x + pad[0], y + pad[1] - fnt.size * .12), text, font=fnt, fill=color)
    return x + w + pad[0] * 2


def compose(q, W, H, layout):
    seed = zlib.crc32(q["slug"].encode())
    order = len(POSTS) - 1 - POSTS.index(q)  # chronological position: stable as new posts are added
    a, b = CYCLE[order % len(CYCLE)]
    k = min(W, H) / 900
    light = (.85, .25) if layout != "tall" else (.75, .2)
    im = glass(W, H, a, b, seed, light=light)
    # darken the side the copy sits on
    X = np.linspace(0, 1, W)[None, :, None] if layout != "tall" else np.linspace(0, 1, H)[:, None, None]
    shade = (0.35 + 0.65 * np.clip((X - .05) / .75, 0, 1)) if layout != "tall" else (0.4 + 0.6 * np.clip(1 - (X - .35) / .6, 0, 1))
    arr = np.asarray(im).astype(np.float32)
    arr[..., :3] *= shade if layout != "tall" else shade
    im = Image.fromarray(arr.clip(0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    m = int(64 * k)
    lg = logo(int(230 * k))
    im.alpha_composite(lg, (m, m))
    # glass panel with the post info
    if layout == "tall":
        box = (m, int(H * .44), W - m, H - m)
    else:
        box = (m, int(H * .34), int(W * .66), H - m)
    glass_panel(im, box, int(28 * k))
    d = ImageDraw.Draw(im)
    x, y = box[0] + int(44 * k), box[1] + int(42 * k)
    cf = font("medium", int(24 * k))
    nx = chip(d, (x, y), q["category"], cf, fill=(200, 240, 60, 255), color=(11, 14, 19, 255))
    d.text((nx + int(18 * k), y + int(10 * k)), q["read"], font=cf, fill=(255, 255, 255, 170))
    tf = font("bold", int((64 if layout != "tall" else 70) * k))
    max_w = box[2] - box[0] - int(88 * k)
    lines = wrap_lines(d, q["title"], tf, max_w)
    ty = y + int(84 * k)
    lh = int(tf.size * 1.08)
    avail = box[3] - ty - int(110 * k)
    while len(lines) * lh > avail and tf.size > 30:
        tf = font("bold", tf.size - 4)
        lh = int(tf.size * 1.08)
        lines = wrap_lines(d, q["title"], tf, max_w)
    for i, ln in enumerate(lines):
        d.text((x, ty + i * lh), ln, font=tf, fill=(255, 255, 255, 255))
    ff = font("medium", int(24 * k))
    d.text((x, box[3] - int(64 * k)), "norvelstudio.com/insights", font=ff, fill=(255, 255, 255, 150))
    # lime accent dot
    r = int(9 * k)
    cx, cy = box[2] - int(52 * k), box[3] - int(52 * k)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=LIME + (255,))
    return im.convert("RGB")


def main(slugs):
    os.makedirs(OUT, exist_ok=True)
    for q in POSTS:
        if slugs and q["slug"] not in slugs:
            continue
        for suffix, (W, H, layout) in {"": (1600, 900, "wide"), "-og": (1200, 630, "wide"), "-linkedin": (1080, 1350, "tall")}.items():
            path = os.path.join(OUT, f"{q['slug']}{suffix}.jpg")
            compose(q, W, H, layout).save(path, quality=86, optimize=True, progressive=True)
            print("wrote", os.path.relpath(path, PUB))


if __name__ == "__main__":
    main(sys.argv[1:])
