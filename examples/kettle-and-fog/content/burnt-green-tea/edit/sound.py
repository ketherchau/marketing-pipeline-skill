"""Makes assets/sound.wav from scratch, so there is no music licence to clear. Times match script.md."""
import wave

import numpy as np

SR, DUR = 48000, 15.0
n = int(SR * DUR); t = np.arange(n) / SR; out = np.zeros((n, 2)); rng = np.random.default_rng(7)

def add(at: float, sig: np.ndarray, pan: float = 0.0) -> None:
    i = int(at * SR); s = sig[: n - i]
    out[i:i + len(s), 0] += s * (1 - max(pan, 0)); out[i:i + len(s), 1] += s * (1 + min(pan, 0))

def pluck(f: float, vol: float, d: float = 0.9) -> np.ndarray:
    x = np.arange(int(d * SR)) / SR
    return vol * np.minimum(x / .004, 1) * (np.sin(2*np.pi*f*x) * np.exp(-5*x) + .35*np.sin(2*np.pi*4*f*x) * np.exp(-16*x))

def noise(d: float, lo: float, hi: float, vol: float) -> np.ndarray:
    m = int(d * SR); F = np.fft.rfft(rng.standard_normal(m)); fr = np.fft.rfftfreq(m, 1/SR)
    s = np.fft.irfft(F * np.exp(-((np.log(fr + 1) - np.log((lo*hi)**.5)) / np.log(hi/lo) * 2)**2), m)
    e = np.minimum(1, np.minimum(np.arange(m), np.arange(m)[::-1]) / (.12 * SR))
    return vol * s / np.abs(s).max() * e

beat = .5
minor, major = [220, 261.6, 329.6, 392], [261.6, 329.6, 392, 523.3]     # tense while it boils, open after the switch
for k in range(int(DUR / beat)):
    at = k * beat; tense = at < 5; notes = minor if tense else major
    if at < 14:
        add(at, pluck(notes[(k * 3) % 4], .20), .3 if k % 2 else -.3)
        if k % 2: add(at + .25, pluck(notes[(k + 1) % 4] * 2, .08), -.4)
    if k % 4 == 0 and at < 14: add(at, pluck(notes[0] / 2, .34, 1.6))
add(0, noise(2.6, 900, 5000, .20)); add(2.4, noise(2.7, 150, 900, .34))                       # pour, then rolling boil
for at in rng.uniform(2.5, 4.9, 26): add(at, pluck(rng.uniform(380, 900), .05, .12), rng.uniform(-.6, .6))
x = np.arange(int(.05 * SR)) / SR
add(5.5, .7 * np.exp(-140 * x) * np.sin(2*np.pi*1500*x)); add(5.53, .5 * np.exp(-90 * x) * np.sin(2*np.pi*420*x))  # switch
add(6.0, noise(1.0, 2500, 9000, .10))                                                          # steam from the lid
for k in range(12): add(7.1 + k * .2, .22 * np.exp(-160 * x) * np.sin(2*np.pi*(2100 if k % 2 else 1700)*x))        # timer
add(9.5, pluck(1046.5, .30, 1.8)); add(9.62, pluck(1568, .18, 1.8))                            # ding
add(10.0, noise(1.9, 700, 4200, .20))                                                          # good pour
for f in (261.6, 329.6, 392, 523.3): add(14.0, pluck(f, .18, 1.0))
out *= np.minimum(1, (DUR - t) / .35)[:, None]; out *= .7 / np.abs(out).max()
with wave.open("assets/sound.wav", "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype("<i2").tobytes())
