#!/usr/bin/env python3
import numpy as np, sys
sys.argv=[sys.argv[0], sys.argv[1]]
exec(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'sfx.py')).read().split('# water pouring loop')[0])
# bees about a skep on a warm day: a soft many-voiced hum that swells and
# fades, as a loop
dur = 6.0
n = int(dur * SR); t = np.arange(n) / SR
x = np.zeros(n)
for k in range(9):
    f0 = rng.uniform(190, 260)
    wob = 1.0 + 0.03 * np.sin(2 * np.pi * rng.uniform(0.3, 1.1) * t + rng.uniform(0, 6.28))
    ph = 2 * np.pi * np.cumsum(f0 * wob) / SR
    saw = 2.0 * ((ph / (2 * np.pi)) % 1.0) - 1.0
    near = 0.3 + 0.7 * np.sin(2 * np.pi * (t / dur) * rng.integers(1, 3) + rng.uniform(0, 6.28)) ** 2
    x += saw * near
x = lp(x, 1200)
x = hp(x, 120)
x *= 0.8 + 0.2 * np.sin(2 * np.pi * t / dur)
# loop seam: crossfade the ends
fade = int(0.5 * SR)
w = np.linspace(0, 1, fade)
x[:fade] = x[:fade] * w + x[-fade:] * (1 - w)
x = x[:-fade]
save('bees_loop', x, 0.12)
print('ok')
