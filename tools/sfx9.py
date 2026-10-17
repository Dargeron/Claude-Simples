#!/usr/bin/env python3
import numpy as np, sys
sys.argv=[sys.argv[0], sys.argv[1]]
exec(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'sfx.py')).read().split('# water pouring loop')[0])
dur = 20.0
n = int(dur * SR); t = np.arange(n) / SR
# summer night: crickets in a few voices, each chirping in its own rhythm, over a soft night hush
x = lp(rng.standard_normal(n), 600) * 0.08
for voice in range(5):
    f = rng.uniform(3800, 5200)
    rate = rng.uniform(1.6, 3.2)        # chirps per second
    pulses = rng.integers(3, 6)
    pan = rng.uniform(0.2, 1.0)
    phase = rng.uniform(0, 1)
    amp = rng.uniform(0.15, 0.4)
    k = 0.0
    tt = phase / rate
    while tt < dur - 0.3:
        for pidx in range(pulses):
            s0 = int((tt + pidx * 0.018) * SR)
            m = int(0.012 * SR)
            if s0 + m >= n: break
            seg = np.sin(2 * np.pi * f * np.arange(m) / SR) * np.hanning(m) * amp
            x[s0:s0 + m] += seg
        tt += 1.0 / rate * rng.uniform(0.85, 1.15)
        if rng.random() < 0.06: tt += rng.uniform(0.5, 2.0)   # a pause
save('night_summer', reverb(x, 0.35), 0.6, loop=True)
# winter night: wind round the chimney, slow gusts and a low moan
w = rng.standard_normal(n)
gust = 0.5 + 0.5 * np.sin(2 * np.pi * t / 7.0) * np.sin(2 * np.pi * t / 2.9 + 1.0)
x = bp(w, 200, 1400) * (0.3 + 0.7 * gust)
moan = np.sin(2 * np.pi * (180 + 40 * np.sin(2 * np.pi * t / 5.0)) * t) * 0.05 * gust
x = x + moan
save('night_winter', reverb(x, 0.4), 0.7, loop=True)
# an owl, once
m = int(1.4 * SR); tt = np.arange(m) / SR
hoot = np.zeros(m)
for st, d in [(0.0, 0.32), (0.55, 0.12), (0.72, 0.5)]:
    a = int(st * SR); b = int((st + d) * SR)
    seg_t = np.arange(b - a) / SR
    f0 = 390 - 25 * seg_t / d
    seg = np.sin(2 * np.pi * np.cumsum(f0) / SR) * np.sin(np.pi * seg_t / d) ** 0.7
    hoot[a:b] += seg + 0.3 * np.sin(2 * np.pi * np.cumsum(f0 * 2) / SR) * np.sin(np.pi * seg_t / d)
save('owl', reverb(lp(hoot, 1200), 0.5), 0.4)
print('ok')
