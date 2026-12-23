#!/usr/bin/env python3
"""Technical check of a finished video. Exit code 1 if a Critical or Major issue is found."""
import argparse, json, os, re, subprocess, sys

def run(*c): return subprocess.run(c, capture_output=True, text=True)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("video"); p.add_argument("--lufs", type=float, default=-14.0)
    p.add_argument("--duration", type=float, help="planned length in seconds")
    a = p.parse_args()
    if not os.path.isfile(a.video): sys.exit(f"File not found: {a.video}")
    r = run("ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", a.video)
    if r.returncode: sys.exit("Cannot read video: " + r.stderr.strip())
    d = json.loads(r.stdout); issues = []
    v = next((s for s in d["streams"] if s["codec_type"] == "video"), None)
    au = next((s for s in d["streams"] if s["codec_type"] == "audio"), None)
    if not v: sys.exit("No video stream")
    n, q = map(int, v["avg_frame_rate"].split("/")); fps = n / q if q else 0
    dur = float(d["format"]["duration"])
    print(f"{v['width']}x{v['height']}  {fps:.2f} fps  {dur:.2f} s  {v['codec_name']}  {v.get('pix_fmt')}")
    if min(v["width"], v["height"]) < 1080: issues.append(("Major", "Short side is under 1080 px", "Upscale or re-export"))
    if v.get("pix_fmt") != "yuv420p": issues.append(("Major", f"Pixel format {v.get('pix_fmt')} may not play everywhere", "Export as yuv420p"))
    if a.duration and abs(dur - a.duration) > .25: issues.append(("Major", f"Length is {dur:.2f} s, planned {a.duration:.2f} s", "Check the timeline"))
    if not au: issues.append(("Critical", "No audio stream", "Add the music track"))
    else:
        e = run("ffmpeg", "-hide_banner", "-i", a.video, "-vn", "-af", "ebur128=peak=true", "-f", "null", "-").stderr
        s = e[e.rindex("Summary:"):]
        i = float(re.search(r"I:\s+(-?[\d.]+) LUFS", s)[1]); t = float(re.search(r"Peak:\s+(-?[\d.]+|-inf) dBFS", s)[1])
        print(f"Loudness {i:.1f} LUFS, true peak {t:.1f} dBTP")
        if abs(i - a.lufs) > 1.5: issues.append(("Minor", f"Loudness is {i:.1f} LUFS, target {a.lufs:.1f}", "Adjust gain"))
        if t > -1: issues.append(("Major", f"True peak {t:.1f} dBTP is above -1", "Limit peaks"))
    e = run("ffmpeg", "-hide_banner", "-i", a.video, "-an", "-vf", "blackdetect=d=0.7:pix_th=0.06,freezedetect=n=0.0005:d=1.5", "-f", "null", "-").stderr
    for m in re.finditer(r"black_start:([\d.]+) black_end:([\d.]+)", e): issues.append(("Minor", f"Black from {float(m[1]):.2f} to {float(m[2]):.2f} s", "Confirm it is intended"))
    for m in re.finditer(r"freeze_start: ([\d.]+)", e): issues.append(("Major", f"Frozen picture from {float(m[1]):.2f} s", "Check the clip"))
    for lv, what, fix in issues: print(f"[{lv}] {what}. Fix: {fix}.")
    if not issues: print("No technical issues. Now look at the frames.")
    sys.exit(any(l in ("Critical", "Major") for l, _, _ in issues))

if __name__ == "__main__": main()
