"""Makes assets/sound.wav from scratch, so there is no music licence to clear. Times match script.md."""
import wave

import numpy as np

SR, DUR = 48000, 21.0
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
for at, d, notes in ((0, 5.8, (G, D)), (5, 3.8, (A, E)), (8, 4.3, (A, C)), (11.5, 5.3, (C, E)), (16, 5, (G, D))):
    add(at, pad(notes, d, .045))
tune = (D, E, 2*G, 2*A, 2*G, E)                             # a slow, sparse line; it rests while C is the question
for k in range(26):
    at = k * .75
    if not 8 <= at < 11.5:
        add(at, pluck(tune[k % 6], .10), .35 if k % 2 else -.35)
for k, f in enumerate((D, E, 2*G, 2*A)):
    add(2.6 + k * .9, pluck(2 * f, .24))                    # one note per card
add(0, pluck(G / 2, .32, 2.2))
add(9.8, pluck(A / 2, .36, 2.0))                            # the sender turns out to be AI
x = np.arange(int(.06 * SR)) / SR
add(14.2, .5 * np.exp(-110 * x) * np.sin(2*np.pi*900*x))   # tap
add(14.5, pluck(1046.5, .24, 1.8))
add(14.62, pluck(1568, .15, 1.8))                          # sent
add(16.2, pluck(G / 2, .40, 2.0))
for f in (G, 2*G, 2*D, 4*G * 1.25):
    add(18.2, pluck(f, .16, 2.6))
out *= np.minimum(1, (DUR - t) / .5)[:, None]
out *= .7 / np.abs(out).max()
with wave.open("assets/sound.wav", "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((out * 32767).astype("<i2").tobytes())
