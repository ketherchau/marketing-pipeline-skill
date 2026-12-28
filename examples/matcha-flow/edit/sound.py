"""Makes assets/music.wav from scratch, so there is no music licence to clear. Times match script.md."""
import wave

import numpy as np

SR, DUR = 48000, 27.6
n = int(SR * DUR)
t = np.arange(n) / SR
out = np.zeros((n, 2))


def add(at: float, sig: np.ndarray, pan: float = 0.0) -> None:
    i = int(at * SR)
    s = sig[: n - i]
    out[i:i + len(s), 0] += s * (1 - max(pan, 0))
    out[i:i + len(s), 1] += s * (1 + min(pan, 0))


def pluck(f: float, vol: float, d: float = 1.4) -> np.ndarray:
    x = np.arange(int(d * SR)) / SR
    return vol * np.minimum(x / .006, 1) * (np.sin(2*np.pi*f*x) * np.exp(-3.5*x) + .25*np.sin(2*np.pi*3*f*x) * np.exp(-12*x))


def pad(notes: tuple[float, ...], d: float, vol: float) -> np.ndarray:
    x = np.arange(int(d * SR)) / SR
    env = np.minimum(1, np.minimum(x / .8, (d - x) / .8))
    return vol * env * sum(np.sin(2*np.pi*f*x) + .5*np.sin(2*np.pi*f*1.003*x) for f in notes)


G, A, C, D, E = 196.0, 220.0, 261.6, 293.7, 329.6
for at, d, notes in ((2.4, 3.6, (G, D)), (5.4, 6.6, (A, E)), (11.6, 3.4, (A, C)), (14.4, 4.9, (C, E)), (18.8, 4.6, (G, D)), (22.8, 4.8, (G, D))):
    add(at, pad(notes, d, .045))
tune = (D, E, 2*G, 2*A, 2*G, E)
for k in range(30):                                         # rests for the first shot, the doubt and the arrival
    at = 2.6 + k * .8
    if not (11.6 <= at < 14.6 or 19 <= at < 22.8) and at < 26:
        add(at, pluck(tune[k % 6], .09), .35 if k % 2 else -.35)
for at, f in ((5.6, D), (6.8, E), (8.0, 2*G), (9.5, 2*A)):
    add(at, pluck(2 * f, .22))                              # one note per choice
add(11.8, pluck(A / 2, .34, 2.0))
x = np.arange(int(.06 * SR)) / SR
add(16.6, .4 * np.exp(-110 * x) * np.sin(2*np.pi*900*x))   # tap
add(16.75, pluck(1046.5, .22, 1.8))
add(16.87, pluck(1568, .14, 1.8))                          # sent
add(20.3, pluck(G / 2, .40, 2.0))
for f in (G, 2*G, 2*D, 4*G * 1.25):
    add(23, pluck(f, .15, 2.6))
out *= np.minimum(1, (DUR - t) / .6)[:, None]
out *= .7 / np.abs(out).max()
with wave.open("assets/music.wav", "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((out * 32767).astype("<i2").tobytes())
