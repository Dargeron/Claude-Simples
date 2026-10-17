#!/usr/bin/env python3
"""Remove a flat white background from a generated prop. usage: cutout.py in.png out.png target_width"""
import sys, json
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
src, dst, tw = sys.argv[1], sys.argv[2], int(sys.argv[3])
im = Image.open(src).convert('RGB'); a = np.asarray(im).astype(np.int16)
mx, mn = a.max(2), a.min(2)
white = (mn > 232) & ((mx - mn) < 18)
lab, n = ndimage.label(white)
h, w = white.shape
bg = np.zeros_like(white)
border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
sizes = ndimage.sum(white, lab, range(1, n + 1))
for i, s in enumerate(sizes, start=1):
    if i in border or s > 0.0025 * h * w:
        bg |= lab == i
alpha = (~bg).astype(np.uint8) * 255
alpha = np.asarray(Image.fromarray(alpha).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2)))
rgba = np.dstack([a.astype(np.uint8), alpha])
out = Image.fromarray(rgba, 'RGBA')
bbox = out.getbbox(); out = out.crop(bbox)
s = tw / out.width; out = out.resize((tw, round(out.height * s)), Image.LANCZOS)
out.save(dst)
A = np.asarray(out)[:, :, 3]
ys, xs = np.nonzero(A > 128)
i = xs.argmin()
meta = {'size': [out.width, out.height], 'leftmost': [int(xs[i]), int(ys[i])]}
print(json.dumps(meta))
