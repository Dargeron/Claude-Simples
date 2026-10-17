#!/usr/bin/env python3
import numpy as np, sys
sys.argv=[sys.argv[0], sys.argv[1]]
exec(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'sfx.py')).read().split('# water pouring loop')[0])
# shears snip: two metallic scrapes + click
n = int(0.32 * SR); t = np.arange(n) / SR
x = hp(rng.standard_normal(n), 2500) * env(n, 0.002, 0.03) * 0.8
c = np.zeros(n); s0 = int(0.06 * SR)
ring = sum(np.sin(2 * np.pi * f * t[: n - s0]) * env(n - s0, 0.0005, d) * g for f, d, g in ((2900, .06, .5), (4700, .04, .35), (6100, .03, .2)))
c[s0:] += ring + rng.standard_normal(n - s0) * env(n - s0, 0.0003, 0.004) * 1.2
save('snip', x + c, 0.3)
# leaf snap: crisp short crack
n = int(0.18 * SR); x = hp(rng.standard_normal(n), 1800) * env(n, 0.0004, 0.012) + bp(rng.standard_normal(n), 600, 2500) * env(n, 0.001, 0.03) * 0.5
save('snap', x, 0.3)
# ceramic pot thunk on wood
n = int(0.5 * SR); t = np.arange(n) / SR
x = lp(rng.standard_normal(n), 400) * env(n, 0.001, 0.04) * 2 + np.sin(2 * np.pi * 140 * t) * env(n, 0.001, 0.07) + sum(np.sin(2 * np.pi * f * t) * env(n, 0.001, 0.05) * 0.2 for f in (610, 1130, 1790))
save('thunk', x)
# roots pulling out of soil: crackly rip + soil patter
n = int(0.9 * SR); x = np.zeros(n)
for _ in range(160):
    s = rng.integers(0, int(0.5 * SR)); c2 = rng.standard_normal(400) * env(400, 0.0004, 0.003) * rng.uniform(.2, 1)
    x[s:s + 400] += c2
x = bp(x, 300, 4000) * np.linspace(1, 0.4, n)
for _ in range(40):
    s = rng.integers(int(0.35 * SR), n - 800); x[s:s + 800] += lp(rng.standard_normal(800), 900) * env(800, 0.001, 0.01) * rng.uniform(.1, .5)
save('pull', x, 0.4)
# wicker creak
n = int(0.45 * SR); x = np.zeros(n)
for k in range(30):
    s = int(k * 0.011 * SR + rng.integers(0, 120)); 
    if s + 300 < n: x[s:s + 300] += bp(rng.standard_normal(300), 900, 3000) * env(300, 0.0004, 0.004)
save('wicker', x * np.hanning(n), 0.3)
print('ok2')
