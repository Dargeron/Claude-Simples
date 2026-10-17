#!/usr/bin/env python3
"""Synthesise the prototype's sound effects as OGG files."""
import numpy as np, subprocess, os, sys
from scipy.signal import butter, sosfilt
SR = 44100
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(7)
def bp(x, lo, hi, order=2):
    return sosfilt(butter(order, [lo, hi], btype='band', fs=SR, output='sos'), x)
def lp(x, f, order=2): return sosfilt(butter(order, f, btype='low', fs=SR, output='sos'), x)
def hp(x, f, order=2): return sosfilt(butter(order, f, btype='high', fs=SR, output='sos'), x)
def env(n, a=0.005, d=0.2):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / d)
def save(name, x, stereo_width=0.0, loop=False):
    x = np.asarray(x, dtype=np.float64)
    if loop:  # crossfade tail into head
        f = int(0.25 * SR); x[:f] = x[:f] * np.linspace(0, 1, f) + x[-f:] * np.linspace(1, 0, f); x = x[:-f]
    peak = np.max(np.abs(x)) or 1; x = x / peak * 0.85
    if stereo_width:
        d = int(0.011 * SR); r = np.concatenate([x[d:], x[:d]]) if loop else np.concatenate([np.zeros(d), x[:-d]])
        st = np.stack([x, x * (1 - stereo_width) + r * stereo_width], 1)
    else:
        st = np.stack([x, x], 1)
    pcm = (st * 32767).astype('<i2').tobytes()
    p = subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 's16le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'libvorbis', '-q:a', '5', f'{OUT}/{name}.ogg'], input=pcm)
    assert p.returncode == 0, name
def chirp(f0, f1, dur, decay):
    n = int(dur * SR); t = np.arange(n) / SR
    f = np.geomspace(f0, f1, n); ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * env(n, 0.002, decay)
def reverb(x, amt=0.3, taps=((0.031, .5), (0.047, .4), (0.071, .3), (0.113, .22), (0.167, .15), (0.23, .1))):
    y = x.copy()
    for dl, g in taps:
        d = int(dl * SR); y[d:] += x[:-d] * g * amt * 2
    return y

# water pouring loop (3 s): bandpassed noise + bubbles
n = 3 * SR; t = np.arange(n) / SR
w = bp(rng.standard_normal(n), 500, 5200) * (0.55 + 0.25 * np.sin(2 * np.pi * 3.1 * t) + 0.2 * rng.random(n).cumsum() % 1 * 0)
w += lp(rng.standard_normal(n), 300) * 0.6
for _ in range(90):
    s = rng.integers(0, n - 4000); b = chirp(rng.uniform(380, 900), rng.uniform(900, 1800), 0.05, 0.012) * rng.uniform(0.15, 0.45)
    w[s:s + len(b)] += b
save('pour_loop', w, 0.4, loop=True)
# splash on soil
n = int(0.35 * SR); x = bp(rng.standard_normal(n), 300, 3500) * env(n, 0.003, 0.07)
c = chirp(700, 1500, 0.1, 0.02) * 0.3; x[:len(c)] += c; save('splash', x)
# drip
save('drip', reverb(np.concatenate([chirp(650, 1500, 0.09, 0.018), np.zeros(int(0.25 * SR))]), 0.4))
# leaf rustles: clusters of tiny filtered clicks
for k in range(3):
    n = int(rng.uniform(0.3, 0.45) * SR); x = np.zeros(n)
    for _ in range(rng.integers(40, 70)):
        s = rng.integers(0, n - 600); c = rng.standard_normal(500) * env(500, 0.0005, 0.002)
        x[s:s + 500] += c * rng.uniform(0.2, 1)
    x = hp(bp(x, 1500, 9000), 1200) * np.hanning(n) ** 0.4
    save(f'rustle{k + 1}', x, 0.5)
# metal can set down on wood
n = int(0.9 * SR); t = np.arange(n) / SR
thud = lp(rng.standard_normal(n), 200) * env(n, 0.001, 0.05) * 2.5 + np.sin(2 * np.pi * 95 * t) * env(n, 0.001, 0.08)
ring = sum(np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) * env(n, 0.001, d) * g for f, d, g in ((523, .35, .5), (1342, .22, .35), (2211, .14, .25), (3170, .09, .15)))
save('clunk', thud + ring * 0.5)
# perk-up chime: pentatonic bell arpeggio
notes = [587.33, 739.99, 880.0, 1174.66, 1479.98]
n = int(2.2 * SR); x = np.zeros(n); t = np.arange(n) / SR
for i, f in enumerate(notes):
    s = int(i * 0.075 * SR); tt = t[: n - s]
    tone = (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * f * 2.76 * tt) * np.exp(-tt / 0.15)) * env(n - s, 0.003, 0.9 - i * 0.1)
    x[s:] += tone * (0.6 - i * 0.06)
save('chime', reverb(x, 0.5), 0.6)
# seed sprinkle
n = int(0.6 * SR); x = np.zeros(n)
for _ in range(60):
    s = rng.integers(0, n - 300); x[s:s + 300] += rng.standard_normal(300) * env(300, 0.0003, 0.0015) * rng.uniform(.3, 1)
save('seeds', hp(x, 3000) * np.linspace(1, 0.3, n), 0.5)
# soft pop (uproot / sprout)
m = int(0.12 * SR); pp = chirp(180, 520, 0.12, 0.04)[:m] + lp(rng.standard_normal(m), 900) * env(m, 0.001, 0.02); save('pop', reverb(np.concatenate([pp, np.zeros(int(0.3 * SR))]), 0.3))
# night swell (soft pad chord)
n = int(4.0 * SR); t = np.arange(n) / SR; x = np.zeros(n)
for f in (146.83, 220.0, 293.66, 369.99, 440.0):
    x += np.sin(2 * np.pi * f * t + np.sin(2 * np.pi * 0.3 * t) * 0.4) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.11 * t + f))
x *= np.sin(np.pi * t / t[-1]) ** 2
save('night', reverb(lp(x, 2000), 0.5), 0.7)
# morning birds
n = int(2.5 * SR); x = np.zeros(n)
for k in range(7):
    s = int(rng.uniform(0, 1.8) * SR); f0 = rng.uniform(2600, 4200)
    for j in range(rng.integers(2, 5)):
        b = chirp(f0 * rng.uniform(.9, 1.1), f0 * rng.uniform(1.15, 1.5), 0.06, 0.03) * 0.5; ss = s + j * int(0.085 * SR)
        if ss + len(b) < n: x[ss:ss + len(b)] += b
save('morning', reverb(x, 0.6), 0.6)
# ambience loop (30 s): room tone + far birds + soft wind
n = 30 * SR; t = np.arange(n) / SR
x = lp(rng.standard_normal(n), 400) * 0.08 + bp(rng.standard_normal(n), 300, 1200) * 0.05 * (0.5 + 0.5 * np.sin(2 * np.pi * t / 11))
for _ in range(16):
    s = int(rng.uniform(0.5, 28) * SR); f0 = rng.uniform(2400, 4600)
    for j in range(rng.integers(2, 6)):
        b = chirp(f0 * rng.uniform(.92, 1.08), f0 * rng.uniform(1.1, 1.6), rng.uniform(.04, .09), .03) * rng.uniform(.05, .14); ss = s + j * int(rng.uniform(.07, .12) * SR)
        if ss + len(b) < n: x[ss:ss + len(b)] += b
save('ambience', reverb(x, 0.4), 0.8, loop=True)
print('ok')
