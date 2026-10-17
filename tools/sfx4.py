#!/usr/bin/env python3
"""Workbench sounds: grinding, crunching, chopping, pages, pen."""
import numpy as np, sys
sys.argv=[sys.argv[0], sys.argv[1]]
exec(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'sfx.py')).read().split('# water pouring loop')[0])
# stone grinding loop (3 s): gritty scraping with a slow circular swell
n = 3 * SR; t = np.arange(n) / SR
grit = bp(rng.standard_normal(n), 900, 5000) * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 0.66 * t)))
for _ in range(500):
    s = rng.integers(0, n - 400); c = rng.standard_normal(300) * env(300, 0.0003, 0.002)
    grit[s:s + 300] += hp(c, 1500) * rng.uniform(0.2, 1.0)
low = lp(rng.standard_normal(n), 260) * 0.6 * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 0.66 * t)))
save('grind_loop', grit * 0.5 + low, 0.4, loop=True)
# crunch: leaves breaking under the pestle
n = int(0.3 * SR); x = np.zeros(n)
for _ in range(30):
    s = rng.integers(0, n - 800); c = rng.standard_normal(600) * env(600, 0.0003, 0.004)
    x[s:s + 600] += bp(c, 800, 6000) * rng.uniform(0.3, 1.0)
x += lp(rng.standard_normal(n), 300) * env(n, 0.002, 0.04) * 0.5
save('crunch', x, 0.3)
# chop: knife through leaves onto wood
n = int(0.35 * SR); t = np.arange(n) / SR
thock = lp(rng.standard_normal(n), 900) * env(n, 0.0008, 0.025) * 1.6 + np.sin(2 * np.pi * 210 * t) * env(n, 0.001, 0.04) * 0.8
slice_ = bp(rng.standard_normal(n), 2500, 8000) * env(n, 0.0005, 0.01) * 0.6
save('chop', thock + slice_)
# page turn / book thump
n = int(0.6 * SR); t = np.arange(n) / SR
e = np.sin(np.pi * np.clip(t / 0.35, 0, 1)) ** 2
x = bp(rng.standard_normal(n), 1200, 7000) * e * 0.6 + lp(rng.standard_normal(n), 200) * env(n, 0.002, 0.05) * 0.8
save('page', x, 0.4)
# pen scratching loop (2 s)
n = 2 * SR; t = np.arange(n) / SR
x = bp(rng.standard_normal(n), 2500, 9000) * (0.4 + 0.6 * np.abs(np.sin(2 * np.pi * 2.3 * t) * np.sin(2 * np.pi * 0.7 * t + 1)))
for _ in range(120):
    s = rng.integers(0, n - 300); c = rng.standard_normal(200) * env(200, 0.0002, 0.0015)
    x[s:s + 200] += hp(c, 3000) * rng.uniform(0.2, 0.8)
save('scratch_loop', x * 0.6, 0.2, loop=True)
print('ok')
