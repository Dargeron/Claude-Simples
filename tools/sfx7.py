#!/usr/bin/env python3
import numpy as np, sys
sys.argv=[sys.argv[0], sys.argv[1]]
exec(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'sfx.py')).read().split('# water pouring loop')[0])
# fizz: a rush of tiny bubbles rising in pitch
n = int(1.6 * SR); x = np.zeros(n); t = np.arange(n) / SR
for _ in range(500):
    s = int(rng.beta(1.2, 3.0) * (n - 3000)); f0 = rng.uniform(1200, 3500)
    b = chirp(f0, f0 * 1.6, 0.012, 0.004) * rng.uniform(0.1, 0.4)
    x[s:s + len(b)] += b
x += hp(rng.standard_normal(n), 4000) * env(n, 0.01, 0.5) * 0.25
save('fizz', reverb(x, 0.3), 0.5)
print('ok')
