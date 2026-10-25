"""Shared print for the house interiors: two inks on cream paper, the living
things hand-tinted in colour. Generalised from 07_snowhut_post.py.

	python3 house_print_post.py <passes_dir> <out.png> [--debug]

Reads the passes written by house_kit.render_passes (pass_shade, pass_warm,
pass_flow, pass_colour, pass_lines, meta.json) and prints:

  indigo  key block. Tone comes from the shade pass, cut as gouge lines that
          follow each surface's grain (flow pass): solid in the dark with a
          few carved flecks, line-gradated in the middle, bare paper with a
          little chatter in the light. Key lines are indigo on light ground
          and carved white where they cross solid ink (white-line cutting).
  amber   where warm light falls (warm pass), its pool edge broken into
          carved lines; flames amber with paper cores.
  colour  plants, herbs and potions (colour pass): flat hand-tint, multiplied
          over the print, a little off register, pigment pooled at edges.
  sky     cut here: line gradation, the moon with a carved halo, stars.

Then registration slop, ink speckle and roller streaks, paper grain, a ragged
block edge and a margin. Rules for a real-time shader: the look only needs
these five buffers plus noise textures, all screen-space.
"""
import sys, os, json
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi

args = [a for a in sys.argv[1:] if not a.startswith("--")]
DEBUG = "--debug" in sys.argv
PD, OUT = args[0], args[1]
rng = np.random.default_rng(7)

PAPER = np.array([241, 234, 217], np.float32)
INDIGO = np.array([30, 36, 72], np.float32)
AMBER = np.array([236, 150, 52], np.float32)

DEFAULT, WOOD, PLASTER, STONE, IRON, FLOOR, SNOW, PINE, GLASS, FLAME, CLOTH, FROST, LIVING, BRASS, PAPERC, SKY = range(16)
#                  def  wood plas ston iron flor snow pine glas flam clot fros live bras papr sky
PERIOD = np.array([9, 9, 12, 7, 6, 10, 10, 8, 9, 9, 7, 7, 6, 7, 9, 12], np.float32)          # px at 1600
WOBBLE = np.array([2, 5, 2.5, 1.2, 0.6, 3, 4, 2, 1, 1, 1, 0.5, 0.5, 0.6, 0.6, 2.5], np.float32)
DASH = np.array([16, 55, 13, 8, 35, 40, 22, 11, 15, 15, 6, 10, 9, 20, 30, 20], np.float32)
BIAS = np.array([-0.1, -0.05, -0.11, -0.06, 0.0, -0.06, -0.1, 0.0, -0.1, -0.3, -0.05, -0.3, -0.12, -0.08, -0.25, 0.0], np.float32)

meta = json.load(open(os.path.join(PD, "meta.json")))
src_w = Image.open(os.path.join(PD, "pass_shade.png")).size[0]
W = 3200
S = 2.0          # pixel sizes below are tuned for a 3200 px working image


def load(name, resample=Image.BILINEAR):
	im = Image.open(os.path.join(PD, "pass_%s.png" % name)).convert("RGBA")
	h = W * im.size[1] // im.size[0]
	return np.asarray(im.resize((W, h), resample)).astype(np.float32) / 255.0


def load_grey(name, resample=Image.NEAREST, native=False):
	im = Image.open(os.path.join(PD, "pass_%s.png" % name))
	arr = np.asarray(im).astype(np.float32)
	arr = arr / (65535.0 if arr.max() > 255 else 255.0)
	if arr.ndim == 3:
		arr = arr[..., 0]
	if native:
		return arr
	h = W * im.size[1] // im.size[0]
	return np.asarray(Image.fromarray(arr).resize((W, h), resample))


def up(arr, resample=Image.BILINEAR):
	h = W * arr.shape[0] // arr.shape[1]
	return np.asarray(Image.fromarray(arr.astype(np.float32)).resize((W, h), resample))


def lum(a):
	return a[..., 0] * 0.299 + a[..., 1] * 0.587 + a[..., 2] * 0.114


def unpremul(a):
	return a[..., :3] / np.maximum(a[..., 3:4], 1e-3)


def srgb_to_lin(c):
	return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


shade = load("shade")
warm = load("warm")
WRAP = meta.get("wrap", 16.384)
across_n = load_grey("across", native=True) * WRAP     # metres, wrapped every WRAP m
across = up(across_n)
along = load_grey("along", Image.BILINEAR) * WRAP
clsp = load_grey("cls")
colour = load("colour")
lines = load("lines")
H = shade.shape[0]
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)


def field_noise(sigma, scale=1.0, shape=None):
	shape = shape or (H, W)
	n = ndi.gaussian_filter(rng.standard_normal(shape).astype(np.float32), sigma)
	return n / (n.std() + 1e-6) * scale


# ------------------------------------------------------------------ decode passes
sky = shade[..., 3] < 0.5
T = np.clip(lum(unpremul(shade)), 0, 1)
# flatten small tone wobbles (soft-shadow noise, bounce) into calm areas
T = ndi.median_filter(T, size=int(7 * S))
T = ndi.gaussian_filter(T, 1.6 * S)
cls = np.clip((clsp * 16).astype(np.int32), 0, 15)
cls[sky] = SKY
Wv = np.clip(lum(unpremul(warm)), 0, 1) * (warm[..., 3] > 0.5)
alive = colour[..., 3]
C = np.clip(unpremul(colour), 0, 1)
edge_dark = np.clip(lines[..., 3] * (1 - lum(unpremul(lines))), 0, 1)
flame = cls == FLAME
outside = np.isin(cls, [SNOW, PINE]) | sky

# ------------------------------------------------------------------ three value families
# Like the snow-hut print: bare paper (lit planes), carved lines (true mid
# tones) and solid ink (shadow, silhouettes). The two thresholds sit at
# percentiles of the room's darkness, so each family takes its share
# ("thirds" in meta.json); a vignette sinks the corners into the dark.
D0 = 1.0 - T
room = ~outside & ~flame & (alive < 0.5) & ~np.isin(cls, [FROST])
if "tone_abs" in meta:
	# fixed: paper above hi, solid below lo (shade-pass luminance, sRGB)
	t_lo, t_hi = meta["tone_abs"]
	a_t, b_t = 1.0 - t_hi, 1.0 - t_lo
else:
	p_l, p_d = meta.get("thirds", [0.36, 0.68])
	a_t = float(np.percentile(D0[room], p_l * 100)) if room.any() else 0.4
	b_t = float(np.percentile(D0[room], p_d * 100)) if room.any() else 0.7
	b_t = max(b_t, a_t + 0.06)
Dn = (D0 - a_t) / (b_t - a_t)              # < 0 light, 0..1 mid, > 1 dark
fu, fv = meta.get("focus", [0.5, 0.45])
rx = np.abs(xx / W - fu) / 0.62
ry = np.abs(yy / H - fv) / 0.55
rr_v = (rx ** 3 + ry ** 3) ** (1 / 3) + 0.08 * field_noise(60)
vig = np.clip((rr_v - 0.55) / 0.6, 0, 1) ** 2 * meta.get("vignette", 1.2)
Dn = Dn + vig
# outside: snow is paper, its shadows carved; pines are solid silhouettes
Dn = np.where(cls == SNOW, (D0 - 0.55) / 0.35 + vig * 0.3, Dn)
Dn = np.where(cls == PINE, 2.0, Dn)
# black iron stays black, a silhouette against the fire
Dn = np.where(cls == IRON, np.maximum(Dn, 1.25), Dn)
# the living keep light ink so their tint shows; glints and frost stay paper
Dn = np.where(alive > 0.5, np.minimum(Dn * 0.6, 0.75), Dn)
Dn = np.where(np.isin(cls, [FROST]), -1.0, Dn)
Dn[sky] = -1.0
if DEBUG:
	print("thresholds %.3f %.3f  light %.2f mid %.2f dark %.2f" % (a_t, b_t, (Dn[~sky] < 0).mean(), ((Dn[~sky] >= 0) & (Dn[~sky] <= 1)).mean(), (Dn[~sky] > 1).mean()))

# ------------------------------------------------------------------ gouge pattern
# Lines are cut in world space (they follow each surface: grain along beams,
# courses on stone, boards receding), at a density chosen per pixel so they
# stay about PERIOD px apart on the print: where they would crowd, every
# other line fades out (engravers' line-dropping), a "tonal art map" in LODs.
def wrapdiff(a, axis):
	d = np.diff(a, axis=axis, append=np.take(a, [-1], axis=axis))
	return (d + WRAP / 2) % WRAP - WRAP / 2


gx = wrapdiff(across_n, 1)
gy = wrapdiff(across_n, 0)
gx2 = -np.roll(gx, 1, axis=1)
gy2 = -np.roll(gy, 1, axis=0)
gx = np.where(np.abs(gx) < np.abs(gx2), gx, gx2)
gy = np.where(np.abs(gy) < np.abs(gy2), gy, gy2)
mpp = np.sqrt(gx * gx + gy * gy)                       # metres per pixel across the lines
mpp = ndi.median_filter(np.clip(mpp, 1e-5, 0.2), size=5)
mpp = np.exp(ndi.gaussian_filter(np.log(mpp), 1.0))
mpp = up(mpp) * (across_n.shape[1] / W)
LAM0 = 0.0005
P_px = PERIOD[cls] * S
Lv = np.log2(np.maximum(P_px * mpp / LAM0, 1e-6))
kL = np.floor(Lv)
fL = Lv - kL
lam = LAM0 * np.power(2.0, kL)
# where the surface turns so the lines would run toward the eye, the world
# coordinate barely changes on screen: cut those patches with a plain
# diagonal hatch instead (a change of gouge direction, as a cutter would)
deg = mpp < 2.5e-4
phase = np.where(deg, (xx * 0.8 - yy * 0.6) / P_px, across / lam)
n_line = np.round(phase)
s = np.abs(phase - n_line) * 2.0                       # 0 at a line's centre, 1 midway
odd = np.mod(n_line, 2) == 1
TEX = ndi.gaussian_filter(rng.standard_normal((1024, 1024)).astype(np.float32), 2.0, mode="wrap")
TEX = (TEX - TEX.min()) / (TEX.max() - TEX.min())
TEX = np.clip((TEX - 0.5) * 1.6 + 0.5, 0, 1)
# the same line keeps its own dash pattern through the LODs: index lines at the coarser level
n_coarse = np.floor(n_line / 2.0)
along_px = np.where(deg, xx * 0.6 + yy * 0.8, along / np.maximum(mpp, 1e-6))
dash = ndi.map_coordinates(TEX, [np.mod(n_coarse * 37.3 + kL * 101.7, 1024), np.mod(along_px * 6.0 / (DASH[cls] * S), 1024)], order=1, mode="wrap")
fade = np.where(odd & ~deg, 1.0 - fL, 1.0)
spacing_px = np.where(deg, P_px, lam / np.maximum(mpp, 1e-7))
wmin = np.clip(2.4 * S / spacing_px, 0.05, 0.5)

Dj = Dn + 0.14 * (dash - 0.5)                          # stagger the family borders along each line
mid = (Dj >= 0) & (Dj <= 1)
dark = Dj > 1
cov = (0.2 + 0.55 * np.clip(Dj, 0, 1)) * fade
ink = mid & (s < np.maximum(cov, wmin)) & (cov + 0.5 * wmin * (dash - 0.5) > 0.5 * wmin)
ink |= dark
# a little gouge chatter left in the lights near their edge
ink |= (Dj < 0) & (Dj > -0.5) & (s < wmin) & (dash > 0.95) & ~np.isin(cls, [FROST, PAPERC, SKY])
# solid ink is not dead: sparse white lines cut along the grain, and flecks
# more of them toward the top of the frame, so a dark ceiling carries a carved texture
c_frac = 0.26 + meta.get("carve_top", 0.15) * np.clip(1.0 - yy / (0.45 * H), 0, 1) ** 1.5
carve = dark & (Dj > 1.12) & (s < 0.1 + 0.06 * (dash - 0.5)) & (dash > 1.0 - c_frac) & (cls != PINE) & (cls != IRON)
ink &= ~carve
ink[sky] = False
ink &= ~flame

# key lines: indigo on the light, carved white through the dark
edge = edge_dark > 0.32
dark_ground = ndi.gaussian_filter((Dn > 1).astype(np.float32), 3.0) > 0.6
ink[edge & ~dark_ground & ~flame] = True
ink[edge & dark_ground & (cls != PINE) & (cls != IRON)] = False

# ------------------------------------------------------------------ amber: only where warm light really falls
w0, w1 = meta.get("warm", [0.3, 0.55])
acov = np.clip((Wv - w0) / (w1 - w0), 0, 1)
phase_a = phase + 0.5
s_a = np.abs(phase_a - np.round(phase_a)) * 2.0
dash_a = ndi.map_coordinates(TEX, [np.mod(np.round(phase_a) * 53.1 + 300, 1024), np.mod(along_px * 6.0 / (30.0 * S), 1024)], order=1, mode="wrap")
amber = (acov >= 0.98) | (s_a < acov * 1.1 - 0.05 + 0.35 * (dash_a - 0.5))
amber &= acov > 0.02
amber &= ~((acov > 0.9) & (s_a < 0.2) & (dash_a > 0.88))
amber |= flame
amber &= ~sky & ~np.isin(cls, [SNOW, PINE, FROST, IRON]) & (alive < 0.5)
# flame cores print as bare paper
fd = ndi.distance_transform_edt(flame)
core = (fd > 3.0 * S) & (fd > 0.55 * ndi.maximum_filter(fd, size=int(30 * S)))
amber &= ~core

# ------------------------------------------------------------------ the sky through the windows, cut as in the snow-hut print
if sky.any():
	u, v, r = meta.get("moon") or (None, None, 0.04)
	if u is None:
		lab, n = ndi.label(ndi.binary_closing(sky, iterations=int(10 * S)))
		sizes = ndi.sum(sky, lab, range(1, n + 1))
		big = (lab == (1 + int(np.argmax(sizes)))) & sky
		ys_, xs_ = np.nonzero(big)
		u = float(np.median(xs_)) / W
		r = min(r, 0.5 * (np.percentile(xs_, 95) - np.percentile(xs_, 5)) / W)
		v = max(ys_.min() + 1.25 * r * W, ys_.min() + 0.38 * (np.percentile(ys_, 90) - ys_.min())) / H
		print("moon at", round(u, 3), round(v, 3), round(r, 4))
	MX, MY, MR = u * W, v * H, r * W
	dx, dy = xx - MX, yy - MY
	dist = np.sqrt(dx * dx + dy * dy)
	ang = np.arctan2(dy, dx)
	# the horizon: lowest sky pixel per column
	col_has = sky.any(axis=0)
	hz = np.where(col_has, H - np.argmax(sky[::-1], axis=0), 0).astype(np.float32)
	hz = ndi.uniform_filter1d(ndi.maximum_filter1d(hz, 31), 61)[None, :]
	span = meta.get("sky_span", 0.3) * H
	t = np.clip(1.0 - (hz - yy) / span, 0, 1)          # 0 high up, 1 at the horizon
	wb = field_noise(34, 7.0 * S) + field_noise(8, 1.2 * S)
	per = meta.get("sky_period", 9.0) * S
	ph_s = (yy + wb) / per
	s_s = np.abs(ph_s - np.round(ph_s)) * 2
	dash_s = ndi.map_coordinates(TEX, [np.mod(np.round(ph_s) * 71.3, 1024), np.mod(xx * 6.0 / (60 * S), 1024)], order=1, mode="wrap")
	c_top, c_hz = meta.get("sky_cov", [0.72, 0.12])
	cov_s = np.clip(c_top + (c_hz - c_top) * t ** 0.9 + 0.25 * (dash_s - 0.5) * t, 0.06, 1.0)
	sk = s_s < cov_s
	# near the horizon the lines break into short dashes
	sk &= ~((t > 0.6) & (dash_s < 0.35 * t))
	# the moon's glow: a pale disc of fine level hatching, broken carved rings
	RG = meta.get("moon_glow", 2.9) * MR
	glow = dist < RG * (1 + 0.03 * np.sin(ang * 7))
	fine = np.abs(np.mod((yy + 0.4 * wb) / (3.6 * S), 1.0) - 0.5) * 2 < 0.42
	sk = np.where(glow, fine, sk)
	for k, rr_ in enumerate([r_ for r_ in (1.45, 1.95, 2.45, 2.95) if r_ < RG / MR + 0.1]):
		rk = MR * rr_ * (1 + 0.01 * np.sin(ang * (5 + k)))
		brk = np.mod(ang * (3 + k) / np.pi + 0.3 * k, 1.0) > 0.18
		sk[(np.abs(dist - rk) < 1.5 * S) & brk] = False
	moon = dist < MR
	sk[moon] = False
	for (cx, cy, cr) in [(0.28, -0.22, 0.17), (-0.12, 0.3, 0.14), (0.38, 0.32, 0.1), (-0.32, -0.3, 0.08), (0.05, 0.02, 0.07)]:
		sk[moon & (np.sqrt((xx - MX - cx * MR) ** 2 + (yy - MY - cy * MR) ** 2) < cr * MR)] = True
	# stars, small four-pointed sparkles high up
	star = Image.new("L", (W, H), 0)
	sd = ImageDraw.Draw(star)
	ys, xs = np.nonzero(sky & ~glow & (t < 0.55))
	for k in range(min(len(xs) // 4000 + 4, 60) if len(xs) else 0):
		i = rng.integers(len(xs))
		x, y = int(xs[i]), int(ys[i])
		rad = rng.choice([1.2, 1.7, 2.4], p=[0.55, 0.32, 0.13]) * S
		sd.ellipse([x - rad, y - rad, x + rad, y + rad], fill=255)
		if rad > 2.0 * S:
			Ls = rad * 3.2
			sd.polygon([(x - Ls, y), (x, y - rad * 0.45), (x + Ls, y), (x, y + rad * 0.45)], fill=255)
			sd.polygon([(x, y - Ls), (x + rad * 0.45, y), (x, y + Ls), (x - rad * 0.45, y)], fill=255)
	sk[np.asarray(star) > 127] = False
	ink = np.where(sky, sk, ink)
	# keep dark silhouettes crisp against the sky with a carved paper halo
	near = ndi.binary_dilation(ink & ~sky, iterations=int(1.5 * S))
	ink[near & sky & ink] = False
	ink[sky & edge] = True

if DEBUG:
	dbg = np.stack([np.clip(Dn / 2 + 0.25, 0, 1), Wv, alive], -1)
	Image.fromarray((dbg * 255).astype(np.uint8)).resize((W // 4, H // 4)).save(os.path.join(PD, "dbg_dwa.png"))
	hue = (cls.astype(np.float32) / 15.0)
	Image.fromarray((np.stack([hue, np.clip(fL, 0, 1), np.mod(kL, 4) / 3], -1) * 255).astype(np.uint8)).resize((W // 4, H // 4), Image.NEAREST).save(os.path.join(PD, "dbg_flow.png"))
	print("classes:", {k: round(float((cls == k).mean()), 3) for k in range(16) if (cls == k).any()})
	print("ink %.2f amber %.2f alive %.2f sky %.2f" % (ink.mean(), amber.mean(), (alive > 0.5).mean(), sky.mean()))


# ------------------------------------------------------------------ print
def rough(mask, amt=0.2):
	m = ndi.gaussian_filter(mask.astype(np.float32), 0.8 * S)
	return m > (0.5 + amt * np.tanh(field_noise(1.4 * S)))


def shift(a, ox, oy):
	return np.roll(np.roll(a, oy, axis=0), ox, axis=1)


paper_tex = 1.0 + 0.022 * field_noise(1.0) + 0.018 * field_noise(60) + 0.06 * ndi.gaussian_filter(rng.standard_normal((H, W)).astype(np.float32), (0.6, 6.0))
out = PAPER[None, None, :] * paper_tex[..., None]


def printink(out, mask, ink_col, dens):
	streak = ndi.gaussian_filter(rng.standard_normal((H, W)).astype(np.float32), (0.8 * S, 7 * S))
	streak /= streak.std() + 1e-6
	speck = ndi.gaussian_filter(rng.standard_normal((H, W)).astype(np.float32), 0.7 * S)
	speck /= speck.std() + 1e-6
	covr = dens * (0.9 + 0.07 * np.tanh(field_noise(40)) + 0.03 * np.tanh(streak))
	covr = covr * (speck < 2.5) * (streak > -2.7)
	k = (mask * covr)[..., None]
	return out * (1 - k * (1 - ink_col[None, None, :] / 255.0))


# warm-light treatment (HOUSE_WARM): default = amber pools; flames = amber only
# on flames and lantern panes; ochre = pools in a muted red-ochre ink; glow =
# no warm ink on surfaces, a pale warm tint on the paper around lights
WARM_MODE = os.environ.get("HOUSE_WARM", "default")
if WARM_MODE == "flames":
	out = printink(out, shift(rough(flame), 3, 2), AMBER, 0.95)
elif WARM_MODE == "ochre":
	out = printink(out, shift(rough(amber), 3, 2), np.array([168, 84, 52], np.float32), 0.8)
elif WARM_MODE == "glow":
	g = ndi.gaussian_filter(acov * (~sky) * (alive < 0.5), 6.0 * S)
	tint = np.array([248, 206, 150], np.float32)
	out = out * (1 - (0.75 * g)[..., None] * (1 - tint[None, None, :] / 255.0))
	out = printink(out, shift(rough(flame), 3, 2), AMBER, 0.95)
else:
	out = printink(out, shift(rough(amber), 3, 2), AMBER, 0.95)
out = printink(out, rough(ink, 0.17), INDIGO, 0.97)

# hand tint: flat colour multiplied over the print, off register, pooled at edges
A = shift(alive, -3, 2)
Cs = shift(C, -3, 2)
A_m = ndi.gaussian_filter(A, 1.0 * S) > (0.5 + 0.18 * np.tanh(field_noise(3.0 * S)))
Af = A_m.astype(np.float32)
pool = np.clip(Af - ndi.gaussian_filter(Af, 3.0 * S), 0, 1) * 1.6
# a touch more saturation, as pigment would have it
g = Cs.mean(-1, keepdims=True)
Cs = np.clip(g + (Cs - g) * 1.25, 0, 1)
# pigment: uneven wash, granulation, darker where it pooled at the edges
gran = np.tanh(field_noise(0.9)) * 0.07 + np.tanh(field_noise(4)) * 0.05
strength = (0.84 + 0.1 * np.tanh(field_noise(14)) + gran) + pool * 0.3
tint = 1.0 - np.clip(strength, 0, 1.15)[..., None] * (1.0 - Cs)
tint = np.clip(tint, 0.0, 1.0)
out = np.where(A_m[..., None], out * tint, out)

img = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))

# ------------------------------------------------------------------ onto a sheet with a margin
MARG_X, MARG_T, BW = 32, 16, 1536
BH = BW * H // W
block = img.resize((BW, BH), Image.LANCZOS)
sheet = PAPER[None, None, :] * (1.0 + 0.024 * ndi.gaussian_filter(rng.standard_normal((1000, 1600)).astype(np.float32), 1.0)[..., None])
sheet = Image.fromarray(np.clip(sheet, 0, 255).astype(np.uint8))
ex = np.arange(BW)[None, :].repeat(BH, 0)
ey = np.arange(BH)[:, None].repeat(BW, 1)
edge_d = np.minimum.reduce([ex, BW - 1 - ex, ey, BH - 1 - ey]).astype(np.float32)
nz = ndi.gaussian_filter(rng.standard_normal((BH, BW)).astype(np.float32), 2.0)
nz /= nz.std()
bm = np.clip(edge_d - 1.0 + nz * 1.2, 0, 1)
sheet.paste(block, (MARG_X, MARG_T), Image.fromarray((bm * 255).astype(np.uint8)))
sheet.save(OUT)
print("saved", OUT, sheet.size)
