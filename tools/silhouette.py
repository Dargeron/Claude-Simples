#!/usr/bin/env python3
"""Key a black ink silhouette off a light background. usage: silhouette.py in out height"""
import sys
import numpy as np
from PIL import Image
src, dst, th = sys.argv[1], sys.argv[2], int(sys.argv[3])
im = Image.open(src).convert('L')
a = np.asarray(im).astype(np.float32)
alpha = np.clip((175.0 - a) / 90.0, 0, 1)
out = np.zeros((a.shape[0], a.shape[1], 4), np.uint8)
out[..., :3] = 20
out[..., 3] = (alpha * 255).astype(np.uint8)
o = Image.fromarray(out, 'RGBA')
o = o.crop(o.getbbox())
k = th / o.height
o = o.resize((round(o.width * k), th), Image.LANCZOS)
o.save(dst)
print(dst, o.size)
