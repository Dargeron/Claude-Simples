#!/usr/bin/env python3
"""Sounds for the garden, bench and bottling: footsteps, creaks, bellows, water,
soil, seeds, pots, ladle, bottle, cork, sizzle, pendulum, stamp, drip, pestle,
leaves, soft success and fail.  Usage: python3 tools/sfx14.py <out dir>"""
import numpy as np, sys
sys.argv = [sys.argv[0], sys.argv[1]]
exec(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'sfx.py')).read().split('# water pouring loop')[0])
rng = np.random.default_rng(14)

def noise(n): return rng.standard_normal(n)
def tt(n): return np.arange(n) / SR
def pad(x, secs): 
    n = int(secs * SR); y = np.zeros(max(n, len(x))); y[:len(x)] = x; return y
def put(dst, src, at):
    s = int(at * SR)
    if s >= len(dst): return
    e = min(len(dst), s + len(src)); dst[s:e] += src[:e - s]
def tone(f, n, decay, a=0.002, ph=None):
    t = tt(n); return np.sin(2 * np.pi * f * t + (rng.uniform(0, 6.28) if ph is None else ph)) * env(n, a, decay)
def modes(n, spec, a=0.001):
    return sum(tone(f, n, d, a) * g for f, d, g in spec)
def fade_out(x, secs=.08):
    m = int(secs * SR); x = x.copy(); x[-m:] *= np.linspace(1, 0, m) ** 2; return x
def smooth(n, k=400):  # slowly varying random 0..1 curve
    c = lp(noise(n), k / 20.0 if False else 30); c = c / (np.max(np.abs(c)) + 1e-9); return 0.5 + 0.5 * c

# ---- 1. footsteps on old boards, soft leather shoe
for i in range(4):
    n = int(0.32 * SR); x = np.zeros(n)
    f0 = rng.uniform(70, 105); hl = rng.uniform(0.8, 1.2)
    heel = lp(noise(n), rng.uniform(240, 340)) * env(n, 0.002, 0.045) * 2.2 + tone(f0, n, 0.07, 0.001, 0) * 1.0
    heel += bp(noise(n), 1200, 2800) * env(n, 0.0008, 0.006) * 0.25      # the leather's small click
    board = modes(n, [(rng.uniform(150, 190), .09, .25), (rng.uniform(310, 380), .06, .12)])   # hollow board under it
    x += (heel + board * 0.6) * hl
    toe_at = rng.uniform(0.085, 0.12); m = int(0.15 * SR)
    toe = lp(noise(m), 260) * env(m, 0.003, 0.03) * 1.1 + tone(f0 * 1.2, m, 0.04, .002, 0) * .4
    put(x, toe * 0.55, toe_at)
    save(f'step_wood_{i + 1}', lp(x, 1600), 0.15)

# ---- 2. board creaks: stick-slip friction through wood resonances
def creak(dur, f_a, f_b, formants, wobble):
    n = int(dur * SR); t = tt(n)
    f = np.geomspace(f_a, f_b, n) * (1 + wobble * lp(noise(n), 18))
    f = np.clip(f, 20, 600)
    ph = np.cumsum(f) / SR; saw = 2 * (ph % 1) - 1
    pulses = saw ** 3 * 0.5 + saw * 0.5 + noise(n) * 0.12 * (np.abs(saw) > 0.9)
    y = sum(bp(pulses, lo, hi) * g for lo, hi, g in formants)
    a = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.5 * (0.7 + 0.3 * smooth(n))
    return y * a
save('board_creak_1', creak(0.5, 95, 62, [(250, 600, 1), (700, 1300, .8), (1500, 2300, .25)], 0.10), 0.2)
save('board_creak_2', creak(0.38, 130, 175, [(350, 800, 1), (900, 1700, .7), (1900, 2800, .2)], 0.14), 0.2)

# ---- 3. bellows: leather creak and a puff of air
def leather(n, f_a, f_b, w=0.1):
    return creak(n / SR, f_a, f_b, [(300, 700, .8), (900, 1500, .5)], w)
n = int(0.75 * SR); t = tt(n); sw = np.sin(np.pi * np.clip(t / 0.75, 0, 1)) ** 1.6
air = bp(noise(n), 500, 3200) * sw ** 1.2 * (0.8 + 0.2 * smooth(n)) + lp(noise(n), 350) * sw * 0.8
x = air * 1.0 + leather(n, 85, 60) * 0.55 * np.minimum(1, t / 0.1)
x += bp(noise(n), 1800, 5000) * np.exp(-((t - 0.1) / 0.05) ** 2) * 0.15        # nozzle edge
save('bellows_out', x, 0.2)
n = int(0.9 * SR); t = tt(n); sw = np.sin(np.pi * np.clip(t / 0.9, 0, 1)) ** 1.3
air = bp(noise(n), 300, 1800) * sw * 0.55 + lp(noise(n), 260) * sw * 0.5
x = air + leather(n, 55, 80, .12) * 0.35 + 0.0
x[:int(0.04 * SR)] *= np.linspace(0, 1, int(0.04 * SR))
save('bellows_in', x, 0.2)

# ---- 4. water poured on soil, seamless 2 s loop (save() crossfades the 0.25 s tail)
n = int(2.25 * SR); t = tt(n)
w = bp(noise(n), 700, 4800) * (0.55 + 0.2 * smooth(n)) + lp(noise(n), 250) * 0.5
w = w * 0.8 + bp(noise(n), 2500, 7000) * 0.12 * (0.5 + smooth(n))                   # fine rain from the rose
for _ in range(60):
    s = rng.integers(0, n - 3000); b = chirp(rng.uniform(500, 1000), rng.uniform(1000, 1900), 0.04, 0.009) * rng.uniform(.06, .22)
    w[s:s + len(b)] += b
# soil patter: soft thumps
for _ in range(45):
    s = rng.integers(0, n - 2000); m = 1400
    w[s:s + m] += lp(noise(m), 500) * env(m, .001, .008) * rng.uniform(.3, .8)
save('water_pour_loop', w, 0.35, loop=True)

# ---- 5. dipping a can in a water butt: splash, gulping fill, slosh
n = int(1.3 * SR); x = np.zeros(n)
put(x, bp(noise(int(.35 * SR)), 250, 3500) * env(int(.35 * SR), .004, .08) * 1.0 + pad(chirp(300, 800, .12, .03), .35) * .3, 0.0)
m = int(0.8 * SR); t = tt(m); g = np.zeros(m)
for k in range(14):                                      # glugs, getting higher as the can fills
    p = k / 14; s = int((k * 0.05 + rng.uniform(0, .02)) * SR)
    b = chirp(180 + 300 * p, 300 + 700 * p, .06, .02) * rng.uniform(.4, .9)
    if s + len(b) < m: g[s:s + len(b)] += b
g += bp(noise(m), 300, 2200) * np.minimum(1, t / .05) * np.exp(-t / .6) * .35
put(x, g, 0.18)
put(x, lp(noise(int(.3 * SR)), 700) * env(int(.3 * SR), .01, .08) * .3 * np.sin(np.linspace(0, 6 * np.pi, int(.3 * SR))) ** 2, 0.95)
save('water_fill', reverb(x, 0.15), 0.4)

# ---- 6. soil pat: seed pressed, two pats
n = int(0.4 * SR); x = np.zeros(n)
for at, gain in ((0, 1), (0.13, .7)):
    m = int(.15 * SR); put(x, (lp(noise(m), 700) * env(m, .002, .03) * 1.6 + tone(110, m, .045, .001, 0) * .5 + bp(noise(m), 1500, 4000) * env(m, .001, .01) * .12) * gain, at)
save('soil_pat', lp(x, 2500), 0.15)

# ---- 7. seeds shaken in a paper twist
n = int(0.9 * SR); t = tt(n); x = np.zeros(n)
for c0 in (0.05, 0.28, 0.5):
    for _ in range(int(rng.integers(14, 22))):
        s = c0 + abs(rng.normal(0, 0.06)) + rng.uniform(0, .04); m = 500
        tick = bp(noise(m), 2500, 7500) * env(m, .0003, rng.uniform(.0012, .003)) * rng.uniform(.25, 1)
        put(x, tick, s)
    sw = np.exp(-((t - c0 - .06) / .06) ** 2)
    x += bp(noise(n), 1200, 5000) * sw * .22                                         # paper crinkle
save('seed_rattle', x * (np.exp(-t / .7)), 0.3)

# ---- 8. clay pot set on wood
n = int(0.5 * SR); x = lp(noise(n), 260) * env(n, .001, .03) * 2.0 + tone(100, n, .05, .001, 0) * .9
x += modes(n, [(430, .09, .45), (910, .06, .3), (1480, .04, .18)])
x += bp(noise(n), 1500, 3500) * env(n, .0005, .004) * .2
save('pot_set', x, 0.2)

# ---- 9. metal can set on wood (thinner, brighter and longer than clunk)
n = int(0.8 * SR); x = lp(noise(n), 300) * env(n, .001, .025) * 1.4 + tone(130, n, .04, .001, 0) * .5
x += modes(n, [(690, .22, .5), (1190, .16, .4), (1760, .12, .3), (2630, .08, .2), (3490, .05, .12)])
x += bp(noise(n), 2500, 6000) * env(n, .0005, .004) * .25
save('can_set', x, 0.25)

# ---- 10. ladle dipped in thick brew
n = int(0.9 * SR); x = np.zeros(n)
put(x, lp(noise(int(.2 * SR)), 500) * env(int(.2 * SR), .008, .05) * .7, 0.0)         # surface sliding in
for at, f, g in ((0.08, 140, 1.0), (0.2, 190, .7), (0.33, 120, .55), (0.5, 160, .3)):
    m = int(.2 * SR); b = chirp(f, f * 2.1, .18, .06)[:m] * g
    put(x, pad(b, .2) + lp(noise(m), 600) * env(m, .002, .02) * .3 * g, at)
put(x, tone(95, int(.4 * SR), .1) * .6, 0.06)                                           # ladle knock
save('ladle_dip', reverb(lp(x, 1800), 0.2), 0.3)

# ---- 11. bottle filling: air-column pitch rises as it fills
n = int(1.2 * SR); t = tt(n); p = t / 1.2
f = 330 / np.sqrt(1 - 0.88 * p)
ph = 2 * np.pi * np.cumsum(f * (1 + 0.012 * lp(noise(n), 25))) / SR
fl = 0.55 + 0.45 * smooth(n)
x = (np.sin(ph) + 0.35 * np.sin(2 * ph + 1) * np.exp(-p * 1.5)) * fl * (0.35 + 0.65 * p ** .4) * 0.5
x += bp(noise(n), 800, 3500) * 0.28 * (0.6 + 0.4 * smooth(n)) + lp(noise(n), 400) * .12
x *= np.minimum(1, t / .03) * np.minimum(1, (1.2 - t) / .05 + 0.0)
x += bp(noise(n), 3000, 8000) * np.exp(-t / .02) * .1
save('bottle_fill', fade_out(reverb(x, 0.12), .06), 0.25)

# ---- 12. cork pushed in: squeak, then a hollow thud
n = int(0.5 * SR); x = np.zeros(n)
m = int(0.2 * SR); t = tt(m); f = np.linspace(1500, 2600, m) * (1 + .05 * lp(noise(m), 60))
sq = np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.5 + 0.5 * np.sin(2 * np.pi * 70 * t)) ** 1.5 * np.sin(np.pi * t / .2) + bp(noise(m), 1500, 3500) * .12 * np.sin(np.pi * t / .2)
put(x, sq * .5, 0)
m = int(.3 * SR); th = lp(noise(m), 380) * env(m, .001, .03) * 1.6 + tone(150, m, .06, .001, 0) * .9 + modes(m, [(420, .09, .5), (800, .05, .2)]) 
put(x, th, 0.2)
save('cork_in', x, 0.15)

# ---- 13. sizzle
n = int(0.5 * SR); t = tt(n); x = np.zeros(n)
base = bp(noise(n), 3500, 10000) * np.exp(-t / .16) * np.minimum(1, t / .004) * .45
for _ in range(40):
    s = int(abs(rng.exponential(.1)) * SR); 
    if s < n - 300: x[s:s + 300] += noise(300) * env(300, .0002, .001) * rng.uniform(.3, 1.4)
x = base * (0.5 + 0.5 * (noise(n) > 0.4)) + hp(x, 2500) * np.exp(-t / .22) + bp(noise(n), 1500, 4000) * np.exp(-t / .05) * .3
save('sizzle', x, 0.4)

# ---- 14. pendulum tick and tock
for name, f in (('pendulum_tick', 1.0), ('pendulum_tock', 0.72)):
    n = int(0.14 * SR); x = bp(noise(n), 1500 * f, 3500 * f) * env(n, .0003, .005) + tone(1750 * f, n, .014, .0005, 0) * .7 + tone(850 * f, n, .03, .0005, 0) * .5 + tone(330 * f, n, .035, .0005, 0) * .3
    save(name, x, 0.1)

# ---- 15. brass token struck in a press
n = int(1.2 * SR); x = lp(noise(n), 400) * env(n, .001, .02) * 1.6 + tone(85, n, .06, .001, 0) * .8
x += modes(n, [(1180, .55, .5), (2480, .35, .4), (3850, .22, .25), (5300, .12, .12), (890, .4, .3)])
x += bp(noise(n), 2500, 8000) * env(n, .0004, .006) * .35
save('stamp', fade_out(reverb(x, 0.12), .15), 0.3)

# ---- 16. drip_2: another drop in glass, lower and with a flask ring
n = int(0.7 * SR); x = np.zeros(n)
put(x, chirp(820, 1900, .08, .016) * .9, 0)
put(x, modes(int(.4 * SR), [(2150, .06, .15), (3300, .04, .08)]), 0.01)
put(x, chirp(500, 1100, .05, .012) * .12, 0.17)                                         # the small echo drop
save('drip_2', reverb(x, 0.45), 0.35)

# ---- 17. pestle grinding in a stone mortar, 1.5 s loop (three strokes)
n = int(1.75 * SR); t = tt(n)
stroke = 0.55 + 0.45 * np.sin(2 * np.pi * 2.0 * t) ** 2 * (0.7 + 0.3 * np.sin(2 * np.pi * 1.0 * t))
g = bp(noise(n), 700, 3800) * stroke * 0.8 + lp(noise(n), 260) * stroke * 1.0
for _ in range(220):
    s = rng.integers(0, n - 400); g[s:s + 400] += bp(noise(400), 1500, 6000) * env(400, .0003, .003) * rng.uniform(.2, 1) * stroke[s]
g += bp(noise(n), 3000, 8000) * .08 * stroke
for k in range(3):                                  # the stone's shuddering at each turn
    s = int(k * 0.5 * SR); m = 3000; g[s:s + m] += lp(noise(m), 200) * env(m, .005, .04) * .4
save('pestle_grind_loop', g, 0.3, loop=True)

# ---- 18. leaves brushed
n = int(0.45 * SR); t = tt(n); x = np.zeros(n)
for _ in range(34):
    s = rng.integers(0, n - 700); c = bp(noise(700), 1200, 7000) * env(700, .0008, rng.uniform(.002, .006)); x[s:s + 700] += c * rng.uniform(.15, .8)
sw = np.sin(np.pi * t / .45) ** 1.2
x = x * sw + bp(noise(n), 1500, 6000) * sw * .15 + lp(noise(n), 500) * sw * .08
save('leaf_rustle', x, 0.4)

# ---- 19. soft success and soft fail
n = int(1.6 * SR); x = np.zeros(n)
put(x, lp(noise(int(.1 * SR)), 700) * env(int(.1 * SR), .001, .02) * .8 + tone(210, int(.1 * SR), .03, .001, 0) * .5 + modes(int(.1 * SR), [(620, .03, .25)]), 0)  # wooden knock
for at, f, g in ((0.05, 784.0, 1.0), (0.2, 1174.7, .8)):   # struck glass, a fifth apart
    m = int(1.3 * SR)
    put(x, modes(m, [(f, .5, 1), (f * 2.32, .25, .35), (f * 4.1, .12, .15), (f * .5, .3, .15)], a=.0015) * g * .5, at)
save('success_chime_soft', reverb(lp(x, 6000), 0.35), 0.4)
n = int(0.8 * SR); t = tt(n); x = lp(noise(n), 220) * env(n, .003, .07) * 2.0 + tone(65, n, .1, .002, 0) * 1.0
fz = hp(noise(n), 2500) * np.exp(-t / .22) * np.minimum(1, (t - .04).clip(0) / .05) * .22
for _ in range(25):
    s = int(rng.uniform(.04, .5) * SR); 
    if s < n - 200: fz[s:s + 200] += chirp(rng.uniform(900, 2500), rng.uniform(2500, 4000), .02, .005)[:200] * .12 * np.exp(-s / SR / .3)
x += fz; x += bp(noise(n), 300, 900) * env(n, .01, .08) * .2
save('fail_thud_soft', lp(x, 7000), 0.2)
print('ok')
