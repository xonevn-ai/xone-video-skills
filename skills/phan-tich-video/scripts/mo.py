#!/usr/bin/env python3
"""Measure a video shot by shot: cuts, pace, colour, motion, loudness, contact sheet.

Usage: mo.py VIDEO [--ra FOLDER] [--nguong 22]
Needs ffmpeg, numpy and Pillow. The source file is only read.
"""
import argparse, io, json, subprocess, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

RATE = 10          # samples per second used to find cuts
AUDIO = 16000


def run(cmd):
    p = subprocess.run(cmd, capture_output=True)
    if p.returncode:
        sys.exit(f"LỖI: {p.stderr.decode(errors='replace')[-400:]}")
    return p.stdout


def probe(path):
    info = json.loads(run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)]))
    video = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    if not video:
        sys.exit("LỖI: tệp không có hình")
    return float(info["format"]["duration"]), any(s["codec_type"] == "audio" for s in info["streams"])


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("video")
    ap.add_argument("--ra", help="output folder (default: phan-tich next to the video)")
    ap.add_argument("--nguong", type=float, default=22, help="cut threshold; lower finds more cuts")
    a = ap.parse_args()
    src = Path(a.video).resolve()
    if not src.is_file():
        sys.exit(f"LỖI: không thấy {src}")
    out = Path(a.ra).resolve() if a.ra else src.parent / "phan-tich"
    out.mkdir(parents=True, exist_ok=True)
    dur, has_audio = probe(src)

    raw = run(["ffmpeg", "-v", "error", "-i", str(src), "-an", "-vf", f"fps={RATE},scale=64:64", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"])
    f = np.frombuffer(raw, np.uint8).reshape(-1, 64, 64, 3).astype(np.float32)
    diff = np.r_[0, np.abs(np.diff(f, axis=0)).mean(axis=(1, 2, 3))]
    # Dark films change little in absolute terms, so weigh each change by the picture's brightness.
    light = f.mean(axis=(1, 2, 3))
    score = diff / np.clip(np.maximum(light, np.r_[light[:1], light[:-1]]) / 60, .3, 1)
    cuts = [0]
    for i in range(1, len(f)):
        near = score[max(1, i - 4):i + 5]
        # A cut stands out from its neighbours; fast camera movement does not.
        if score[i] >= a.nguong and diff[i] >= 10 and score[i] == near.max() and score[i] > 1.8 * np.median(near) and i - cuts[-1] >= 3 and len(f) - i >= 3:
            cuts.append(i)
    ends = cuts[1:] + [len(f)]

    level = None
    if has_audio:
        pcm = np.frombuffer(run(["ffmpeg", "-v", "error", "-i", str(src), "-vn", "-ac", "1", "-ar", str(AUDIO), "-f", "f32le", "-"]), np.float32)
        level = lambda s, e: round(float(20 * np.log10(np.sqrt(np.mean(np.square(pcm[int(s * AUDIO):int(e * AUDIO)]))) + 1e-6)), 1) if int(e * AUDIO) > int(s * AUDIO) and int(s * AUDIO) < len(pcm) else None

    shots = []
    for n, (s, e) in enumerate(zip(cuts, ends), 1):
        rgb = f[s:e].mean(axis=(0, 1, 2))
        shots.append({"canh": n, "tu": round(s / RATE, 1), "dai": round((e - s) / RATE, 1),
                      "sang": round(float(rgb @ [.2126, .7152, .0722] / 2.55)),
                      "am_lanh": round(float(rgb[0] - rgb[2])), "chuyen_dong": round(float(diff[s + 1:e].mean()), 1) if e - s > 1 else 0,
                      "am_luong": level(s / RATE, e / RATE) if level else None, "mau": [round(float(v)) for v in rgb]})
    lengths = [s["dai"] for s in shots]
    summary = {"tep": src.name, "dai": round(dur, 1), "so_canh": len(shots), "canh_trung_binh": round(float(np.mean(lengths)), 1),
               "canh_trung_vi": round(float(np.median(lengths)), 1), "canh_dai_nhat": max(lengths), "nguong": a.nguong}
    (out / "do.json").write_text(json.dumps({"tong": summary, "canh": shots}, ensure_ascii=False, indent=1), encoding="utf-8")

    # Contact sheet: first, middle and last look of every shot.
    W, cols, groups = 150, 3, 4
    pics = []
    for s in shots:
        row = []
        for k in (.12, .5, .88):
            t = min(s["tu"] + s["dai"] * k, dur - .05)
            p = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", str(src), "-frames:v", "1", "-vf", f"scale={W}:-2", "-f", "image2pipe", "-c:v", "png", "-"], capture_output=True).stdout
            row.append(Image.open(io.BytesIO(p)).convert("RGB") if p else Image.new("RGB", (W, W)))
        pics.append(row)
    H = max(i.height for r in pics for i in r); cw, ch = W * cols + 14, H + 22
    per = groups * max(1, 1800 // ch)
    for page in range(0, len(pics), per):
        part = pics[page:page + per]
        im = Image.new("RGB", (cw * groups, ch * -(-len(part) // groups)), (18, 18, 18)); d = ImageDraw.Draw(im)
        for j, row in enumerate(part):
            x, y, s = j % groups * cw, j // groups * ch, shots[page + j]
            d.text((x + 4, y + 4), f"#{s['canh']}  {s['tu']}s  +{s['dai']}s", fill=(255, 220, 80))
            for k, p in enumerate(row):
                im.paste(p, (x + k * W, y + 20))
        im.save(out / f"bang-{page // per + 1}.jpg", quality=88)

    # Rhythm strip: width = length, colour = average colour, white bar = loudness.
    im = Image.new("RGB", (1600, 220), (18, 18, 18)); d = ImageDraw.Draw(im); total = len(f) / RATE
    for s in shots:
        x0, x1 = s["tu"] / total * 1600, (s["tu"] + s["dai"]) / total * 1600
        d.rectangle((x0, 0, x1 - 2, 130), fill=tuple(min(255, int(v * 1.5)) for v in s["mau"]))
        if s["am_luong"] is not None:
            d.rectangle((x0, 215 - max(2, (s["am_luong"] + 50) * 1.7), x1 - 2, 215), fill=(230, 230, 230))
    im.save(out / "nhip.png")
    print(json.dumps(summary, ensure_ascii=False))
    print("cảnh  từ     dài   sáng ấm(+)/lạnh(-) động  dB")
    for s in shots:
        print(f"{s['canh']:>3} {s['tu']:>6} {s['dai']:>5} {s['sang']:>5} {s['am_lanh']:>8} {s['chuyen_dong']:>10} {s['am_luong'] if s['am_luong'] is not None else '-':>7}")
    print(f"→ {out}")


if __name__ == "__main__":
    main()
