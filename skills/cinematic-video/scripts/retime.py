#!/usr/bin/env python3
"""Prepare one shot for the cut: trim, reverse, change speed, surge on the beat, push in."""
import argparse, os, subprocess, sys, tempfile
import numpy as np

def probe(f, entry):
    r = subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0", "-show_entries", f"stream={entry}", "-of", "csv=p=0", f], capture_output=True, text=True)
    if r.returncode or not r.stdout.strip(): sys.exit(f"Cannot read {f}: {r.stderr.strip()}")
    return r.stdout.strip().split("\n")[0]

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("clip"); p.add_argument("out")
    p.add_argument("--frames", type=int, required=True, help="exact length of the result in frames")
    p.add_argument("--start", type=float, default=0); p.add_argument("--end", type=float, help="source range in seconds")
    p.add_argument("--reverse", action="store_true")
    p.add_argument("--surge", type=float, default=0, metavar="SECONDS", help="speed up at the start of every SECONDS (use 2 beats)")
    p.add_argument("--push", type=float, default=0, help="slow push-in, e.g. 0.07 = 7 percent"); p.add_argument("--centre", default="0.5,0.46", help="push-in centre as x,y from 0 to 1")
    p.add_argument("--match-in", default="", metavar="ZOOM,GAIN,SECONDS", help="start at this zoom and brightness and settle to normal, to match the previous shot, e.g. 1.35,1.25,1.8")
    p.add_argument("--ease-out", type=float, default=0, help="0 to 0.9: slow down towards the end")
    p.add_argument("--fps", type=int, default=24)
    a = p.parse_args()
    import cv2
    try: mz, mg, mt = (float(v) for v in a.match_in.split(",")) if a.match_in else (1, 1, 1)
    except ValueError: sys.exit("--match-in needs three numbers: zoom,gain,seconds")
    if mz < 1 or mg <= 0 or mt <= 0: sys.exit("--match-in: zoom must be 1 or more, gain and seconds above 0")
    w, h = map(int, probe(a.clip, "width,height").split(",")[:2])
    trim = f"trim={a.start}" + (f":{a.end}" if a.end else "") + ",setpts=PTS-STARTPTS,"
    with tempfile.TemporaryDirectory() as d:
        mid = os.path.join(d, "mid.mp4")
        # 4x interpolation keeps speed changes smooth; check the result for warped edges
        r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.clip, "-vf", trim + f"fps={a.fps}," + ("reverse," if a.reverse else "") + f"minterpolate=fps={a.fps * 4}:mi_mode=mci:mc_mode=aobmc:vsbmc=1:scd=none", "-c:v", "libx264", "-crf", "10", "-preset", "ultrafast", "-an", mid], capture_output=True, text=True)
        if r.returncode: sys.exit(r.stderr[-800:])
        total = int(probe(mid, "nb_read_frames")); n = a.frames; t = np.arange(n) / a.fps
        v = np.ones(n)
        if a.surge: v = .45 + 1.25 * np.exp(-((t % a.surge) / .42) ** 2)
        v = v * (1 - min(.9, a.ease_out) * (t / max(t[-1], 1e-6)) ** 2)
        pos = np.concatenate([[0], np.cumsum(v)[:-1]]); idx = np.round(pos / pos[-1] * (total - 1)).astype(int)
        cx, cy = (float(c) for c in a.centre.split(",")); cx *= w; cy *= h
        src = subprocess.Popen(["ffmpeg", "-v", "error", "-i", mid, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
        dst = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}", "-r", str(a.fps), "-i", "-", "-c:v", "libx264", "-crf", "14", "-preset", "veryfast", "-pix_fmt", "yuv420p", a.out], stdin=subprocess.PIPE)
        k, f = -1, None
        for j, i in enumerate(idx):
            while k < i:
                b = src.stdout.read(w * h * 3)
                if len(b) < w * h * 3: break
                f = np.frombuffer(b, "u1").reshape(h, w, 3); k += 1
            q = max(0, 1 - t[j] / mt); q = q * q * (3 - 2 * q)
            s = (1 + a.push * j / n) * (1 + (mz - 1) * q); gain = 1 + (mg - 1) * q
            g = cv2.warpAffine(f, np.float32([[s, 0, cx * (1 - s)], [0, s, cy * (1 - s)]]), (w, h), flags=cv2.INTER_CUBIC) if s != 1 else f
            if gain != 1: g = cv2.LUT(g, np.clip(np.arange(256) * gain, 0, 255).astype("u1"))
            dst.stdin.write(g.tobytes())
        dst.stdin.close(); src.kill()
        if dst.wait(): sys.exit("Encoding failed")
    print(f"Wrote {a.out}: {n} frames, average speed {total / 4 / n:.2f}x")

if __name__ == "__main__": main()
