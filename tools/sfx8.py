#!/usr/bin/env python3
import numpy as np, sys
sys.argv=[sys.argv[0], sys.argv[1]]
exec(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'sfx.py')).read().split('# water pouring loop')[0])
# rain on the lane: a soft hiss with gusts, and countless small drops
dur = 24.0
n = int(dur * SR); t = np.arange(n) / SR
w = rng.standard_normal(n)
hiss = bp(w, 500, 7000) * 0.5 + lp(w, 900) * 0.6
gust = 0.75 + 0.25 * np.sin(2 * np.pi * t / dur * 3 + 1.3) * np.sin(2 * np.pi * t / dur * 1)
x = hiss * gust
for _ in range(9000):
    s = rng.integers(0, n - 800)
    f0 = rng.uniform(1800, 6500)
    d = chirp(f0, f0 * rng.uniform(0.5, 0.8), 0.006, 0.0015) * rng.uniform(0.05, 0.35)
    x[s:s + len(d)] += d
for _ in range(500):
    s = rng.integers(0, n - 3000)
    d = lp(rng.standard_normal(2600), 1200) * env(2600, 0.001, 0.012) * rng.uniform(0.3, 1.0)
    x[s:s + 2600] += d
save('rain_loop', reverb(x, 0.25), 0.6, loop=True)
# rain on glass: brighter ticks, fewer, and the odd rivulet
x = bp(rng.standard_normal(n), 2500, 9000) * 0.12
for _ in range(5000):
    s = rng.integers(0, n - 600)
    f0 = rng.uniform(3000, 8000)
    d = chirp(f0, f0 * 0.9, 0.004, 0.0009) * rng.uniform(0.1, 0.6)
    x[s:s + len(d)] += d
for _ in range(60):
    s = rng.integers(0, n - SR)
    m = int(rng.uniform(0.3, 0.8) * SR)
    trickle = bp(rng.standard_normal(m), 700, 2200) * env(m, 0.05, 0.3) * 0.25
    x[s:s + m] += trickle
save('rain_glass', reverb(x, 0.35), 0.5, loop=True)
print('ok')
