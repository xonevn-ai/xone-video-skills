#!/usr/bin/env python3
"""Contact sheet of a clip or film (default 12 frames, evenly spaced) for visual review."""
import argparse, subprocess, sys

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("video"); p.add_argument("out"); p.add_argument("--cols", type=int, default=4); p.add_argument("--rows", type=int, default=3); p.add_argument("--width", type=int, default=640)
    a = p.parse_args()
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=duration", "-of", "csv=p=0", a.video], capture_output=True, text=True)
    try: d = float(r.stdout.strip().split("\n")[0])
    except ValueError: sys.exit(f"Cannot read {a.video}: {r.stderr.strip()}")
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.video, "-vf", f"fps={a.cols * a.rows / d:.5f}:round=down,scale={a.width}:-2,tile={a.cols}x{a.rows}:padding=4", "-frames:v", "1", a.out], capture_output=True, text=True)
    if r.returncode: sys.exit(r.stderr[-500:])
    print("Wrote", a.out)

if __name__ == "__main__": main()
