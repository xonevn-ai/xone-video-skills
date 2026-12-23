#!/usr/bin/env python3
"""Find tempo, strong hits and section energy in a track, to place cuts."""
import argparse, subprocess, sys
import numpy as np

SR = 8000
def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("music"); p.add_argument("--bpm", type=float, help="known BPM; refines around this value")
    p.add_argument("--top", type=int, default=12, help="number of strong hits to list")
    a = p.parse_args()
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", a.music, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True)
    if r.returncode or not r.stdout: sys.exit(f"Cannot read {a.music}: {r.stderr.decode()[-300:]}")
    x = np.frombuffer(r.stdout, "f4"); dur = len(x) / SR
    if dur < 5: sys.exit("Track is shorter than 5 s")
    h = 80; e = np.array([(x[i:i + 160] ** 2).mean() for i in range(0, len(x) - 160, h)]); db = 10 * np.log10(e + 1e-7)
    on = np.maximum(db[2:] - db[:-2], 0); fps = SR / h
    bpms = np.arange(a.bpm - 1, a.bpm + 1.01, .1) if a.bpm else np.arange(60, 180, .25)
    def score(b, ph):
        k = np.round((np.arange(0, dur - 1, 60 / b) + ph) * fps).astype(int); return on[np.clip(k, 0, len(on) - 1)].mean()
    best = max((score(b, ph), b, ph) for b in bpms for ph in np.arange(0, 60 / b, .01)); _, bpm, ph = best
    print(f"duration {dur:.2f} s | tempo {bpm:.1f} BPM | beat {60 / bpm:.3f} s | bar (4/4) {240 / bpm:.3f} s | first beat {ph:.2f} s")
    if not a.bpm: print("tempo is an estimate and can be half or double; pass --bpm when it is known")
    # a hit = the next 1.5 s is much louder than the 0.6 s before it
    m = [(db[int(i):int(i + 1.5 * fps)].mean() - db[int(max(0, i - .6 * fps)):int(i)].mean(), i / fps) for i in range(int(.7 * fps), len(db) - int(1.6 * fps), 2)]
    hits = []
    for g, t in sorted(m, reverse=True):
        i = int(t * fps); goal = db[i:i + int(1.5 * fps)].mean()                     # move to where the loud part really arrives
        w = [j for j in range(i, i + int(1.2 * fps)) if db[j:j + 12].mean() >= goal]; t = (w[0] if w else i) / fps
        if all(abs(t - u) > 1 for _, u in hits): hits.append((g, t))
        if len(hits) >= a.top: break
    print("strongest lifts (time, dB):", ", ".join(f"{t:.2f} (+{g:.0f})" for g, t in sorted(hits, key=lambda v: v[1]) if g > 1.5))
    print("beat grid:", " ".join(f"{t:.2f}" for t in np.arange(ph, min(dur, 60), 60 / bpm)))

if __name__ == "__main__": main()
