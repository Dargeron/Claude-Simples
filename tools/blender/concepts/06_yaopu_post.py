"""Paint the 06_yaopu render passes onto rice paper as an ink-wash picture.

	python3 tools/blender/concepts/06_yaopu_post.py <render.png> <out.png>

<render.png> is the path given to 06_yaopu.py; its passes sit next to it as
<render>_shade.png, _line.png, _mask.png, _depth.png and _meta.json.

Steps: xuan paper (fibres, sizing blotches, warm tone) -> ink washes from the
shading pass (wobbly, bleeding edges, pooled rims, granulation, fading out
into empty paper at the top and into mist through the moon gate) -> brush
lines from the Freestyle pass (varied weight, dry-brush breaks) -> small
touches of vermilion, plant green and ochre that bleed past the lines ->
steam over the decoction pot -> a red seal.
"""
import sys, os, json
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

src, dst = sys.argv[1], sys.argv[2]
base = os.path.splitext(src)[0]
rng = np.random.default_rng(3)


def load(name, mode="L"):
	im = Image.open(base + name).convert(mode)
	return np.asarray(im).astype(np.float32) / 255.0


shade = load("_shade.png")
line = load("_line.png")
mask = load("_mask.png", "RGB")
depth = load("_depth.png")
meta = json.load(open(base + "_meta.json"))
H, W = shade.shape
S = W / 1600.0                     # scale for pixel sizes
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)


def noise(scale, octaves=4, seed=0):
	"""Fractal value noise in 0..1, feature size ~scale px."""
	r = np.random.default_rng(seed)
	out = np.zeros((H, W), np.float32)
	amp, tot = 1.0, 0.0
	for o in range(octaves):
		s = max(1.0, scale / (2 ** o))
		g = r.random((int(H / s) + 3, int(W / s) + 3)).astype(np.float32)
		up = ndi.zoom(g, s, order=3)[:H, :W]
		out += up * amp
		tot += amp
		amp *= 0.5
	out /= tot
	return (out - out.min()) / (out.max() - out.min() + 1e-6)


def blur(a, s):
	return ndi.gaussian_filter(a, s * S)


def warp(a, amp, scale, seed):
	dx = (noise(scale * S, 3, seed) - 0.5) * 2 * amp * S
	dy = (noise(scale * S, 3, seed + 1) - 0.5) * 2 * amp * S
	return ndi.map_coordinates(a, [yy + dy, xx + dx], order=1, mode="nearest")


def smoothstep(e0, e1, x):
	t = np.clip((x - e0) / (e1 - e0), 0, 1)
	return t * t * (3 - 2 * t)


# ------------------------------------------------------------------ paper
paper_rgb = np.array([0.925, 0.885, 0.80], np.float32)
blotch = noise(260 * S, 4, 10)
fine = noise(3 * S, 2, 11)
fib = np.zeros((H, W), np.float32)
for i in range(int(1800 * S * S)):
	x0, y0 = rng.uniform(0, W), rng.uniform(0, H)
	a = rng.uniform(0, np.pi)
	ln = rng.uniform(8, 40) * S
	for t in np.linspace(0, 1, int(ln)):
		x = int(x0 + np.cos(a) * ln * t + 3 * np.sin(t * 6))
		y = int(y0 + np.sin(a) * ln * t)
		if 0 <= x < W and 0 <= y < H:
			fib[y, x] += 1.0
fib = blur(np.clip(fib, 0, 1), 0.6)
p = 1.0 - 0.06 * (blotch - 0.5) - 0.035 * (fine - 0.5) - 0.06 * fib
edge_age = smoothstep(0.35, 0.75, np.hypot((xx / W - 0.5) * 1.5, (yy / H - 0.5) * 1.7))
paper = paper_rgb[None, None, :] * p[..., None]
paper *= (1.0 - 0.12 * edge_age[..., None] * np.array([0.6, 0.8, 1.2], np.float32))

# ------------------------------------------------------------------ ink washes
ink_amt = np.clip((0.95 - shade) / 0.8, 0, 1) ** 1.2
ink_amt = warp(ink_amt, 2.5, 18, 20)                    # wobbly brush edges
ink_amt = warp(ink_amt, 1.0, 4, 22)
# lay the ink down in three or four washes with soft steps
levels = np.zeros_like(ink_amt)
for t, w in ((0.08, 0.30), (0.30, 0.25), (0.52, 0.25), (0.75, 0.2)):
	levels += w * smoothstep(t - 0.05, t + 0.05, ink_amt)
wash = 0.55 * levels + 0.45 * ink_amt
# bleed: a soft halo spreads into the paper
bleed = blur(wash, 4.0) * (0.8 + 0.4 * noise(30 * S, 3, 23))
wash = np.maximum(wash, bleed * 0.75)
# pigment pools at the rim of each wash
rim = np.clip(wash - blur(wash, 3.0), 0, 1)
wash = wash + 0.6 * rim
# hand-laid washes are never even
wash *= 0.72 + 0.45 * noise(300 * S, 2, 25)
# wet-in-wet blooms: pale cauliflower patches with a darker tide line
bl = smoothstep(0.62, 0.68, warp(noise(70 * S, 4, 26), 6, 12, 27)) * smoothstep(0.15, 0.4, wash)
bl_rim = np.clip(bl - blur(bl, 2.5), 0, 1)
wash = wash * (1 - 0.3 * bl) + 0.5 * bl_rim * wash
# granulation in the paper's fibres
wash *= 0.82 + 0.3 * fine + 0.15 * (blotch - 0.5)
# mist through the moon gate (far things go pale) and a little everywhere far
far = smoothstep(0.84, 0.95, depth)
wash *= 1.0 - 0.7 * far
# empty paper at the top: ink fades out with a ragged edge (留白)
top_fade = smoothstep(0.0, 0.14, yy / H + 0.06 * (noise(120 * S, 3, 24) - 0.5))
wash *= 0.25 + 0.75 * top_fade
# and the floor dissolves at the bottom
wash *= 1.0 - 0.7 * smoothstep(0.86, 1.0, yy / H)
wash = np.clip(wash, 0, 1)
# colour, not ink, carries the lanterns and the leaves
wash *= 1.0 - 0.55 * np.clip(blur(mask[..., 0], 1.5) * 1.3, 0, 1) - 0.35 * np.clip(blur(mask[..., 1], 1.5), 0, 1)
wash = np.clip(wash, 0, 1)

# a broad, streaky ground wash where the floor meets the wall
def streaks(seed):
	r = np.random.default_rng(seed)
	g = r.random((int(H / (6 * S)) + 3, int(W / (90 * S)) + 3)).astype(np.float32)
	return ndi.zoom(g, (6 * S, 90 * S), order=3)[:H, :W]


fy0, fy1 = meta["floor_back"] * H, meta["floor_front"] * H
band = smoothstep(fy0 - 12 * S, fy0 + 10 * S, yy) * (1 - smoothstep(fy0 + 20 * S, fy1, yy))
band *= smoothstep(0.02, 0.12, xx / W) * (1 - smoothstep(0.9, 0.99, xx / W))
gw = band * (0.5 + 0.7 * streaks(60)) * (0.7 + 0.5 * noise(80 * S, 2, 61))
wash = np.clip(np.maximum(wash, 0.22 * gw) + 0.05 * gw, 0, 1)

# ------------------------------------------------------------------ brush lines
ln = 1.0 - line
ln = warp(ln, 1.6, 40, 30)
weight = noise(90 * S, 3, 31)                           # where the brush pressed harder
thick = ndi.grey_dilation(ln, size=(max(2, int(2 * S + 0.5)),) * 2)
ln = ln * (1 - 0.6 * weight) + np.maximum(ln, thick) * 0.6 * weight
dry = smoothstep(0.25, 0.6, noise(6 * S, 2, 32) * 0.6 + noise(60 * S, 2, 33) * 0.6)
ln = ln * (0.55 + 0.45 * dry)                           # dry-brush breaks
ln = blur(ln, 0.55) * 1.5
ln *= 0.35 + 0.65 * top_fade                            # strings fade toward the sky
ln *= 1.0 - 0.6 * far
ln = np.clip(ln, 0, 1)

ink_rgb = np.array([0.10, 0.095, 0.10], np.float32)
total = 1.0 - (1.0 - 0.82 * wash) * (1.0 - 0.95 * ln)
out = paper * (1.0 - total[..., None]) + ink_rgb[None, None, :] * total[..., None] * paper

# ------------------------------------------------------------------ colour touches
def tint(m, rgb, amount, spread, shift):
	m = warp(m, 3.0, 25, int(amount * 100))
	m = np.roll(m, shift, axis=(0, 1))                  # colour slips past the line
	m = np.maximum(blur(m, spread), m * 0.8)
	m *= 0.75 + 0.35 * noise(40 * S, 3, int(spread * 10))
	m = np.clip(m * amount, 0, 1)[..., None]
	return m, np.array(rgb, np.float32)


for chan, rgb, amt, spread, shift in ((0, (0.80, 0.22, 0.13), 1.0, 2.5, (int(2 * S), int(-3 * S))),
		(1, (0.45, 0.58, 0.38), 0.5, 3.5, (int(-2 * S), int(2 * S))),
		(2, (0.82, 0.62, 0.36), 0.16, 6.0, (int(3 * S), int(2 * S)))):
	m, c = tint(mask[..., chan], rgb, amt, spread, shift)
	if chan != 0:
		m = m * (0.3 + 0.7 * top_fade[..., None])
	else:                                               # vermilion deeper in the shadowed side
		m = m * np.clip(0.8 + 1.0 * (0.7 - blur(shade, 3)), 0.65, 1.0)[..., None]
	out = out * (1.0 - m * (1.0 - c[None, None, :]))

# ------------------------------------------------------------------ steam over the decoction pot
steam = np.zeros((H, W), np.float32)
haze = np.zeros((H, W), np.float32)
px, py = meta["pot"][0] * W, meta["pot"][1] * H - 40 * S


def dab(arr, x, y, r, v):
	x0, x1 = int(max(0, x - 3 * r)), int(min(W, x + 3 * r + 1))
	y0, y1 = int(max(0, y - 3 * r)), int(min(H, y + 3 * r + 1))
	if x1 <= x0 or y1 <= y0:
		return
	g = np.exp(-((xx[y0:y1, x0:x1] - x) ** 2 + (yy[y0:y1, x0:x1] - y) ** 2) / (2 * r * r)) * v
	arr[y0:y1, x0:x1] = np.maximum(arr[y0:y1, x0:x1], g)


for k, (ph, amp, dx, rise) in enumerate(((0.0, 26, -8, 330), (2.0, 34, 6, 400), (3.6, 20, 16, 260))):
	for t in np.linspace(0, 1, int(900 * S)):
		x = px + dx * S + amp * S * np.sin(t * 9.0 + ph) * (0.25 + 1.2 * t) + 40 * S * t * t
		y = py - t * rise * S
		dab(steam, x, y, (2.2 + 3.5 * np.sin(t * 13 + k) ** 2) * S, (1 - smoothstep(0.4, 1.0, t)) * (0.65 + 0.35 * np.sin(t * 5 + ph)))
		if int(t * 900 * S) % 6 == 0:
			dab(haze, x, y, (6 + 22 * t) * S, (1 - t) ** 1.5)
steam = warp(steam, 2, 14, 40)
haze = warp(blur(haze, 3), 6, 30, 41)
st = np.clip(0.8 * steam + 0.3 * haze, 0, 1)[..., None]
out = out * (1 - 0.45 * st) + 0.45 * st * ink_rgb[None, None, :] * paper

# ------------------------------------------------------------------ the seal (bottom left)
sw = int(76 * S)
x0, y0 = int(72 * S), int(H - 150 * S)
st_w = max(2, int(4.5 * S))
blk = np.ones((sw, sw), np.float32)
carve = np.zeros((sw, sw), np.float32)
bd = int(5 * S)
carve[bd:bd + max(1, int(2.5 * S)), bd:sw - bd] = 1          # a thin inner border, carved
carve[sw - bd - max(1, int(2.5 * S)):sw - bd, bd:sw - bd] = 1
carve[bd:sw - bd, bd:bd + max(1, int(2.5 * S))] = 1
carve[bd:sw - bd, sw - bd - max(1, int(2.5 * S)):sw - bd] = 1
r2 = np.random.default_rng(12)
cell = (sw - 2 * bd) // 2
for cy in range(2):                                        # four abstract glyphs, unreadable
	for cx in range(2):
		ox, oy = bd + cx * cell + int(5 * S), bd + cy * cell + int(5 * S)
		cs = cell - int(10 * S)
		for k in range(4):
			if k % 2 == 0:
				y = oy + int(r2.uniform(0.1, 0.9) * cs)
				a_, b_ = sorted((r2.uniform(0, 1, 2) * cs).astype(int))
				carve[y:y + st_w, ox + a_:ox + max(b_, a_ + cs // 2)] = 1
			else:
				x = ox + int(r2.uniform(0.1, 0.9) * cs)
				a_, b_ = sorted((r2.uniform(0, 1, 2) * cs).astype(int))
				carve[oy + a_:oy + max(b_, a_ + cs // 2), x:x + st_w] = 1
blk *= 1 - carve
seal = np.zeros((H, W), np.float32)
seal[y0:y0 + sw, x0:x0 + sw] = blk
seal = warp(seal, 1.2, 6, 51)
seal *= smoothstep(0.2, 0.5, noise(4 * S, 2, 50) * 0.6 + 0.4)  # uneven stamping
seal = blur(seal, 0.6)[..., None]
out = out * (1 - 0.88 * seal) + 0.88 * seal * np.array([0.74, 0.16, 0.11], np.float32) * (0.9 + 0.1 * paper)

out = np.clip(out, 0, 1)
Image.fromarray((out * 255 + 0.5).astype(np.uint8)).save(dst)
print("WROTE", dst, out.shape)
