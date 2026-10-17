#!/usr/bin/env python3
import numpy as np, sys
sys.argv=[sys.argv[0], sys.argv[1]]
exec(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'sfx.py')).read().split('# water pouring loop')[0])
dur = 16.0
n = int(dur * SR); t = np.arange(n) / SR
# a brook over stones: a soft rush, and a great many little bubbles
rush = bp(rng.standard_normal(n), 250, 2600) * (0.55 + 0.25 * np.sin(2 * np.pi * t / 5.3) + 0.15 * np.sin(2 * np.pi * t / 1.9 + 2.0))
rush += lp(rng.standard_normal(n), 180) * 0.6
x = rush * 0.22
count = int(dur * 55)
for i in range(count):
    st = rng.uniform(0, dur - 0.08)
    f0 = rng.uniform(450, 1900) * (1.0 if rng.random() < 0.7 else 0.6)
    tau = rng.uniform(0.008, 0.03)
    m = int(min(0.09, tau * 5) * SR)
    tt = np.arange(m) / SR
    f = f0 * (1.0 + 0.6 * tt / (tau * 5))
    seg = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / tau) * rng.uniform(0.05, 0.22)
    a = int(st * SR)
    if a + m < n:
        x[a:a + m] += seg
# clusters: where the water tumbles over a stone, a burst of bubbles
for c in range(int(dur * 2.2)):
    ct = rng.uniform(0, dur - 0.5)
    for k in range(rng.integers(5, 12)):
        st = ct + rng.uniform(0, 0.35)
        f0 = rng.uniform(700, 2400)
        tau = rng.uniform(0.006, 0.02)
        m = int(tau * 5 * SR)
        tt = np.arange(m) / SR
        f = f0 * (1.0 + 0.8 * tt / (tau * 5))
        a = int(st * SR)
        if a + m < n:
            x[a:a + m] += np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / tau) * rng.uniform(0.08, 0.2)
save('brook_loop', reverb(hp(x, 120), 0.25), 0.7, loop=True)
print('ok')
