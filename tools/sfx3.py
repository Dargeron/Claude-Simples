#!/usr/bin/env python3
"""Hearth and cauldron sounds."""
import numpy as np, sys
sys.argv=[sys.argv[0], sys.argv[1]]
exec(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'sfx.py')).read().split('# water pouring loop')[0])

def crackle_pop(scale=1.0):
    m = int(rng.uniform(0.004, 0.02) * SR)
    c = rng.standard_normal(m) * env(m, 0.0003, rng.uniform(0.001, 0.006))
    return hp(c, 900) * scale

# fire loop (12 s): low roar + soft hiss + sparse crackles
n = 12 * SR; t = np.arange(n) / SR
roar = lp(rng.standard_normal(n), 180, 2) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.23 * t) * np.sin(2 * np.pi * 0.11 * t + 1))
hiss = bp(rng.standard_normal(n), 1800, 6000) * 0.05 * (0.6 + 0.4 * np.sin(2 * np.pi * 0.37 * t))
x = roar * 1.4 + hiss
for _ in range(420):
    s = rng.integers(0, n - 2000); c = crackle_pop(rng.uniform(0.05, 0.6) ** 2)
    x[s:s + len(c)] += c * 3
save('fire_loop', x, 0.5, loop=True)
# single bigger crackle bursts
for k in range(3):
    n = int(0.5 * SR); x = np.zeros(n)
    for _ in range(rng.integers(4, 10)):
        s = rng.integers(0, int(0.3 * SR)); c = crackle_pop(rng.uniform(0.3, 1.0))
        x[s:s + len(c)] += c
    save(f'crackle{k + 1}', reverb(x, 0.2), 0.4)
# simmer loop (6 s): many small bubbles
n = 6 * SR; x = lp(rng.standard_normal(n), 400) * 0.08
for _ in range(700):
    s = rng.integers(0, n - 3000); f0 = rng.uniform(250, 600)
    b = chirp(f0, f0 * rng.uniform(1.4, 2.2), rng.uniform(0.02, 0.05), rng.uniform(0.006, 0.015)) * rng.uniform(0.08, 0.35)
    x[s:s + len(b)] += b
save('simmer_loop', lp(x, 2400), 0.5, loop=True)
# rolling boil loop (6 s): low blorps + roar
n = 6 * SR; t = np.arange(n) / SR
x = lp(rng.standard_normal(n), 300) * 0.4 + bp(rng.standard_normal(n), 300, 1400) * 0.12
for _ in range(260):
    s = rng.integers(0, n - 6000); f0 = rng.uniform(110, 260)
    b = chirp(f0, f0 * rng.uniform(1.6, 2.6), rng.uniform(0.05, 0.12), rng.uniform(0.02, 0.05)) * rng.uniform(0.3, 0.8)
    x[s:s + len(b)] += b
save('boil_loop', lp(x, 1800), 0.5, loop=True)
# plop: an herb dropped in the brew
n = int(0.6 * SR); x = chirp(240, 700, 0.12, 0.03) * 0.9
x = np.concatenate([x, np.zeros(n - len(x))])
x += bp(rng.standard_normal(n), 400, 2600) * env(n, 0.002, 0.06) * 0.5
for _ in range(6):
    s = rng.integers(int(0.05 * SR), int(0.3 * SR)); d = chirp(rng.uniform(700, 1200), rng.uniform(1300, 2200), 0.04, 0.01) * 0.2
    x[s:s + len(d)] += d
save('plop', reverb(x, 0.3), 0.4)
# bellows whoosh
n = int(0.55 * SR); t = np.arange(n) / SR
e = np.sin(np.pi * np.clip(t / 0.45, 0, 1)) ** 1.5
x = bp(rng.standard_normal(n), 200, 1600) * e + lp(rng.standard_normal(n), 120) * e * 0.8
save('whoosh', x, 0.3)
# bellows creak open (leather + wood)
n = int(0.5 * SR); t = np.arange(n) / SR
f = 180 + 60 * np.sin(2 * np.pi * 3 * t)
x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.15 * np.sin(np.pi * t / 0.5) ** 2
save('creak', lp(bp(x, 300, 2500), 1800) + bp(rng.standard_normal(n), 2000, 5000) * 0.03 * np.sin(np.pi * t / 0.5), 0.2)
# wooden ladle knocking on iron
n = int(0.45 * SR); t = np.arange(n) / SR
ring = sum(np.sin(2 * np.pi * f * t) * env(n, 0.001, d) * g for f, d, g in ((310, .25, .5), (845, .12, .3), (1630, .07, .2)))
save('knock', reverb(ring + lp(rng.standard_normal(n), 900) * env(n, 0.001, 0.02), 0.3))
# stir swish loop (2 s)
n = 2 * SR; t = np.arange(n) / SR
x = bp(rng.standard_normal(n), 300, 1800) * (0.6 + 0.4 * np.sin(2 * np.pi * 1.0 * t)) * 0.6
for _ in range(60):
    s = rng.integers(0, n - 3000); b = chirp(rng.uniform(300, 600), rng.uniform(700, 1300), 0.04, 0.01) * 0.25
    x[s:s + len(b)] += b
save('swish_loop', x, 0.5, loop=True)
# gurgle loop: a bottle filling (2 s)
n = 2 * SR; x = np.zeros(n)
s = 0
while s < n - 6000:
    f0 = rng.uniform(300, 520)
    b = chirp(f0, f0 * 1.9, rng.uniform(0.05, 0.09), rng.uniform(0.02, 0.04)) * rng.uniform(0.5, 1)
    x[s:s + len(b)] += b; s += int(rng.uniform(0.06, 0.12) * SR)
save('gurgle_loop', lp(x, 2600) + bp(rng.standard_normal(n), 600, 2000) * 0.05, 0.3, loop=True)
# cork in: squeak + pop
n = int(0.4 * SR); t = np.arange(n) / SR
sq = np.sin(2 * np.pi * np.cumsum(np.linspace(900, 1500, n)) / SR) * env(n, 0.01, 0.06) * 0.3
pop = chirp(1600, 500, 0.06, 0.015)
x = sq; x[int(0.08 * SR):int(0.08 * SR) + len(pop)] += pop * 0.9
save('cork', x)
# uncork pop
save('uncork', reverb(np.concatenate([chirp(400, 1400, 0.05, 0.012), np.zeros(int(0.3 * SR))]), 0.25))
# glass clink set down
n = int(0.8 * SR); t = np.arange(n) / SR
ring = sum(np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) * env(n, 0.0005, d) * g for f, d, g in ((2120, .3, .5), (3490, .2, .35), (5260, .12, .25)))
save('clink', reverb(ring + hp(rng.standard_normal(n), 3000) * env(n, 0.0005, 0.004), 0.3), 0.4)
# hiss: brew poured onto embers
n = int(2.2 * SR); t = np.arange(n) / SR
x = hp(rng.standard_normal(n), 2500) * env(n, 0.02, 0.8) + bp(rng.standard_normal(n), 400, 1500) * env(n, 0.01, 0.3) * 0.5
for _ in range(80):
    s = rng.integers(0, n // 2); c = crackle_pop(rng.uniform(0.1, 0.5)); x[s:s + len(c)] += c
save('hiss', x, 0.5)
# log onto the fire: wooden thud + sparks
n = int(0.9 * SR); t = np.arange(n) / SR
thud = lp(rng.standard_normal(n), 250) * env(n, 0.001, 0.06) * 2.2 + np.sin(2 * np.pi * 85 * t) * env(n, 0.001, 0.1)
for _ in range(14):
    s = rng.integers(int(0.05 * SR), int(0.6 * SR)); c = crackle_pop(rng.uniform(0.2, 0.7)); thud[s:s + len(c)] += c
save('logdrop', thud, 0.3)
# virtue waking: a low bell + shimmer (pitch shifted per virtue in game)
n = int(3.2 * SR); t = np.arange(n) / SR
f = 392.0
bell = sum(np.sin(2 * np.pi * f * k * t) * env(n, 0.004, d) * g for k, d, g in ((1, 2.2, .6), (2.0, 1.2, .25), (2.76, .7, .2), (5.4, .3, .1)))
shim = np.zeros(n)
for i, k in enumerate([2, 2.5, 3, 4, 5]):
    s = int((0.12 + i * 0.09) * SR); tt = t[:n - s]
    shim[s:] += np.sin(2 * np.pi * f * k * tt) * env(n - s, 0.003, 0.5) * 0.12
save('wake', reverb(bell + shim, 0.6), 0.6)
# virtue falling asleep: soft descending tone
n = int(1.4 * SR)
x = chirp(660, 330, 1.2, 0.5) * 0.4
x = np.concatenate([x, np.zeros(n - len(x))])
save('sleep', reverb(lp(x, 2000), 0.5), 0.5)
print('ok')
