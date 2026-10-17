#!/usr/bin/env python3
import numpy as np, sys
sys.argv=[sys.argv[0], sys.argv[1]]
exec(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'sfx.py')).read().split('# water pouring loop')[0])
# a cat's purr: a low buzz at ~26 pulses a second, louder on the in-breath
dur = 3.4
n = int(dur * SR); t = np.arange(n) / SR
breath = 0.55 + 0.45 * np.sin(2 * np.pi * t / 1.7 - 1.2) ** 2
inbreath = (np.sin(2 * np.pi * t / 1.7) > 0).astype(float)
rate = 25.0 + 2.0 * inbreath
ph = 2 * np.pi * np.cumsum(rate) / SR
pulse = np.maximum(0.0, np.sin(ph)) ** 3
noise = lp(rng.standard_normal(n), 900) + 0.5 * lp(rng.standard_normal(n), 250)
x = pulse * noise * breath
x += 0.25 * np.sin(2 * np.pi * 52 * t) * pulse * breath
x = hp(x, 35)
x *= np.minimum(1.0, t / 0.25) * np.minimum(1.0, (dur - t) / 0.5)
save('purr', x, 0.2)
print('ok')
