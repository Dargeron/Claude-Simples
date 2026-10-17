#!/usr/bin/env python3
import numpy as np, sys
sys.argv=[sys.argv[0], sys.argv[1]]
exec(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'sfx.py')).read().split('# water pouring loop')[0])
# three knocks on a heavy wooden door
n = int(1.4 * SR); x = np.zeros(n)
for k, tt in enumerate([0.0, 0.26, 0.5]):
    m = int(0.25 * SR); t = np.arange(m) / SR
    knock = lp(rng.standard_normal(m), 600) * env(m, 0.0006, 0.03) * 2.0 + np.sin(2 * np.pi * 120 * t) * env(m, 0.001, 0.06) + np.sin(2 * np.pi * 240 * t) * env(m, 0.001, 0.03) * 0.4
    s = int(tt * SR); x[s:s + m] += knock * (1.0 - k * 0.1)
save('knock_door', reverb(x, 0.45), 0.4)
# coins dropped into a wooden bowl
n = int(1.2 * SR); x = np.zeros(n); t = np.arange(n) / SR
for i in range(6):
    s = int((0.04 + i * 0.07 + rng.uniform(0, 0.03)) * SR); m = int(0.3 * SR); tt = np.arange(m) / SR
    f = rng.uniform(2800, 4200)
    ring = (np.sin(2 * np.pi * f * tt) + 0.5 * np.sin(2 * np.pi * f * 1.48 * tt)) * env(m, 0.0005, 0.06) * 0.5
    ring += hp(rng.standard_normal(m), 3000) * env(m, 0.0003, 0.004)
    x[s:s + m] += ring
save('coins', reverb(x, 0.25), 0.5)
print('ok')
