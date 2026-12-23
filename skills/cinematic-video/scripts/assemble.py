#!/usr/bin/env python3
"""Join clips in order, add music and normalise loudness."""
import argparse, json, os, re, subprocess, sys

def length(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=duration:format=duration", "-of", "json", path], capture_output=True, text=True)
    if r.returncode: sys.exit(f"Cannot read {path}: {r.stderr.strip()}")
    d = json.loads(r.stdout); st = (d.get("streams") or [{}])[0]
    return float(st.get("duration") or d["format"]["duration"])

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("clips", nargs="+", help="clips in playing order")
    p.add_argument("-m", "--music", help="music file; replaces clip audio")
    p.add_argument("-o", "--out", default="master.mp4")
    p.add_argument("--size", default="1920x1080")
    p.add_argument("--fps", type=int, default=24)
    p.add_argument("--scope", action="store_true", help="add 2.39:1 bars (16:9 only)")
    p.add_argument("--lufs", type=float, default=-14.0)
    a = p.parse_args()
    if not re.fullmatch(r"\d+x\d+", a.size): sys.exit("--size must look like 1920x1080")
    for f in a.clips + ([a.music] if a.music else []):
        if not os.path.isfile(f): sys.exit(f"File not found: {f}")
    w, h = map(int, a.size.split("x"))
    cmd, fc = ["ffmpeg", "-hide_banner", "-y"], []
    for f in a.clips: cmd += ["-i", f]
    for i in range(len(a.clips)):
        fc.append(f"[{i}:v:0]scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},setsar=1,fps={a.fps},format=yuv420p[v{i}]")
    chain = "".join(f"[v{i}]" for i in range(len(a.clips))) + f"concat=n={len(a.clips)}:v=1:a=0"
    if a.scope:
        b = round((h - w / 2.39) / 2)
        if b > 0: chain += f",drawbox=0:0:iw:{b}:black:fill,drawbox=0:ih-{b}:iw:{b}:black:fill"
    fc.append(chain + "[v]")
    maps = ["-map", "[v]"]
    total = sum(length(f) for f in a.clips)
    if a.music:
        # two-pass loudness: measure first, then apply linear gain with a peak limit
        r = subprocess.run(["ffmpeg", "-hide_banner", "-i", a.music, "-af", f"loudnorm=I={a.lufs}:TP=-1.5:print_format=json", "-f", "null", "-"], capture_output=True, text=True)
        if r.returncode: sys.exit(r.stderr[-800:])
        m = json.loads(r.stderr[r.stderr.rindex("{"): r.stderr.rindex("}") + 1])
        gain = a.lufs - float(m["input_i"])
        cmd += ["-i", a.music]
        fc.append(f"[{len(a.clips)}:a:0]volume={gain:.2f}dB,alimiter=limit=0.82:level=false,aresample=48000,apad=whole_dur={total:.3f},atrim=0:{total:.3f}[a]")
        maps += ["-map", "[a]", "-c:a", "aac", "-b:a", "320k"]
    r = subprocess.run(cmd + ["-filter_complex", ";".join(fc)] + maps + ["-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", "-movflags", "+faststart", a.out], capture_output=True, text=True)
    if r.returncode: sys.exit(r.stderr[-1500:])
    print("Wrote", a.out)

if __name__ == "__main__": main()
