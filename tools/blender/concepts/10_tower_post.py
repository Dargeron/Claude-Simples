"""Ink the raw tower render into a noir comic panel.

	python3 tools/blender/concepts/10_tower_post.py raw.png out.png

Luminance becomes solid black, paper white, or (for the mid tones) diagonal
hatching; outlines are drawn from the object-index, depth and normal
passes, black on the light areas and cut in white across the solid blacks. Pixels that are strongly red
in the render (only the potions, the brew and the stained glass are red
there) stay red, in one blood red with a white-hot core, and throw a faint
red glow into the black around them.
"""
import sys, glob, os
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

src, dst = sys.argv[1], sys.argv[2]
HI = float(sys.argv[3]) if len(sys.argv) > 3 else 0.48
MID = float(sys.argv[4]) if len(sys.argv) > 4 else 0.24
DEPTH_T = 0.9       # log-depth jump (Sobel units) that counts as an outline
NORMAL_T = 1.4      # summed normal gradient that counts as a crease

im = np.asarray(Image.open(src).convert("RGB")).astype(np.float32) / 255.0
H, W = im.shape[:2]
r, g, b = im[..., 0], im[..., 1], im[..., 2]
lum = 0.2126 * r + 0.7152 * g + 0.0722 * b

PAPER = np.array([0.95, 0.94, 0.91])
INK = np.array([0.025, 0.02, 0.02])
BLOOD = np.array([0.74, 0.02, 0.06])
HOT = np.array([0.95, 0.16, 0.14])

# --- red: strongly red pixels only, cleaned of specks
chroma = r - np.maximum(g, b)
red = (chroma > 0.16) & (r > 0.22)
red = ndi.binary_opening(red, iterations=1)
red = ndi.binary_closing(red, iterations=2)
red_lab, n = ndi.label(red)
if n:
	sizes = ndi.sum(red, red_lab, range(1, n + 1))
	keep = np.isin(red_lab, 1 + np.nonzero(sizes > (W * H) * 0.00002)[0])
	red &= keep

# --- black / hatch / white from luminance (a touch of blur kills noise)
s = max(1.0, W / 1600.0)
l = ndi.gaussian_filter(lum, 0.9 * s)
white = l > HI
mid = (l > MID) & ~white
# hatching: diagonal lines, closer together in the darker part of the mid band
yy, xx = np.mgrid[0:H, 0:W]
period = max(4, int(round(7 * s)))
t = (l - MID) / max(1e-3, HI - MID)           # 0 at the dark end, 1 at the light end
width = np.clip((1.0 - t) * period * 0.75, 1.0 * s, period - 1)
hatch_ink = ((xx + yy) % period) < width
# cross-hatch the darkest third
cross = (((xx - yy) % period) < width) & (t < 0.33)
ink = ~white & ~(mid & ~(hatch_ink | cross))

out = np.empty((H, W, 3), np.float32)
out[:] = PAPER
out[ink] = INK
# ink lines from the depth and normal passes written next to the render
base = os.path.splitext(src)[0]


def load_pass(tag):
	f = sorted(glob.glob(base + "_" + tag + "*.png"))
	if not f:
		return None
	a = np.asarray(Image.open(f[0])).astype(np.float32)
	return a / (65535.0 if a.max() > 255 else 255.0)


dep = load_pass("depth")
nor = load_pass("normal")
idx = load_pass("index")
lines = np.zeros((H, W), bool)
if idx is not None:
	ob = np.round((idx if idx.ndim == 2 else idx[..., 0]) * 65535.0 / 16.0)
	lines |= ndi.maximum_filter(ob, 2) != ndi.minimum_filter(ob, 2)
if dep is not None:
	d = dep if dep.ndim == 2 else dep[..., 0]
	ld = np.log(np.maximum(d, 1e-3))
	gd = np.hypot(ndi.sobel(ld, 0), ndi.sobel(ld, 1))
	lines |= gd > DEPTH_T
if nor is not None:
	n3 = nor[..., :3]
	gn = sum(np.hypot(ndi.sobel(n3[..., c], 0), ndi.sobel(n3[..., c], 1)) for c in range(3))
	lines |= gn > NORMAL_T
lines = ndi.binary_dilation(lines, iterations=max(0, int(round(1.0 * s)) - 1)) if s >= 1.5 else lines
# lines over solid black are cut in white (scratchboard, as in Sin City);
# elsewhere they are inked black
solid = ink & ~mid
solid = ndi.binary_erosion(solid, iterations=2)
out[lines & ~red & ~solid] = INK
out[lines & ~red & solid] = PAPER * 0.9

# --- red glow into the black, then the red shapes on top
glow = ndi.gaussian_filter(red.astype(np.float32), W / 90.0)
glow = np.clip(glow * 1.4, 0, 1)[..., None]
dark = (out.sum(axis=2) < 0.3)[..., None]
out = np.where(dark, out + glow * (BLOOD - INK) * 0.55, out)
core = red & (ndi.gaussian_filter(r * (g + b), 1.0) > 0.45)
out[red] = BLOOD
out[core] = HOT
# a dark ink edge round the red shapes so they sit in the drawing
edge = red & ~ndi.binary_erosion(red, iterations=max(1, int(round(1.5 * s))))
out[edge] = out[edge] * 0.35 + INK * 0.65

Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8)).save(dst)
print("POST", dst, "red px", int(red.sum()), "white", float(white.mean()), "mid", float(mid.mean()))
