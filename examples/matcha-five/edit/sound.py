"""Makes assets/music.wav from scratch, so there is no music licence to clear. Times match index.html."""
import wave

import numpy as np

SR, DUR = 48000, 23.4
n = int(SR * DUR)
t = np.arange(n) / SR
out = np.zeros((n, 2))


def add(at: float, sig: np.ndarray, pan: float = 0.0) -> None:
    i = int(at * SR)
    s = sig[: n - i]
    out[i:i + len(s), 0] += s * (1 - max(pan, 0))
    out[i:i + len(s), 1] += s * (1 + min(pan, 0))


def pluck(f: float, vol: float, d: float = 1.6) -> np.ndarray:
    x = np.arange(int(d * SR)) / SR
    return vol * np.minimum(x / .006, 1) * (np.sin(2*np.pi*f*x) * np.exp(-3.2*x) + .25*np.sin(2*np.pi*3*f*x) * np.exp(-12*x))


def pad(notes: tuple[float, ...], d: float, vol: float) -> np.ndarray:
    x = np.arange(int(d * SR)) / SR
    env = np.minimum(1, np.minimum(x / .5, (d - x) / .5))
    return vol * env * sum(np.sin(2*np.pi*f*x) + .5*np.sin(2*np.pi*f*1.003*x) for f in notes)


G, A, C, D, E = 196.0, 220.0, 261.6, 293.7, 329.6
SCALE = (G, A, C, D, E)                                      # one step up per system, resolved at the swirl
for k, f in enumerate(SCALE):
    at = 2.4 + 2.4 * k
    add(at, pad((f / 2, f), 2.6, .05))
    add(at, pluck(2 * f, .24))
    for j in range(1, 6):                                    # a light pulse that gets busier each time
        if j % 2 == 0 or k > 1:
            add(at + .4 * j, pluck(2 * SCALE[(k + j) % 5], .05 + .008 * k), .4 if j % 2 else -.4)
add(14.4, pad((G / 2, G, D, 2 * G), 6.4, .05))
for f in (G, D, 2 * G, 2.5 * G, 3 * G):
    add(14.4, pluck(f, .15, 3.0))
for j in range(8):
    add(15.2 + .6 * j, pluck(2 * SCALE[(3 * j) % 5], .06), .4 if j % 2 else -.4)
add(20.4, pluck(2 * D, .2, 2.4))                             # left hanging, so the loop answers it
out *= np.minimum(1, (DUR - t) / .3)[:, None]
out *= .7 / np.abs(out).max()
with wave.open("assets/music.wav", "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((out * 32767).astype("<i2").tobytes())
