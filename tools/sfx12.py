#!/usr/bin/env python3
import numpy as np, sys
sys.argv=[sys.argv[0], sys.argv[1]]
exec(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'sfx.py')).read().split('# water pouring loop')[0])
# thunder: a crack (near) or none (far), then a long rolling rumble
def thunder(dur, crack, seed):
    r = np.random.default_rng(seed)
    n = int(dur * SR); t = np.arange(n) / SR
    rum = lp(r.standard_normal(n), 120, 3) * 3.0 + lp(r.standard_normal(n), 400) * 0.6
    # rolling: several swells, decaying
    sw = np.zeros(n)
    for k in range(r.integers(4, 7)):
        c = r.uniform(0.1, dur * 0.7); w = r.uniform(0.3, 1.2)
        sw += np.exp(-((t - c) / w) ** 2) * r.uniform(0.4, 1.0)
    env_ = sw * np.exp(-t / (dur * 0.45))
    x = rum * env_
    if crack:
        m = int(0.35 * SR); tt = np.arange(m) / SR
        cr = hp(r.standard_normal(m), 900) * np.exp(-tt / 0.06) * 1.8 + bp(r.standard_normal(m), 150, 1500) * np.exp(-tt / 0.15) * 1.2
        x[:m] += cr
    x *= np.minimum(1.0, t / 0.02)
    return reverb(x, 0.5)
save('thunder1', thunder(5.5, True, 11), 0.6)
save('thunder2', thunder(6.5, False, 23), 0.6)
print('ok')
