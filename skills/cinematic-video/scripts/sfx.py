#!/usr/bin/env python3
"""Synthesise a sound-effects track from a cue list. No samples, so no licence question.

Cue file (JSON): {"length": 24.6, "root": 41.2, "cues": [
  {"t": 0.83, "type": "drop"}, {"t": 3.9, "type": "riser", "d": 1.8},
  {"t": 5.7, "type": "boom"},  {"t": 10.0, "type": "surge", "d": 1.35, "pan": -0.3},
  {"t": 14.9, "type": "wind", "d": 3.6}, {"t": 19.7, "type": "shimmer"}]}
root is the song's key note in Hz in the 40-80 range (E = 41.2). Optional per cue: "gain" (1 = default).
"""
import argparse, json, sys, wave
import numpy as np
from scipy.signal import butter, sosfilt

SR = 48000; rng = np.random.default_rng(7)
T = lambda d: np.arange(int(d * SR)) / SR
def sweep(d, f0, f1, shape):
    x = rng.standard_normal(int(d * SR)); k = np.linspace(0, 1, len(x)); out = np.zeros(len(x))
    for j, f in enumerate(np.geomspace(f0, f1, 7)):
        out += sosfilt(butter(2, [f * .7, min(f * 1.4, SR * .45)], "band", fs=SR, output="sos"), x) * np.exp(-((k * 6 - j) / 1.1) ** 2)
    return out / np.abs(out).max() * shape(k)
def tones(d, fs, decay, attack):
    t = T(d); return sum(np.sin(2 * np.pi * f * t) * g for f, g in fs) * np.exp(-t * decay) * np.minimum(1, t * attack)
def make(kind, d, r):
    if kind == "drop":
        t = T(.18); y = tones(d or 3.2, ((r * 16, 1), (r * 24, .5), (r * 32, .25)), 1.5, 60) * .075
        y[:len(t)] += np.sin(2 * np.pi * (1500 * t - 2600 * t * t)) * np.exp(-t * 30) * .3; return y
    if kind == "riser": return sweep(d or 1.8, 250, 5000, lambda k: k ** 2.6) * .2
    if kind == "boom":
        t = T(d or 1.9); return np.sin(2 * np.pi * (r * t + 38 * (1 - np.exp(-t * 16)) / 16)) * np.exp(-t * 2.3) * np.minimum(1, t * 400) * .4
    if kind == "surge": return sweep(d or 1.35, 160, 1100, lambda k: np.minimum(1, k * 9) * (1 - k) ** 1.6) * .17
    if kind == "wind": return sweep(d or 3.5, 900, 260, lambda k: np.minimum(1, k * 14) * (1 - k) ** .9) * .15
    if kind == "shimmer": return tones(d or 4, ((r * 8, 1), (r * 12, .6), (r * 16, .4)), 1.1, 25) * .05
    sys.exit(f"Unknown cue type: {kind}")

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("cues"); p.add_argument("out"); a = p.parse_args()
    c = json.load(open(a.cues)); n = int(SR * c["length"]); y = np.zeros((n, 2)); r = c.get("root", 41.2)
    if not 30 <= r <= 90: sys.exit("root must be between 30 and 90 Hz")
    for q in c["cues"]:
        i = int(q["t"] * SR)
        if not 0 <= i < n: sys.exit(f"Cue outside the film: {q}")
        s = make(q["type"], q.get("d"), r) * q.get("gain", 1); m = min(len(s), n - i); pan = q.get("pan", 0)
        y[i:i + m, 0] += s[:m] * (1 - max(0, pan)); y[i:i + m, 1] += s[:m] * (1 + min(0, pan))
    peak = np.abs(y).max(); y = y / max(1, peak / .98)
    with wave.open(a.out, "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y * 32767).astype("<i2").tobytes())
    print(f"Wrote {a.out}: {len(c['cues'])} cues, peak {peak:.2f}")

if __name__ == "__main__": main()
