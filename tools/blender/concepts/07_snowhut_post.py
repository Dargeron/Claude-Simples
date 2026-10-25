"""Concept 07 post: turn the flat EEVEE render into a three-colour linocut.

	python3 07_snowhut_post.py raw.png out.png [--debug]

The render's tones are sorted into four plates (see 07_snowhut.py): paper,
blue-grey, orange and the indigo key. The sky (transparent in the render) is
cut here: moon, halo rings, stars, and line gradation toward the horizon.
Large flat areas get gouge marks, each plate is printed slightly out of
register with a speckled, uneven ink film, onto off-white paper with a margin.
"""
import sys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi

args = [a for a in sys.argv[1:] if not a.startswith("--")]
DEBUG = "--debug" in sys.argv
SRC, OUT = args[0], args[-1]
rng = np.random.default_rng(7)

PAPER = np.array([241, 234, 217], np.float32)
INK_K = np.array([30, 36, 72], np.float32)      # deep indigo key
INK_B = np.array([112, 131, 160], np.float32)   # blue-grey
INK_O = np.array([236, 150, 52], np.float32)    # warm orange-yellow

S = 2   # all sizes below are tuned for a 3200 px wide working image
src = Image.open(SRC).convert("RGBA")
W0, H0 = src.size
im = src.resize((3200, 3200 * H0 // W0), Image.BILINEAR)
W, H = im.size
a = np.asarray(im).astype(np.float32) / 255.0
alpha = a[..., 3]
rgb = a[..., :3] / np.maximum(alpha[..., None], 1e-3)
R, G, B = rgb[..., 0], rgb[..., 1], rgb[..., 2]
lum = 0.3 * R + 0.59 * G + 0.11 * B
warm = R - B

# ------------------------------------------------------------------ sort the render into plates
PAP, BG, OR, KEY, SKY = 0, 1, 2, 3, 4
cls = np.full((H, W), KEY, np.int8)
cls[lum > 0.2] = BG
cls[lum > 0.5] = PAP
cls[(warm > 0.1) & (R > 0.3)] = OR
cls[(lum > 0.86) & (warm < 0.08)] = PAP
cls[alpha < 0.5] = SKY
# a soft mode filter: blur each plate, keep the strongest (smooth, carved-looking edges)
soft = np.stack([ndi.gaussian_filter((cls == k).astype(np.float32), 1.2) for k in range(5)])
cls = np.argmax(soft, axis=0).astype(np.int8)
if DEBUG:
	print("plates:", {n: round(float((cls == k).mean()), 3) for k, n in enumerate(["paper", "grey", "orange", "key", "sky"])})

yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)


def field_noise(sigma, scale=1.0):
	n = ndi.gaussian_filter(rng.standard_normal((H, W)).astype(np.float32), sigma)
	return n / (n.std() + 1e-6) * scale


# ------------------------------------------------------------------ the sky
sky = cls == SKY
MX, MY, MR = 0.735 * W, 0.17 * H, 0.052 * W
dx, dy = xx - MX, yy - MY
dist = np.sqrt(dx * dx + dy * dy)
ang = np.arctan2(dy, dx)

sky_plate = np.full((H, W), BG, np.int8)
# line gradation toward the zenith: indigo lines that thicken as they rise
t = np.clip(1.0 - yy / (0.42 * H), 0, 1) ** 1.25
wob = field_noise(30, 6.0)
period = 14.0 * S
stripe = 0.5 + 0.5 * np.sin(2 * np.pi * (yy + wob) / period)
sky_plate[stripe < t * 1.08] = KEY
# moon glow: a paper-lined disc with a gouged, rayed rim, kept clear of the indigo
rim = MR * (1.5 + 0.1 * np.sin(ang * 23) * np.sin(ang * 7 + 1) + 0.04 * field_noise(4))
sky_plate[dist < rim * 1.9] = BG
# carved halo rings, broken here and there
for k, (rr, wd) in enumerate([(1.85, 5), (2.25, 4), (2.75, 3.5), (3.4, 3), (4.2, 2.5), (5.2, 2)]):
	r_ = MR * rr * (1 + 0.012 * np.sin(ang * (5 + k)))
	brk = np.sin(ang * (9 + 3 * k) + k) > -0.55 - 0.1 * k
	sky_plate[(np.abs(dist - r_) < wd * S / 2) & brk] = PAP
# the moon: paper, with blue-grey seas and a shadowed limb
moon = dist < MR
sky_plate[moon] = PAP
limb = np.sqrt((xx - MX + 0.28 * MR) ** 2 + (yy - MY + 0.1 * MR) ** 2) > MR * 0.97
sky_plate[moon & limb] = BG
for (cx, cy, cr) in [(0.25, -0.2, 0.22), (-0.15, 0.3, 0.17), (0.35, 0.35, 0.12), (-0.3, -0.35, 0.1), (0.05, 0.05, 0.08)]:
	c = np.sqrt((xx - MX - cx * MR) ** 2 + (yy - MY - cy * MR) ** 2) < cr * MR * (1 + 0.15 * field_noise(3) * 0.3)
	sky_plate[moon & c] = BG

cls = np.where(sky, sky_plate, cls).astype(np.int8)


# ------------------------------------------------------------------ gouge strokes
def stroke_poly(x, y, dir_fn, length, width, step=3.0):
	pts = [(x, y)]
	px, py = x, y
	n = max(2, int(length / step))
	prev = None
	for _ in range(n):
		ux, uy = dir_fn(px, py)
		if prev is not None and ux * prev[0] + uy * prev[1] < 0:
			ux, uy = -ux, -uy
		prev = (ux, uy)
		px, py = px + ux * step, py + uy * step
		pts.append((px, py))
	pts = np.array(pts)
	d = np.gradient(pts, axis=0)
	d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-6
	nrm = np.stack([-d[:, 1], d[:, 0]], 1)
	tt = np.linspace(0, 1, len(pts))
	w = width * 0.5 * np.sin(np.pi * np.clip(tt * 0.92 + 0.04, 0, 1)) ** 0.5
	left = pts + nrm * w[:, None]
	right = pts - nrm * w[:, None]
	return [tuple(p) for p in left] + [tuple(p) for p in right[::-1]]


def carve(region, n, dir_fn, lens, widths, accept=None):
	"""Draw n tapered strokes whose start lies inside region; returns a mask."""
	img = Image.new("L", (W, H), 0)
	dr = ImageDraw.Draw(img)
	ys, xs = np.nonzero(region)
	if len(xs) == 0:
		return np.zeros((H, W), bool)
	tries = 0
	made = 0
	while made < n and tries < n * 20:
		tries += 1
		i = rng.integers(len(xs))
		x, y = float(xs[i]), float(ys[i])
		if accept is not None and rng.random() > accept[int(y), int(x)]:
			continue
		dr.polygon(stroke_poly(x, y, dir_fn, rng.uniform(*lens), rng.uniform(*widths)), fill=255)
		made += 1
	return (np.asarray(img) > 127) & region


def sky_dir(x, y):
	vx, vy = x - MX, y - MY
	d = (vx * vx + vy * vy) ** 0.5 + 1e-6
	tx, ty = -vy / d, vx / d
	f = min(1.0, d / (0.22 * W)) ** 1.5
	if tx < 0:
		tx, ty = -tx, -ty
	ux, uy = (1 - f) * tx + f, (1 - f) * ty + f * 0.04 * np.sin(x / 300.0)
	n = (ux * ux + uy * uy) ** 0.5 + 1e-6
	return ux / n, uy / n


def snow_dir(x, y):
	a_ = 0.12 * np.sin(x / 260.0 + y / 400.0) + 0.06 * np.sin(y / 90.0)
	return float(np.cos(a_)), float(np.sin(a_))


def interior(mask, d):
	return ndi.distance_transform_edt(mask) > d


sky_bg = (cls == BG) & sky & (dist > MR * 5.5)
cuts = carve(interior(sky_bg, 4 * S), 140, sky_dir, (14 * S, 46 * S), (1.2 * S, 2.6 * S),
	accept=np.clip(1.0 - (yy / H) * 0.6, 0.2, 1.0))
cls[cuts] = PAP
# stars: dots, small sparkles and a few big four-pointed ones
star = Image.new("L", (W, H), 0)
sd = ImageDraw.Draw(star)
skyk = ((cls == KEY) | (cls == BG)) & sky & (dist > MR * 2.0)
ys, xs = np.nonzero(interior(skyk, 3 * S))
for k in range(260):
	if len(xs) == 0:
		break
	i = rng.integers(len(xs))
	x, y = int(xs[i]), int(ys[i])
	if rng.random() > 1.25 - y / (0.7 * H):
		continue
	r = rng.choice([1.2, 1.6, 2.2, 3.0], p=[0.45, 0.3, 0.17, 0.08]) * S
	sd.ellipse([x - r, y - r, x + r, y + r], fill=255)
	if r >= 2.2 * S:
		L_ = r * rng.uniform(2.5, 4.5)
		sd.polygon([(x - L_, y), (x, y - r * 0.5), (x + L_, y), (x, y + r * 0.5)], fill=255)
		sd.polygon([(x, y - L_), (x + r * 0.5, y), (x, y + L_), (x - r * 0.5, y)], fill=255)
cls[(np.asarray(star) > 127) & sky & (cls != PAP)] = PAP
# a carved paper halo where dark land meets the sky, so silhouettes stay crisp
near_key = ndi.binary_dilation((cls == KEY) & ~sky, iterations=int(1.5 * S))
cls[near_key & sky & (cls == KEY)] = PAP

land = ~sky
# chatter in the lit snow: blue-grey ridges left by the gouge, thicker near shadow
pap = (cls == PAP) & land
d_bg = ndi.distance_transform_edt(cls != BG)
acc = 0.1 + 0.9 * np.exp(-d_bg / (40.0 * S))
cuts = carve(interior(pap, 5 * S), 700, snow_dir, (8 * S, 34 * S), (1.0 * S, 2.4 * S), accept=acc)
cls[cuts] = BG
# carved paper lines through the shadowed snow
bgm = (cls == BG) & land
cuts = carve(interior(bgm, 4 * S), 800, snow_dir, (10 * S, 40 * S), (1.0 * S, 2.2 * S))
cls[cuts] = PAP
# a few cuts in the big lamplit patches
orm = (cls == OR) & land
cuts = carve(interior(orm, 6 * S), 160, snow_dir, (8 * S, 26 * S), (1.0 * S, 2.0 * S))
cls[cuts] = PAP


# ------------------------------------------------------------------ print the plates
def rough(mask, amt=0.22):
	m = ndi.gaussian_filter(mask.astype(np.float32), 0.9 * S)
	return m > (0.5 + amt * np.tanh(field_noise(1.4 * S)))


def shift(mask, ox, oy):
	return np.roll(np.roll(mask, oy, axis=0), ox, axis=1)


plates = [
	(INK_O, shift(rough(cls == OR), 3, 2), 0.95),
	(INK_B, shift(rough(cls == BG), -2, 3), 0.93),
	(INK_K, rough(cls == KEY, 0.18), 0.97),
]
paper_tex = 1.0 + 0.025 * field_noise(1.0) + 0.02 * field_noise(60) + 0.012 * ndi.gaussian_filter(rng.standard_normal((H, W)).astype(np.float32), (0.6, 6.0)) * 6
out = PAPER[None, None, :] * paper_tex[..., None]
for ink, mask, dens in plates:
	# brayer streaks, salt specks where the ink missed, uneven density
	streak = ndi.gaussian_filter(rng.standard_normal((H, W)).astype(np.float32), (0.8 * S, 7 * S))
	streak /= streak.std() + 1e-6
	speck = ndi.gaussian_filter(rng.standard_normal((H, W)).astype(np.float32), 0.7 * S)
	speck /= speck.std() + 1e-6
	cov = dens * (0.9 + 0.07 * np.tanh(field_noise(40)) + 0.03 * np.tanh(streak))
	cov = cov * (speck < 2.35) * (streak > -2.6)
	k = (mask * cov)[..., None]
	out = out * (1 - k * (1 - ink[None, None, :] / 255.0))

img = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))

# ------------------------------------------------------------------ onto a sheet with a margin
MARG_X, MARG_T, BW = 32, 16, 1536
BH = BW * H0 // W0
block = img.resize((BW, BH), Image.LANCZOS)
sheet = (PAPER[None, None, :] * (1.0 + 0.02 * ndi.gaussian_filter(rng.standard_normal((1000, 1600)).astype(np.float32), 1.0)[..., None] * 1.2))
sheet = Image.fromarray(np.clip(sheet, 0, 255).astype(np.uint8))
# ragged block edge: the outermost pixels print unevenly
bm = np.ones((BH, BW), np.float32)
edge = np.minimum.reduce([np.arange(BW)[None, :].repeat(BH, 0), (BW - 1 - np.arange(BW))[None, :].repeat(BH, 0),
	np.arange(BH)[:, None].repeat(BW, 1), (BH - 1 - np.arange(BH))[:, None].repeat(BW, 1)]).astype(np.float32)
nz = ndi.gaussian_filter(rng.standard_normal((BH, BW)).astype(np.float32), 2.0)
nz /= nz.std()
bm = np.clip(edge - 1.0 + nz * 1.2, 0, 1)
sheet.paste(block, (MARG_X, MARG_T), Image.fromarray((bm * 255).astype(np.uint8)))
sheet.save(OUT)
print("saved", OUT, sheet.size)
