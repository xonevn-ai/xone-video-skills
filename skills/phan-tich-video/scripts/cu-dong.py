#!/usr/bin/env python3
"""Đo cử động thật của người và vật trong từng cảnh, đã trừ chuyển động máy quay.

    python3 cu-dong.py VIDEO [VIDEO_SO_SANH] [--cat 2.4,6.4,10.0] [--nguong 8]

Không có --cat thì tự tìm chỗ cắt. In một dòng mỗi cảnh, rồi tổng số giây "gần như đứng yên".
Đơn vị: pixel mỗi giây trên khung rộng 270. Chỉ dùng để so sánh, không phải điểm chất lượng.
"""
import argparse, sys
import cv2, numpy as np

W = 270

def doc(p):
    c = cv2.VideoCapture(p); fps = c.get(cv2.CAP_PROP_FPS) or 0
    if not c.isOpened() or fps <= 0: sys.exit(f"Không mở được video: {p}")
    if fps > 120: fps = 30.0
    g, s = [], []
    while True:
        ok, x = c.read()
        if not ok: break
        h = max(2, round(x.shape[0] * W / x.shape[1])); x = cv2.resize(x, (W, h), interpolation=cv2.INTER_AREA)
        g.append(cv2.cvtColor(x, cv2.COLOR_BGR2GRAY)); q = cv2.calcHist([cv2.cvtColor(x, cv2.COLOR_BGR2HSV)], [0, 1, 2], None, [8, 4, 8], [0, 180, 0, 256, 0, 256]); s.append(cv2.normalize(q, None, 1, 0, cv2.NORM_L1).ravel())
    if len(g) < 8: sys.exit(f"Video quá ngắn: {p}")
    return g, s, fps

def tim_cat(g, s, fps):
    """Cắt cứng: khung kế tiếp khác hẳn, và khác nhiều hơn hẳn các khung xung quanh."""
    d = np.array([0.0] + [0.5 * np.abs(s[i] - s[i - 1]).sum() + np.abs(g[i].astype(np.int16) - g[i - 1]).mean() / 60 for i in range(1, len(g))])
    out = []
    for i in range(4, len(d) - 3):
        a = np.r_[d[max(1, i - 6):i], d[i + 1:i + 7]]
        if d[i] > .32 and d[i] > 3 * (np.median(a) + .02) and (not out or i - out[-1] > .3 * fps): out.append(i)
    return out

def do(p, cat, nguong):
    g, s, fps = doc(p); c = [round(x * fps) for x in cat] if cat else tim_cat(g, s, fps)
    m = [0] + [x for x in c if 0 < x < len(g)] + [len(g)]; H = g[0].shape[0]; k = max(1, round(fps / 6)); dis = cv2.DISOpticalFlow_create(1)
    yy, xx = np.mgrid[0:H:12, 0:W:12]; P = np.float32(np.stack([xx.ravel(), yy.ravel()], 1)); R = []
    print(f"\n{p}\n cảnh   từ     đến    dài  máy quay  cử động"); 
    for n, (a, b) in enumerate(zip(m, m[1:]), 1):
        C, O = [], []
        for i in range(a + 2, b - k - 2, k):
            q = P + dis.calc(g[i], g[i + k], None)[::12, ::12].reshape(-1, 2)
            M, _ = cv2.estimateAffinePartial2D(P, q, ransacReprojThreshold=.6)
            if M is None: continue
            e = P @ M[:, :2].T + M[:, 2]; C.append(np.median(np.hypot(*(e - P).T)) * fps / k); O.append(np.percentile(np.hypot(*(q - e).T), 90) * fps / k)
        d = (b - a) / fps; o = float(np.mean(O)) if O else None; R.append((d, o))
        print(f" {n:>3} {a/fps:7.2f} {b/fps:7.2f} {d:5.1f} " + (f"{np.mean(C):8.1f} {o:8.1f}" + ("  << gần như đứng yên" if o < nguong else "") if O else "   quá ngắn để đo"))
    D = [d for d, _ in R]; V = [o for _, o in R if o is not None]
    t = dict(canh=len(R), tb=float(np.mean(D)), cd=float(np.median(V)) if V else 0., yen=sum(d for d, o in R if o is not None and o < nguong), dai=sum(D))
    print(f" => {t['canh']} cảnh, trung bình {t['tb']:.1f} giây, cử động giữa {t['cd']:.0f}, đứng yên {t['yen']:.0f}/{t['dai']:.0f} giây"); return t

if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); a.add_argument("video"); a.add_argument("so", nargs="?"); a.add_argument("--cat", default=""); a.add_argument("--nguong", type=float, default=8)
    x = a.parse_args(); r = do(x.video, [float(v) for v in x.cat.split(",") if v], x.nguong)
    if x.so:
        q = do(x.so, [], x.nguong); print(f"\nSo sánh{'':22}{'phim 1':>8}{'phim 2':>8}")
        for k, l in (("canh", "số cảnh"), ("tb", "giây mỗi cảnh"), ("cd", "cử động"), ("yen", "giây đứng yên")): print(f"  {l:<27}{r[k]:8.1f}{q[k]:8.1f}")
