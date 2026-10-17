#!/usr/bin/env python3
"""A small layered score for the workshop: four loops of the same length that
can be faded in and out independently. D dorian, slow, warm."""
import numpy as np, sys
sys.argv=[sys.argv[0], sys.argv[1]]
exec(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'sfx.py')).read().split('# water pouring loop')[0])
BPM = 66
BEAT = 60.0 / BPM
BARS = 16
LEN = BARS * 4 * BEAT
N = int(LEN * SR)
def midi(m): return 440.0 * 2 ** ((m - 69) / 12)
# chords per 2 bars: Dm7, Cmaj7/E, Bbmaj7, C, Dm7, Am7, Bbmaj7, C
CH = [[50, 57, 60, 65], [52, 55, 60, 64], [46, 53, 57, 62], [48, 55, 60, 64],
      [50, 57, 60, 65], [45, 52, 55, 60], [46, 53, 57, 62], [48, 55, 59, 64]]
t_all = np.arange(N) / SR

def tone(f, dur, kind='pad', amp=1.0):
    n = int(dur * SR); t = np.arange(n) / SR
    if kind == 'pad':
        w = sum(np.sin(2 * np.pi * f * k * t + k) / k ** 1.6 for k in range(1, 6))
        w *= 1 + 0.004 * np.sin(2 * np.pi * 4.5 * t)
        e = np.minimum(1, t / 1.6) * np.minimum(1, (dur - t) / 1.8).clip(0, 1)
    elif kind == 'harp':
        w = sum(np.sin(2 * np.pi * f * k * t) * np.exp(-t * (1.5 + k * 1.2)) / k for k in range(1, 7))
        e = np.minimum(1, t / 0.004)
    elif kind == 'flute':
        vib = 1 + 0.006 * np.sin(2 * np.pi * 5.2 * t) * np.minimum(1, t / 0.6)
        ph = 2 * np.pi * np.cumsum(f * vib) / SR
        w = np.sin(ph) + 0.18 * np.sin(2 * ph) + 0.06 * np.sin(3 * ph)
        w += bp(rng.standard_normal(n), f * 0.8, f * 3.5) * 0.04
        e = np.minimum(1, t / 0.18) * np.minimum(1, (dur - t) / 0.35).clip(0, 1)
    else:  # bell
        w = sum(np.sin(2 * np.pi * f * k * t) * np.exp(-t * d) * g for k, d, g in ((1, 1.2, 1), (2.76, 2.5, .4), (5.4, 5, .2)))
        e = np.minimum(1, t / 0.002)
    return w * e * amp

def place(buf, start, sig):
    s = int(start * SR) % N
    end = s + len(sig)
    if end <= N:
        buf[s:end] += sig
    else:
        buf[s:] += sig[:N - s]; buf[:end - N] += sig[N - s:]

pad = np.zeros(N); harp = np.zeros(N); flute = np.zeros(N); bells = np.zeros(N)
for i, ch in enumerate(CH):
    t0 = i * 8 * BEAT
    for m in ch:
        place(pad, t0, tone(midi(m), 8 * BEAT + 1.6, 'pad', 0.18))
    # harp: a slow rolling arpeggio, two octaves
    notes = ch + [m + 12 for m in ch]
    for k in range(16):
        m = notes[[0, 2, 4, 5, 3, 6, 7, 5, 1, 4, 6, 7, 5, 3, 2, 4][k]]
        place(harp, t0 + k * BEAT * 0.5, tone(midi(m + 12), 2.5, 'harp', 0.22 * (0.8 + 0.2 * (k % 4 == 0))))
# flute: a simple modal line
MEL = [(74, 2), (72, 1), (69, 1), (72, 3), (74, 1), (77, 2), (76, 2), (74, 4),
       (72, 2), (74, 1), (76, 1), (77, 3), (76, 1), (74, 2), (72, 2), (69, 4),
       (69, 2), (72, 2), (74, 3), (72, 1), (70, 2), (69, 2), (67, 4),
       (69, 2), (70, 1), (72, 1), (74, 4), (76, 2), (77, 2), (74, 4)]
pos = 0.0
for m, d in MEL:
    place(flute, pos * BEAT, tone(midi(m), d * BEAT * 0.98, 'flute', 0.16))
    pos += d
# bells: sparse, on the chord tones, for when something wakes
for i, ch in enumerate(CH):
    t0 = i * 8 * BEAT
    for k, beat in enumerate([0, 3, 5.5]):
        place(bells, t0 + beat * BEAT, tone(midi(ch[(k + i) % 4] + 24), 4.0, 'bell', 0.1))

def finish(name, x, rv=0.6):
    x = reverb(x, rv)
    x = lp(x, 7000)
    peak = np.max(np.abs(x)) or 1
    x = x / peak * 0.8
    st = np.stack([x, x], 1)
    d = int(0.013 * SR); st[:, 1] = np.concatenate([x[-d:], x[:-d]])
    pcm = (st * 32767).astype('<i2').tobytes()
    import subprocess
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 's16le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'libvorbis', '-q:a', '4', f'{OUT}/{name}.ogg'], input=pcm, check=True)
finish('music_pad', pad, 0.8)
finish('music_harp', harp, 0.6)
finish('music_flute', flute, 0.7)
finish('music_bells', bells, 0.9)
print('ok', LEN)
