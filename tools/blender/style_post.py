#!/usr/bin/env python3
"""Puts the five style concepts together from the passes rendered by
workshop_scene.py (pass_<name>.png in one folder).

  python3 tools/blender/style_post.py <passes_dir> <out_dir>

Writes 1_diorama.png, 2_cel.png, 3_watercolour.png, 4_woodcut.png and
5_pixel.png.
"""
import os, sys
import numpy as np
from PIL import Image
from scipy import ndimage

SRC, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
RNG = np.random.default_rng(3)


def load(name):
	return np.asarray(Image.open(os.path.join(SRC, "pass_%s.png" % name)).convert("RGB"), dtype=np.float32) / 255.0


def save(a, name):
	Image.fromarray((np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8)).save(os.path.join(OUT, name), optimize=True)


def hexc(h):
	return np.array([int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4)], dtype=np.float32)


def fbm(shape, scales, weights):
	"""Soft value noise in 0..1, summed over a few blur scales."""
	acc = np.zeros(shape, np.float32)
	for s, w in zip(scales, weights):
		acc += w * ndimage.gaussian_filter(RNG.standard_normal(shape).astype(np.float32), s)
	acc -= acc.min()
	return acc / (acc.max() + 1e-6)


def lum(a):
	return a[..., 0] * 0.299 + a[..., 1] * 0.587 + a[..., 2] * 0.114


def ink_of(lines):
	"""Line passes are black on white: return ink coverage 0..1."""
	return np.clip(1.0 - lum(lines), 0.0, 1.0)


toon, soft, lines, wobble = load("toon"), load("soft"), load("lines"), load("wobble")
H, W = toon.shape[:2]
paper_grain = fbm((H, W), (0.8, 3, 12, 40), (0.25, 0.35, 0.25, 0.15))

# 1. diorama: the Cycles render as it is, with a soft vignette
dio = load("diorama")
yy, xx = np.mgrid[0:H, 0:W]
vig = 1.0 - 0.22 * (((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) ** 1.4
save(dio * vig[..., None], "1_diorama.png")

# 2. cel: flat tones and clean dark outlines
ink = hexc("2b2118")
k = ink_of(lines)[..., None]
save(toon * (1 - k) + ink * k, "2_cel.png")

# 3. ink and watercolour: washes that pool at their edges on rough paper
paper = hexc("f3ecdc") * (0.94 + 0.06 * paper_grain[..., None])
wash = soft.copy()
# wobble the wash a little off the lines, as a brush would
dx = (fbm((H, W), (6, 20), (0.6, 0.4)) - 0.5) * 12
dy = (fbm((H, W), (6, 20), (0.6, 0.4)) - 0.5) * 12
for c in range(3):
	wash[..., c] = ndimage.map_coordinates(wash[..., c], [yy + dy, xx + dx], order=1, mode="nearest")
wash = ndimage.gaussian_filter(wash, (1.2, 1.2, 0))
# pigment pools at the edge of each wash
blur = ndimage.gaussian_filter(wash, (5, 5, 0))
edge = np.clip(np.abs(wash - blur).sum(axis=2) * 3.5, 0, 1)[..., None]
# pale washes over the paper: thin the colour, blot it unevenly, then
# darken the edges and granulate
blot = (0.78 + 0.3 * fbm((H, W), (25, 70), (0.6, 0.4)))[..., None]
pig = 1.0 - np.clip((1.0 - wash) * 0.85 * blot, 0, 1)
pig = pig * (1.0 - 0.42 * edge)
gran = fbm((H, W), (0.7, 2), (0.6, 0.4))[..., None]
pig = pig * (1.0 - 0.22 * (1.0 - lum(wash))[..., None] * gran)
wc = pig * paper
sepia = hexc("4a3322")
# lines lighter and broken, as a dip pen that runs dry
breaks = np.clip((fbm((H, W), (8, 30), (0.5, 0.5)) - 0.3) * 3.0, 0, 1)
kl = (ink_of(wobble) * 0.62 * breaks)[..., None]
kl = ndimage.gaussian_filter(kl, (0.5, 0.5, 0))
save(wc * (1 - kl) + sepia * kl, "3_watercolour.png")

# 4. woodcut herbal: two inks only, cream paper and engraved hatching
paper2 = hexc("ebe1c8")
ink2 = hexc("2a1c14")
tone = lum(toon)
tone = np.clip((tone - 0.05) / 0.6, 0, 1)
sp = 7.0
# hatching that follows a gentle wave, as a graver does
wave = 2.5 * np.sin(yy / 37.0) + 1.5 * np.sin(xx / 53.0)
h1 = np.abs(((xx + yy + wave) % sp) / sp - 0.5) * 2.0          # 0 on the line, 1 between
h2 = np.abs(((xx - yy - wave) % sp) / sp - 0.5) * 2.0
jit = (fbm((H, W), (1.5, 6), (0.5, 0.5)) - 0.5) * 0.18
dark = 1.0 - tone + jit
mask = (h1 < dark * 0.8) & (dark > 0.32)
mask |= (h2 < (dark - 0.55) * 1.3) & (dark > 0.62)
mask |= dark > 0.93
kw = ink_of(wobble)
mask = mask.astype(np.float32)
mask = np.maximum(mask, np.clip(kw * 1.6, 0, 1))
mask = ndimage.gaussian_filter(mask, 0.6)
mask = np.clip((mask - 0.35) * 3.0, 0, 1)
pw = paper2 * (0.95 + 0.05 * paper_grain[..., None])
save(pw * (1 - mask[..., None]) + ink2 * mask[..., None], "4_woodcut.png")

# 5. hi-res pixel art: the cel tones cut to a small palette on a 4x grid
f = 4
h, w = H // f, W // f
img = Image.fromarray((toon * 255).astype(np.uint8))
NC = 64
q = img.quantize(colors=NC, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE)
pal = np.array(q.getpalette()[:NC * 3], dtype=np.float32).reshape(-1, 3) / 255.0
idx = np.asarray(q)[:h * f, :w * f].reshape(h, f, w, f).transpose(0, 2, 1, 3).reshape(h, w, f * f)
# the commonest colour in each block keeps shapes crisp
small = np.zeros((h, w), np.int32)
for i in range(NC):
	cnt = (idx == i).sum(axis=2)
	if i == 0:
		best = cnt
	else:
		take = cnt > best
		small[take] = i
		best = np.maximum(best, cnt)
px = pal[small]
cover = ink_of(lines)[:h * f, :w * f].reshape(h, f, w, f).mean(axis=(1, 3))
outline = cover > 0.2
px[outline] = px[outline] * 0.35 + hexc("231a14") * 0.65
big = np.repeat(np.repeat(px, f, axis=0), f, axis=1)
save(big, "5_pixel.png")
print("wrote", sorted(os.listdir(OUT)))
