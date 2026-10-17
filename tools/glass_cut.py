#!/usr/bin/env python3
"""Cut out a glass bottle painted on white with a flat magenta inside.
usage: glass_cut.py in.png out.png target_height
Writes the glass with its inside cleared to a faint tint, and prints JSON:
size, the inside as a polygon and the outline as a polygon, both in pixels
relative to the middle of the bottle's foot, and the mouth point."""
import sys, json
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
from skimage import measure
src, dst, th = sys.argv[1], sys.argv[2], int(sys.argv[3])
im = Image.open(src).convert('RGB'); a = np.asarray(im).astype(np.int16)
r, g, b = a[..., 0], a[..., 1], a[..., 2]
mx, mn = a.max(2), a.min(2)
white = (mn > 235) & ((mx - mn) < 14)
lab, n = ndimage.label(white)
h, w = white.shape
border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
bg = np.isin(lab, list(border))
mag = (r > 150) & (b > 150) & (g < 120) & ((r - g) > 70) & ((b - g) > 70)
mag = ndimage.binary_closing(mag, iterations=2)
lab2, n2 = ndimage.label(mag)
sizes = ndimage.sum(mag, lab2, range(1, n2 + 1))
inner = ndimage.binary_fill_holes(lab2 == (np.argmax(sizes) + 1))
body = ndimage.binary_fill_holes(~bg)
# the glass: opaque walls, a faint clear tint where the magenta was
alpha = body.astype(np.float32)
alpha = np.asarray(Image.fromarray((alpha * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.0))).astype(np.float32) / 255
inner_soft = np.asarray(Image.fromarray((ndimage.binary_dilation(inner, iterations=2) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5))).astype(np.float32) / 255
rgb = a.astype(np.float32)
tint = np.array([214, 232, 226], np.float32)
for c in range(3):
    rgb[..., c] = rgb[..., c] * (1 - inner_soft) + tint[c] * inner_soft
# a magenta fringe on the walls goes grey-green
fringe = (r - g > 40) & (b - g > 40) & ~inner
for c in range(3):
    rgb[..., c] = np.where(fringe, [150, 175, 168][c], rgb[..., c])
alpha = alpha * (1 - inner_soft * 0.82)
out = Image.fromarray(np.dstack([rgb.clip(0, 255).astype(np.uint8), (alpha * 255).clip(0, 255).astype(np.uint8)]), 'RGBA')
ys, xs = np.nonzero(body)
x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
out = out.crop((x0, y0, x1, y1))
k = th / out.height
out = out.resize((round(out.width * k), th), Image.LANCZOS)
out.save(dst)
foot = np.array([(x0 + x1) / 2.0, y1])
def poly(mask, tol):
    cs = measure.find_contours(mask.astype(float), 0.5)
    c = max(cs, key=len)
    c = measure.approximate_polygon(c, tolerance=tol)
    pts = [[round((p[1] - foot[0]) * k, 1), round((p[0] - foot[1]) * k, 1)] for p in c[:-1]]
    return pts
ins = poly(inner, 2.0)
outl = poly(body, 2.0)
iy, ix = np.nonzero(inner)
mouth_y = (iy.min() - foot[1]) * k
top_y = (y0 - foot[1]) * k
print(json.dumps({"size": out.size, "inside": ins, "outline": outl, "inside_top": round(mouth_y, 1), "top": round(top_y, 1), "inside_bottom": round((iy.max() - foot[1]) * k, 1)}))
