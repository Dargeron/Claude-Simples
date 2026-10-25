#!/usr/bin/env python3
"""Colour-scheme test for the Simples 3D art direction: the Workshop printed
in the linocut inks of house concept 7, with only plants and potions in full
colour. Needs the toon, lines, living and warm passes of workshop_scene.py.

  python3 tools/blender/colour_test_post.py <passes_dir> <out_dir>

Writes three options:
  A_two_inks_on_paper.png   indigo + amber inks, cream paper shows through
  B_one_ink_on_paper.png    strictly two colours: indigo ink and cream paper
  C_two_inks_no_paper.png   strictly two colours: indigo and amber, no paper
"""
import os, sys
import numpy as np
from PIL import Image
from scipy import ndimage

SRC, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
RNG = np.random.default_rng(5)

PAPER = np.array([241, 234, 217], np.float32) / 255
INDIGO = np.array([30, 36, 72], np.float32) / 255
AMBER = np.array([236, 150, 52], np.float32) / 255


def load(name):
	return np.asarray(Image.open(os.path.join(SRC, "pass_%s.png" % name)).convert("RGB"), dtype=np.float32) / 255.0


def lum(a):
	return a[..., 0] * 0.299 + a[..., 1] * 0.587 + a[..., 2] * 0.114


def noise(shape, sigma):
	n = ndimage.gaussian_filter(RNG.standard_normal(shape).astype(np.float32), sigma)
	return (n - n.min()) / (n.max() - n.min() + 1e-6)


toon, lines, living, warm = load("toon"), load("lines"), load("living"), load("warm")
H, W = toon.shape[:2]
yy, xx = np.mgrid[0:H, 0:W]
tone = lum(toon)
alive = np.clip(lum(living), 0, 1)
alive = ndimage.gaussian_filter(alive, 0.6)[..., None]
outline = np.clip((1.0 - lum(lines)) * 1.4, 0, 1)
fire = lum(warm)
grain = noise((H, W), 1.0) * 0.6 + noise((H, W), 6) * 0.4

# hatching: diagonal lines that thicken as the surface darkens, as cut by a gouge
sp = 6.0
wave = 1.8 * np.sin(yy / 41.0) + 1.2 * np.sin(xx / 57.0)
hatch = np.abs(((xx + yy + wave) % sp) / sp - 0.5) * 2.0
jit = (noise((H, W), 2.0) - 0.5) * 0.25
dark = np.clip(1.0 - tone + jit, 0, 1)
solid = dark > 0.78
hatched = (hatch < (dark - 0.36) * 2.0) & (dark > 0.4)
ink = solid | hatched | (outline > 0.45)
ink = ndimage.binary_opening(ink, iterations=1) | (outline > 0.45)
# a little texture in the solid ink, as a hand-inked block leaves
speck = (noise((H, W), 0.7) > 0.86) & solid & (outline < 0.3)
ink = ink & ~speck

# firelight: where the hearth's light falls strongly, and on the flames
lit = (fire > 0.42) & ~solid
lit = ndimage.binary_closing(lit, iterations=2)


def shift(mask, ox, oy):
	return np.roll(np.roll(mask, oy, axis=0), ox, axis=1)


def compose(paper_col, warm_col, use_warm):
	img = np.empty((H, W, 3), np.float32)
	img[:] = paper_col
	img *= (0.96 + 0.04 * grain)[..., None]
	if use_warm:
		# the amber block printed slightly out of register
		m = shift(lit, 2, 1)
		img[m] = warm_col * (0.95 + 0.05 * grain[m])[..., None]
	img[ink] = INDIGO
	# plants and potions keep their own colours, still outlined in ink
	col = toon * (1.0 - 0.85 * outline[..., None]) + INDIGO * 0.85 * outline[..., None]
	img = img * (1.0 - alive) + col * alive
	return img


def save(a, name):
	Image.fromarray((np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8)).save(os.path.join(OUT, name), optimize=True)


save(compose(PAPER, AMBER, True), "A_two_inks_on_paper.png")
save(compose(PAPER, PAPER, False), "B_one_ink_on_paper.png")
save(compose(AMBER, AMBER, False), "C_two_inks_no_paper.png")
print("wrote", sorted(os.listdir(OUT)))
