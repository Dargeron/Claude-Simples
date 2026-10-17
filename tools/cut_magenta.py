#!/usr/bin/env python3
"""Cut out a prop on white whose interior is flat magenta. usage: cut_magenta.py in out width"""
import sys, json
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
src, dst, tw = sys.argv[1], sys.argv[2], int(sys.argv[3])
im = Image.open(src).convert('RGB'); a = np.asarray(im).astype(np.int16)
r, g, b = a[..., 0], a[..., 1], a[..., 2]
mx, mn = a.max(2), a.min(2)
white = (mn > 232) & ((mx - mn) < 18)
lab, n = ndimage.label(white)
h, w = white.shape
bg = np.zeros_like(white)
border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
sizes = ndimage.sum(white, lab, range(1, n + 1))
for i, s in enumerate(sizes, start=1):
    if i in border or s > 0.0025 * h * w: bg |= lab == i
mag = (r > 150) & (b > 150) & (g < 110) & ((r - g) > 80) & ((b - g) > 80)
mag = ndimage.binary_closing(mag, iterations=2)
lab2, n2 = ndimage.label(mag)
sizes2 = ndimage.sum(mag, lab2, range(1, n2 + 1))
inner = ndimage.binary_fill_holes(lab2 == (np.argmax(sizes2) + 1))
ys, xs = np.nonzero(inner)
inner_g = ndimage.binary_dilation(inner, iterations=3)
alpha = (~bg).astype(np.uint8) * 255
alpha = np.asarray(Image.fromarray(alpha).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2))).copy()
ia = np.asarray(Image.fromarray((inner_g * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5))).astype(np.float32) / 255
alpha = (alpha.astype(np.float32) * (1 - ia)).astype(np.uint8)
rgb = a.astype(np.float32)
fringe = (r - g > 40) & (b - g > 40)
lum = 0.3 * r + 0.59 * g + 0.11 * b
for c in range(3): rgb[..., c] = np.where(fringe, lum * 0.5, rgb[..., c])
out = Image.fromarray(np.dstack([rgb.clip(0, 255).astype(np.uint8), alpha]), 'RGBA')
bbox = out.getbbox(); out = out.crop(bbox)
s = tw / out.width
out = out.resize((tw, round(out.height * s)), Image.LANCZOS)
out.save(dst)
x0, y0 = bbox[0], bbox[1]
print(json.dumps({'size': out.size, 'open_c': [((xs.min() + xs.max()) / 2 - x0) * s, ((ys.min() + ys.max()) / 2 - y0) * s], 'open_r': [(xs.max() - xs.min()) / 2 * s, (ys.max() - ys.min()) / 2 * s]}))
