#!/usr/bin/env python3
import numpy as np, sys
sys.argv=[sys.argv[0], sys.argv[1]]
exec(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'sfx.py')).read().split('# water pouring loop')[0])
# a sip from the ladle: a little slurp and a swallow
n = int(0.9 * SR); t = np.arange(n) / SR
e = np.sin(np.pi * np.clip(t / 0.35, 0, 1)) ** 2
slurp = bp(rng.standard_normal(n), 900, 4200) * e * (0.6 + 0.4 * np.sin(2 * np.pi * 30 * t))
gulp = chirp(260, 140, 0.12, 0.05) * 0.9
s = int(0.5 * SR); slurp[s:s + len(gulp)] += gulp
save('sip', reverb(slurp * 0.7, 0.2), 0.2)
print('ok')
