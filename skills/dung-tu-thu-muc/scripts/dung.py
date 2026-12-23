#!/usr/bin/env python3
"""Dựng video từ một thư mục cảnh quay. Chỉ cần Python 3.9+ và FFmpeg; chép lời cần thêm faster-whisper.

  dung.py quet   THU_MUC                 đo từng tệp, tạo bảng ảnh có giờ
  dung.py chep   THU_MUC [--lang vi]     chép lời theo từng từ
  dung.py goi-y  THU_MUC [--khung 9:16]  tạo bản nháp ke-hoach.json
  dung.py kiem   THU_MUC                 soát kế hoạch, tạo bảng phân cảnh duyet.jpg
  dung.py phu-de THU_MUC                 tạo phu-de.srt theo bản dựng
  dung.py render THU_MUC [--nhap]        dựng ra MP4 (--nhap: bản xem nhanh)
  dung.py capcut THU_MUC                 đóng gói để làm tiếp trong CapCut
  dung.py soat   THU_MUC                 kiểm bản đã dựng

Mọi thứ tạo ra nằm trong THU_MUC/dung. Tệp gốc không bao giờ bị sửa.
"""
import argparse, hashlib, json, math, os, pathlib, re, shutil, subprocess, sys, unicodedata

VIDEO = {".mp4", ".mov", ".m4v", ".mkv", ".webm", ".avi", ".mts", ".m2ts", ".3gp"}
ANH = {".jpg", ".jpeg", ".png", ".webp"}
TIENG = {".mp3", ".wav", ".m4a", ".aac", ".flac", ".ogg"}
KHUNG = {"16:9": (1920, 1080), "9:16": (1080, 1920), "1:1": (1080, 1080), "4:5": (1080, 1350)}


class Loi(Exception):
    pass


def chay(cmd, cwd=None, bytes_=False):
    p = subprocess.run([str(c) for c in cmd], cwd=cwd, capture_output=True, text=not bytes_,
                       **({} if bytes_ else {"encoding": "utf-8", "errors": "replace"}))
    if p.returncode:
        e = p.stderr if isinstance(p.stderr, str) else p.stderr.decode("utf-8", "replace")
        raise Loi(f"{cmd[0]} lỗi: " + " | ".join(e.strip().splitlines()[-4:]))
    return p


def ff(*a, cwd=None):
    return chay(["ffmpeg", "-hide_banner", "-nostdin", "-y", *a], cwd=cwd)


_LOC = None
def co_loc(ten):
    global _LOC
    if _LOC is None:
        _LOC = set(re.findall(r"^\s*[A-Z.|]+\s+(\w+)\s", chay(["ffmpeg", "-hide_banner", "-filters"]).stdout, re.M))
    return ten in _LOC


def doc(p):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise Loi(f"Chưa có {p.name}. Chạy bước trước đó.")
    except json.JSONDecodeError as e:
        raise Loi(f"{p.name} sai cú pháp JSON, dòng {e.lineno}: {e.msg}")


def ghi(p, d):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def khong_dau(s):
    s = unicodedata.normalize("NFD", s.replace("đ", "d").replace("Đ", "D"))
    return "".join(x for x in s if not unicodedata.combining(x))


def gio(t):
    return f"{int(t // 60)}:{t % 60:04.1f}"


# ---------- quét ----------
def do_tep(p):
    j = json.loads(chay(["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", p]).stdout)
    v = next((s for s in j["streams"] if s["codec_type"] == "video" and not s.get("disposition", {}).get("attached_pic")), None)
    a = next((s for s in j["streams"] if s["codec_type"] == "audio"), None)
    d = {"dai": round(float(j["format"].get("duration") or 0), 3), "co_tieng": bool(a)}
    if v:
        w, h = v["width"], v["height"]
        xoay = next((abs(int(x["rotation"])) for x in v.get("side_data_list", []) if "rotation" in x), 0)
        if xoay % 180 == 90:
            w, h = h, w
        def fps(k):
            n, m = (v.get(k) or "0/1").split("/")
            return float(n) / float(m) if float(m) else 0
        d.update(rong=w, cao=h, fps=round(fps("avg_frame_rate"), 3),
                 fps_thay_doi=abs(fps("avg_frame_rate") - fps("r_frame_rate")) > 0.5,
                 hdr=v.get("color_transfer") in ("smpte2084", "arib-std-b67"))
    return d


def phan_tich(p, d):
    """Một lượt đọc ở 4 hình/giây: độ nhoè, độ sáng, chỗ đổi cảnh. Một lượt đọc tiếng: khoảng lặng."""
    loc = "fps=4,scale=320:-2,signalstats" + (",blurdetect" if co_loc("blurdetect") else "") + ",scdet=t=12,metadata=print:file=-"
    out = ff("-i", p, "-an", "-vf", loc, "-f", "null", "-").stdout
    mau, t = [], None
    for l in out.splitlines():
        m = re.search(r"pts_time:([\d.]+)", l)
        if m:
            t = float(m[1]); mau.append({"t": round(t, 2)})
        elif mau and "YAVG=" in l:
            mau[-1]["sang"] = round(float(l.split("=")[1]))
        elif mau and "lavfi.blur=" in l:
            x = float(l.split("=")[1]); mau[-1]["nhoe"] = round(x, 2) if math.isfinite(x) else None
        elif mau and "scd.time=" in l:
            mau[-1]["doi_canh"] = True
    d["mau"] = mau
    d["doi_canh"] = [m["t"] for m in mau if m.get("doi_canh") and m["t"] > 0.3]
    if d["co_tieng"]:
        e = ff("-i", p, "-vn", "-af", "silencedetect=n=-35dB:d=0.5", "-f", "null", "-").stderr
        bd = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", e)]
        kt = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", e)]
        kt += [d["dai"]] * (len(bd) - len(kt))
        d["lang"] = [[round(max(0, a), 2), round(b, 2)] for a, b in zip(bd, kt)]


def bang_anh(p, d, id_, thu):
    buoc = max(2.0, d["dai"] / 72)
    moc = [round(k * buoc, 2) for k in range(int(d["dai"] / buoc) + 1) if k * buoc < d["dai"] - 0.05] or [0.0]
    chu = ",drawtext=text='%{pts\\:hms}':x=6:y=6:fontsize=22:fontcolor=white:box=1:boxcolor=black@0.6" if co_loc("drawtext") else ""
    cot = 4 if d["rong"] > d["cao"] else 6
    ff("-i", p, "-an", "-vf",
       f"select='isnan(prev_selected_t)+gte(t-prev_selected_t,{buoc - 0.001})',scale={360 if cot == 4 else 220}:-2{chu},tile={cot}x{24 // cot}",
       "-fps_mode", "vfr", "-q:v", "3", thu / f"{id_}_%d.jpg")
    d["bang_anh"] = {"tep": [f"bang-anh/{x.name}" for x in sorted(thu.glob(f"{id_}_*.jpg"))], "moc_giay": moc,
                     "doc": f"trái sang phải, trên xuống dưới, {cot} cột, mỗi ô cách {buoc:.1f} giây"}


def quet(goc, a):
    du = goc / "dung"
    thu = du / "bang-anh"
    if thu.exists():
        shutil.rmtree(thu)
    thu.mkdir(parents=True)
    tep = sorted((p for p in goc.rglob("*") if p.is_file() and du not in p.parents
                  and not any(x.startswith(".") for x in p.relative_to(goc).parts)
                  and p.suffix.lower() in VIDEO | ANH | TIENG),
                 key=lambda p: [int(x) if x.isdigit() else x.lower() for x in re.split(r"(\d+)", str(p.relative_to(goc)))])
    if not tep:
        raise Loi("Không thấy video, ảnh hay nhạc nào trong thư mục.")
    dem, kq, hong = {"c": 0, "p": 0, "a": 0}, {}, []
    for p in tep:
        loai = "c" if p.suffix.lower() in VIDEO else "p" if p.suffix.lower() in ANH else "a"
        ten = str(p.relative_to(goc))
        try:
            d = do_tep(p)
            if loai == "c" and "rong" not in d:
                raise Loi("không có hình")
            dem[loai] += 1
            id_ = f"{loai}{dem[loai]:02d}"
            d = {"tep": ten, "loai": {"c": "video", "p": "anh", "a": "nhac"}[loai], **d}
            if loai == "c":
                phan_tich(p, d); bang_anh(p, d, id_, thu)
        except Loi as e:
            hong.append(f"{ten}: {e}"); continue
        kq[id_] = d
        print(f"{id_}  {gio(d['dai']):>7}  {d.get('rong', '-')}x{d.get('cao', '-')}  {ten}"
              + ("  HDR" if d.get("hdr") else "") + ("  fps thay đổi" if d.get("fps_thay_doi") else "") + ("" if d["co_tieng"] or loai == "p" else "  không tiếng"))
    ghi(du / "quet.json", {"clip": kq, "hong": hong})
    for h in hong:
        print("BỎ QUA", h)
    if not any(d["loai"] != "nhac" for d in kq.values()):
        raise Loi("Không có video hay ảnh nào đọc được.")
    print(f"\nXem ảnh trong {thu} trước khi chọn cảnh.")


# ---------- chép lời ----------
def chep(goc, a):
    try:
        import numpy
        from faster_whisper import WhisperModel
    except ImportError:
        raise Loi("Chưa có faster-whisper. Cài: pip install faster-whisper (lần đầu sẽ tải mô hình).")
    q = doc(goc / "dung/quet.json")["clip"]
    m = WhisperModel(a.model, device="auto", compute_type="auto")
    for id_, d in q.items():
        # tệp âm thanh chỉ chép khi được gọi tên (lời đọc), để không đi chép lời bài nhạc nền
        if not d["co_tieng"] or (id_ not in a.clip if a.clip else d["loai"] != "video"):
            continue
        pcm = chay(["ffmpeg", "-v", "error", "-nostdin", "-i", goc / d["tep"], "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], bytes_=True).stdout
        seg, _ = m.transcribe(numpy.frombuffer(pcm, numpy.int16).astype(numpy.float32) / 32768, language=a.lang, word_timestamps=True, vad_filter=True, initial_prompt=a.tu_rieng)
        tu = [{"s": round(w.start, 2), "e": round(w.end, 2), "w": w.word.strip()} for s in seg for w in (s.words or []) if w.word.strip()]
        ghi(goc / f"dung/loi/{id_}.json", {"clip": id_, "tep": d["tep"], "tu": tu})
        print(f"\n{id_}  {d['tep']}")
        for c in cau(tu, 90):
            print(f"  {c['s']:7.2f}-{c['e']:7.2f}  {c['w']}")
        if not tu:
            print("  (không có lời)")


def cau(tu, toi_da, nghi=0.6):
    """Gom từ thành câu: ngắt khi nghỉ lâu, hết câu, hoặc đủ dài."""
    kq = []
    for w in tu:
        c = kq[-1] if kq else None
        if c and w["s"] - c["e"] < nghi and not re.search(r"[.!?…]$", c["w"]) and len(c["w"]) + 1 + len(w["w"]) <= toi_da:
            c["w"] += " " + w["w"]; c["e"] = w["e"]
        else:
            kq.append(dict(w))
    return kq


def dong_chu(tu, toi_da):
    """Câu -> dòng phụ đề dài đều nhau, để không còn dòng lẻ một chữ."""
    kq, cum = [], []
    for w in tu:
        if cum and (w["s"] - cum[-1][-1]["e"] >= 0.5 or re.search(r"[.!?…]$", cum[-1][-1]["w"])) or not cum:
            cum.append([])
        cum[-1].append(w)
    for c in cum:
        dai = lambda ws: sum(len(w["w"]) + 1 for w in ws) - 1
        so = math.ceil(dai(c) / toi_da)
        while c:
            muc, d = dai(c) / so, [c.pop(0)]
            while c and (so == 1 or abs(dai(d + c[:1]) - muc) <= abs(dai(d) - muc)) and (dai(d + c[:1]) <= toi_da):
                d.append(c.pop(0))
            kq.append({"s": d[0]["s"], "e": d[-1]["e"], "w": " ".join(w["w"] for w in d)}); so = max(1, so - 1)
    return kq


def loi_cua(goc, id_):
    p = goc / f"dung/loi/{id_}.json"
    return doc(p)["tu"] if p.exists() else []


# ---------- kế hoạch ----------
def goi_y(goc, a):
    kh = goc / "dung/ke-hoach.json"
    if kh.exists() and not a.lam_lai:
        raise Loi("Đã có ke-hoach.json. Thêm --lam-lai nếu muốn ghi đè.")
    q = doc(goc / "dung/quet.json")["clip"]
    canh = []
    for id_, d in q.items():
        if d["loai"] == "anh":
            canh.append({"clip": id_, "vao": 0, "ra": 3, "ly_do": "ảnh tĩnh"})
        if d["loai"] != "video":
            continue
        tu = loi_cua(goc, id_)
        if tu:
            doan = []
            for w in tu:
                if doan and w["s"] - doan[-1][1] < 0.7:
                    doan[-1][1] = w["e"]
                else:
                    doan.append([w["s"], w["e"]])
            truoc = 0
            for s, e in doan:
                v, r = max(truoc, s - 0.15), min(d["dai"], e + 0.25)
                canh.append({"clip": id_, "vao": round(v, 2), "ra": round(r, 2), "ly_do": "có lời, đã bỏ khoảng lặng"})
                truoc = r
        else:
            dai = min(4.0, d["dai"])
            diem = [(sum((m.get("nhoe") or 0) for m in w) / len(w) + 20 * any(m.get("doi_canh") for m in w[1:]), w[0]["t"])
                    for i in range(len(d["mau"])) if (w := d["mau"][i:i + int(dai * 4)]) and w[0]["t"] + dai <= d["dai"] + 0.01]
            v = min(diem)[1] if diem else 0
            canh.append({"clip": id_, "vao": round(v, 2), "ra": round(min(d["dai"], v + dai), 2), "ly_do": "đoạn nét nhất, chưa xem nội dung"})
    if not canh:
        raise Loi("Không có gì để ghép.")
    ngang = sum(d.get("rong", 0) >= d.get("cao", 0) for d in q.values() if d["loai"] == "video")
    khung = a.khung or ("16:9" if ngang * 2 >= sum(d["loai"] == "video" for d in q.values()) else "9:16")
    k = {"ten": goc.name, "khung": khung, "fps": 30, "canh": canh}
    la_loi = lambda d: re.search(r"loi|lời|giong|giọng|voice|doc|đọc|narrat", d["tep"], re.I)
    nhac = next((i for i, d in q.items() if d["loai"] == "nhac" and not la_loi(d)), None)
    doc_ = next((i for i, d in q.items() if d["loai"] == "nhac" and la_loi(d)), None)
    if doc_:
        k["loi_doc"] = {"clip": doc_, "bat_dau": 0, "am": 1}
    if nhac:
        k["nhac"] = {"clip": nhac, "tu": 0, "am": 0.25}
    ghi(kh, k)
    print(f"Bản nháp {len(canh)} cảnh, {gio(sum(c['ra'] - c['vao'] for c in canh))}. Đây mới là xếp theo tên tệp: hãy xem bảng ảnh rồi sửa lại thứ tự, chọn cảnh.")


def mo(goc):
    """Đọc và chuẩn hoá kế hoạch. Sai thì báo hết lỗi một lần."""
    q, k = doc(goc / "dung/quet.json")["clip"], doc(goc / "dung/ke-hoach.json")
    loi = []
    if k.get("khung") not in KHUNG:
        loi.append(f"khung phải là một trong {', '.join(KHUNG)}")
    fps = k.setdefault("fps", 30)
    if fps not in (24, 25, 30, 50, 60):
        loi.append("fps phải là 24, 25, 30, 50 hoặc 60")
    if not k.get("canh"):
        loi.append("chưa có cảnh nào")
    for i, c in enumerate(k.get("canh") or [], 1):
        d = q.get(c.get("clip"))
        if not d or d["loai"] == "nhac":
            loi.append(f"cảnh {i}: không có clip {c.get('clip')}"); continue
        if not all(isinstance(c.get(x), (int, float)) for x in ("vao", "ra")):
            loi.append(f"cảnh {i}: thiếu số vao/ra"); continue
        dai = 60 if d["loai"] == "anh" else d["dai"]
        c.setdefault("cach", "cat"); c.setdefault("lech", 0.5); c.setdefault("toc_do", 1); c.setdefault("am", 1)
        if c["vao"] < 0 or c["ra"] <= c["vao"] or c["ra"] > dai + 0.05:
            loi.append(f"cảnh {i}: {c['vao']}-{c['ra']} nằm ngoài {c['clip']} (dài {dai})")
        if c["cach"] not in ("cat", "dem"):
            loi.append(f"cảnh {i}: cach phải là cat hoặc dem")
        if not 0 <= c["lech"] <= 1 or not 0.5 <= c["toc_do"] <= 4 or not 0 <= c["am"] <= 4:
            loi.append(f"cảnh {i}: lech 0-1, toc_do 0.5-4, am 0-4")
    n = k.get("nhac")
    if n and q.get(n.get("clip"), {}).get("loai") != "nhac":
        loi.append(f"nhạc: không có tệp {n.get('clip')}")
    elif n:
        n.setdefault("tu", 0); n.setdefault("am", 0.25)
        if not 0 <= n["tu"] < q[n["clip"]]["dai"]:
            loi.append("nhạc: 'tu' nằm ngoài độ dài bài")
    l = k.get("loi_doc")
    if l and q.get(l.get("clip"), {}).get("loai") != "nhac":
        loi.append(f"lời đọc: không có tệp âm thanh {l.get('clip')}")
    elif l:
        l.setdefault("bat_dau", 0); l.setdefault("am", 1)
    if loi:
        raise Loi("Kế hoạch có lỗi:\n  - " + "\n  - ".join(loi))
    t = 0  # đếm bằng số hình để tiếng, hình và phụ đề không bao giờ lệch nhau
    for c in k["canh"]:
        c["hinh"] = max(1, round((c["ra"] - c["vao"]) / c["toc_do"] * fps))
        c["bat_dau"], c["dai"] = t / fps, c["hinh"] / fps
        t += c["hinh"]
    k["dai"] = t / fps
    return q, k


def kiem(goc, a):
    q, k = mo(goc)
    W, H = KHUNG[k["khung"]]
    nhac_nho, dung_, mem = [], [], {}
    print(f"{k['ten']}  {k['khung']}  {len(k['canh'])} cảnh  {gio(k['dai'])}\n")
    for i, c in enumerate(k["canh"], 1):
        d = q[c["clip"]]
        loi_ = " ".join(w["w"] for w in loi_cua(goc, c["clip"]) if w["s"] >= c["vao"] - 0.05 and w["e"] <= c["ra"] + 0.05)
        print(f"{i:3d}  {gio(c['bat_dau']):>7}  {c['dai']:5.1f}s  {c['clip']} {c['vao']}-{c['ra']}  {c.get('ly_do', '')}" + (f"\n       “{loi_[:110]}”" if loi_ else ""))
        for w in loi_cua(goc, c["clip"]):
            for x in ("vao", "ra"):
                if w["s"] + 0.04 < c[x] < w["e"] - 0.04:
                    nhac_nho.append(f"cảnh {i}: cắt giữa từ “{w['w']}”, thử {x} = {round(w['s'] - 0.1 if x == 'vao' else w['e'] + 0.15, 2)}")
        for j, (cl, v, r) in enumerate(dung_, 1):
            if cl == c["clip"] and d["loai"] == "video" and min(r, c["ra"]) - max(v, c["vao"]) > 0.3:
                nhac_nho.append(f"cảnh {i}: lặp lại hình của cảnh {j}")
        dung_.append((c["clip"], c["vao"], c["ra"]))
        if c["cach"] == "cat" and max(W / d["rong"], H / d["cao"]) > 1.6:
            mem[str(i)] = max(W / d["rong"], H / d["cao"])
        if any(c["vao"] + 0.3 < x < c["ra"] - 0.3 for x in d.get("doi_canh", [])):
            nhac_nho.append(f"cảnh {i}: bên trong có chỗ đổi cảnh, xem lại bảng ảnh")
        if c["dai"] < 0.7:
            nhac_nho.append(f"cảnh {i}: chỉ {c['dai']:.1f} giây")
    if mem:
        nhac_nho.append(f"cảnh {', '.join(mem)}: phóng to tới {max(mem.values()):.1f} lần để lấp khung, hình sẽ mềm; cân nhắc cach = dem hoặc khung khác")
    if k.get("loi_doc") and q[k["loi_doc"]["clip"]]["dai"] + k["loi_doc"]["bat_dau"] > k["dai"] + 0.1:
        nhac_nho.append(f"lời đọc dài {q[k['loi_doc']['clip']]['dai']:.1f}s, hình chỉ {k['dai']:.1f}s: lời sẽ bị cụt")
    if k.get("nhac") and q[k["nhac"]["clip"]]["dai"] - k["nhac"]["tu"] < k["dai"]:
        nhac_nho.append("nhạc ngắn hơn video, đoạn cuối sẽ không có nhạc")
    o = goc / "dung/tam/duyet"
    shutil.rmtree(o, ignore_errors=True); o.mkdir(parents=True)
    for i, c in enumerate(k["canh"], 1):
        d = q[c["clip"]]
        giua = [] if d["loai"] == "anh" else ["-ss", f"{(c['vao'] + c['ra']) / 2:.3f}"]
        chu = f",drawtext=text='{i}':x=8:y=6:fontsize=30:fontcolor=white:box=1:boxcolor=black@0.6" if co_loc("drawtext") else ""
        ff(*giua, "-i", goc / d["tep"], "-frames:v", "1", "-vf", loc_hinh(c, d, W // 4 * 2 // 2, H // 4 * 2 // 2) + chu, o / f"{i:04d}.png")
    cot = 5 if W > H else 8
    ff("-i", o / "%04d.png", "-vf", f"tile={cot}x{math.ceil(len(k['canh']) / cot)}:padding=6", "-frames:v", "1", "-q:v", "3", goc / "dung/duyet.jpg")
    print("\nCẦN XEM LẠI:\n  - " + "\n  - ".join(nhac_nho) if nhac_nho else "\nKhông thấy vấn đề kỹ thuật.")
    print("Bảng phân cảnh: dung/duyet.jpg")


# ---------- phụ đề ----------
def dau_van(k):
    return hashlib.sha256(json.dumps([[[c["clip"], c["vao"], c["ra"], c["toc_do"]] for c in k["canh"]], k.get("loi_doc")]).encode()).hexdigest()[:16]


def srt_gio(t):
    ms = round(t * 1000)
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def phu_de(goc, a):
    q, k = mo(goc)
    p = goc / "dung/phu-de.srt"
    if p.exists() and not a.lam_lai:
        raise Loi("Đã có phu-de.srt (có thể bạn đã sửa tay). Thêm --lam-lai nếu muốn tạo lại.")
    W, H = KHUNG[k["khung"]]
    dong = []
    for c in k["canh"]:
        tu = [{"w": w["w"], "s": c["bat_dau"] + (w["s"] - c["vao"]) / c["toc_do"], "e": c["bat_dau"] + (w["e"] - c["vao"]) / c["toc_do"]}
              for w in loi_cua(goc, c["clip"]) if w["s"] >= c["vao"] - 0.05 and w["e"] <= c["ra"] + 0.05]
        for x in dong_chu(tu, 42 if W > H else 34):
            x["s"], x["e"] = max(c["bat_dau"], x["s"]), min(c["bat_dau"] + c["dai"], x["e"] + 0.15)
            dong.append(x)
    l = k.get("loi_doc")
    if l:  # có lời đọc thì phụ đề theo lời đọc, không trộn với tiếng trong cảnh
        dong = [{"w": x["w"], "s": x["s"] + l["bat_dau"], "e": min(k["dai"], x["e"] + l["bat_dau"] + 0.15)}
                for x in dong_chu(loi_cua(goc, l["clip"]), 42 if W > H else 34) if x["s"] + l["bat_dau"] < k["dai"]]
    if not dong:
        raise Loi("Chưa có lời nào trong bản dựng. Chạy bước chep trước, hoặc video này không cần phụ đề.")
    for x, y in zip(dong, dong[1:]):
        x["e"] = min(x["e"], y["s"])
    p.write_text("\n".join(f"{i}\n{srt_gio(x['s'])} --> {srt_gio(x['e'])}\n{x['w']}\n" for i, x in enumerate(dong, 1)), encoding="utf-8")
    ghi(goc / "dung/tam/phu-de.json", {"ke_hoach": dau_van(k)})
    print(f"{len(dong)} dòng trong dung/phu-de.srt. Sửa tên riêng và chính tả trong tệp này trước khi render.")


def doc_srt(p):
    kq = []
    for kh in re.split(r"\n\s*\n", p.read_text(encoding="utf-8-sig").replace("\r", "").strip()):
        m = re.search(r"(\d+):(\d+):(\d+)[,.](\d+)\s*-->\s*(\d+):(\d+):(\d+)[,.](\d+)[^\n]*\n(.+)", kh, re.S)
        if not m:
            raise Loi(f"phu-de.srt có khối sai định dạng: {kh[:60]!r}")
        g = [int(x) for x in m.groups()[:8]]
        kq.append((g[0] * 3600 + g[1] * 60 + g[2] + g[3] / 1000, g[4] * 3600 + g[5] * 60 + g[6] + g[7] / 1000, m[9].strip()))
    return kq


def ass(goc, k, phong):
    W, H = KHUNG[k["khung"]]
    co = round(H * 0.05) if W >= H else round(W * 0.062)
    def g(t):
        cs = round(t * 100)
        return f"{cs // 360000}:{cs // 6000 % 60:02d}:{cs // 100 % 60:02d}.{cs % 100:02d}"
    dau = (f"[Script Info]\nScriptType: v4.00+\nPlayResX: {W}\nPlayResY: {H}\nWrapStyle: 0\n\n[V4+ Styles]\n"
           "Format: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV\n"
           f"Style: D,{phong},{co},&H00FFFFFF,&H00101010,&H80000000,1,1,{max(2, co // 14)},0,2,{W // 12},{W // 12},{round(H * (0.07 if W >= H else 0.2))}\n\n"
           "[Events]\nFormat: Layer,Start,End,Style,Text\n")
    sach = lambda s: s.replace("\\", "").replace("{", "(").replace("}", ")").replace("\n", "\\N")
    (goc / "dung/tam/phu-de.ass").write_text(dau + "".join(f"Dialogue: 0,{g(s)},{g(e)},D,{sach(x)}\n" for s, e, x in doc_srt(goc / "dung/phu-de.srt")), encoding="utf-8")


# ---------- dựng ----------
def loc_hinh(c, d, W, H):
    W, H = W // 2 * 2, H // 2 * 2
    sdr = ""
    if d.get("hdr"):
        if not co_loc("zscale"):
            raise Loi("Clip HDR cần FFmpeg có zscale để đổi màu đúng. Cài bản FFmpeg đầy đủ.")
        sdr = "zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,"
    if c["cach"] == "dem":
        return (f"{sdr}split[n][t];[n]scale={W // 8}:{H // 8}:force_original_aspect_ratio=increase,crop={W // 8}:{H // 8},boxblur=6,scale={W}:{H},eq=brightness=-0.12[n1];"
                f"[t]scale={W}:{H}:force_original_aspect_ratio=decrease:force_divisible_by=2[t1];[n1][t1]overlay=(W-w)/2:(H-h)/2,setsar=1")
    return f"{sdr}scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H}:(iw-ow)*{c['lech']}:(ih-oh)/2,setsar=1"


def mot_canh(goc, d, c, fps, loc, ra, ma):
    """Một cảnh -> một tệp có đúng c['hinh'] hình và tiếng dài đúng bằng hình."""
    dai = c["hinh"] / fps
    if d["loai"] == "anh":
        vao = ["-loop", "1", "-framerate", str(fps), "-i", goc / d["tep"]]
    else:
        vao = ["-ss", f"{c['vao']:.3f}", "-t", f"{c['ra'] - c['vao'] + 0.5:.3f}", "-i", goc / d["tep"]]
    if d["co_tieng"] and c["am"] > 0:
        t, tempo = c["toc_do"], []
        while t > 2:
            tempo.append("atempo=2"); t /= 2
        tempo.append(f"atempo={t}")
        tieng = f"[0:a:0]{','.join(tempo)},aresample=48000,aformat=channel_layouts=stereo,volume={c['am']},apad,atrim=0:{dai:.5f},afade=t=in:d=0.02,afade=t=out:st={max(0, dai - 0.02):.5f}:d=0.02[a]"
    else:
        tieng = f"anullsrc=r=48000:cl=stereo,atrim=0:{dai:.5f}[a]"
    tam = ra.with_name("_" + ra.name)
    ff(*vao, "-filter_complex", f"[0:v:0]setpts=(PTS-STARTPTS)/{c['toc_do']},{loc},fps={fps},tpad=stop_duration={dai + 1:.3f}:stop_mode=clone,trim=end_frame={c['hinh']},format=yuv420p[v];{tieng}",
       "-map", "[v]", "-map", "[a]", "-frames:v", c["hinh"], *ma, "-map_metadata", "-1", tam)
    tam.replace(ra)


def render(goc, a):
    q, k = mo(goc)
    W, H = KHUNG[k["khung"]]
    if a.nhap:
        W, H = W // 3 // 2 * 2, H // 3 // 2 * 2
    chu = (goc / "dung/phu-de.srt").exists() and not a.khong_chu
    if chu:
        dv = goc / "dung/tam/phu-de.json"
        if dv.exists() and doc(dv)["ke_hoach"] != dau_van(k):
            raise Loi("Kế hoạch đã đổi sau khi tạo phụ đề nên giờ sẽ lệch. Chạy: phu-de --lam-lai, hoặc render --khong-chu.")
        if not co_loc("ass"):
            raise Loi("FFmpeg này không gắn chữ được (thiếu libass). Dùng --khong-chu rồi nhập phu-de.srt vào CapCut hoặc YouTube.")
    tam = goc / "dung/tam"
    kho = tam / ("nhap" if a.nhap else "canh"); kho.mkdir(parents=True, exist_ok=True)
    ma = ["-c:v", "libx264", "-preset", "ultrafast" if a.nhap else "fast", "-crf", "26" if a.nhap else "16", "-c:a", "pcm_s16le"]
    ds = []
    for i, c in enumerate(k["canh"], 1):
        d = q[c["clip"]]; g = (goc / d["tep"]).stat()
        loc = loc_hinh(c, d, W, H)
        r = kho / (hashlib.sha256(json.dumps([d["tep"], g.st_size, g.st_mtime_ns, c["vao"], c["ra"], c["toc_do"], c["am"], c["hinh"], k["fps"], loc]).encode()).hexdigest()[:20] + ".mkv")
        if not r.exists():
            mot_canh(goc, d, c, k["fps"], loc, r, ma)
        ds.append(r.name); print(f"\rcảnh {i}/{len(k['canh'])}", end="", flush=True)
    print()
    (kho / "ds.txt").write_text("".join(f"file '{x}'\n" for x in ds), encoding="utf-8")
    ff("-f", "concat", "-i", "ds.txt", "-c", "copy", "noi.mkv", cwd=kho)
    # trộn tiếng, đo rồi mới chỉnh âm lượng
    n, dai = k.get("nhac"), k["dai"]
    vao, dau = ["-i", kho / "noi.mkv"], "[0:a]anull[g]"
    l = k.get("loi_doc")
    if l:
        vao += ["-i", goc / q[l["clip"]]["tep"]]
        dau = (f"[1:a]aresample=48000,aformat=channel_layouts=stereo,volume={l['am']},adelay={round(l['bat_dau'] * 1000)}:all=1,apad,atrim=0:{dai:.5f}[d];"
               "[0:a][d]amix=inputs=2:normalize=0[g]")
    loc = dau + ";[g]anull[m]"
    if n:
        vao += ["-ss", str(n["tu"]), "-i", goc / q[n["clip"]]["tep"]]
        loc = dau + (f";[{2 if l else 1}:a]aresample=48000,aformat=channel_layouts=stereo,volume={n['am']},apad,atrim=0:{dai:.5f},afade=t=in:d=0.3,afade=t=out:st={max(0, dai - 1.5):.3f}:d=1.5[n];"
               "[g]asplit[l1][l2];[n][l1]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[n2];[l2][n2]amix=inputs=2:normalize=0[m]")
    ff(*vao, "-filter_complex", loc, "-map", "[m]", "-c:a", "pcm_s16le", tam / "tron.wav")
    e = ff("-i", tam / "tron.wav", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-").stderr
    m = json.loads(e[e.rindex("{"):e.rindex("}") + 1])
    am = "anull" if not math.isfinite(float(m["input_i"])) else (
        f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,aresample=48000")
    if chu:
        ass(goc, k, a.phong)
    ra = goc / "dung" / ("xem-thu.mp4" if a.nhap else "thanh-pham.mp4")
    hinh = ["-vf", "ass=phu-de.ass", "-c:v", "libx264", "-preset", "veryfast" if a.nhap else "medium", "-crf", "26" if a.nhap else "18", "-pix_fmt", "yuv420p"] if chu else ["-c:v", "copy"]
    ff("-i", kho / "noi.mkv", "-i", "tron.wav", "-map", "0:v", "-map", "1:a", *hinh, "-af", am, "-c:a", "aac", "-b:a", "192k",
       "-movflags", "+faststart", "-t", f"{dai:.5f}", ra.resolve(), cwd=tam)
    ghi(tam / "ban-dung.json", {"tep": ra.name, "ke_hoach": dau_van(k)})
    print(f"{ra}  {gio(dai)}  {ra.stat().st_size / 1e6:.1f} MB" + ("" if chu else "  (không gắn chữ)"))


# ---------- CapCut ----------
def capcut(goc, a):
    q, k = mo(goc)
    W, H = KHUNG[k["khung"]]
    o = goc / "dung/capcut"
    shutil.rmtree(o, ignore_errors=True); o.mkdir(parents=True)
    ma = ["-c:v", "libx264", "-preset", "fast", "-crf", "16", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart"]
    hinh = []
    for i, c in enumerate(k["canh"], 1):
        d = q[c["clip"]]
        ten = f"{i:02d}_{re.sub(r'[^A-Za-z0-9]+', '-', khong_dau(pathlib.Path(d['tep']).stem)).strip('-') or c['clip']}.mp4"
        # giữ nguyên khung gốc để còn dời khung trong CapCut
        hdr = loc_hinh({**c, "cach": "cat"}, d, d["rong"], d["cao"]) if d.get("hdr") else "scale=trunc(iw/2)*2:trunc(ih/2)*2,setsar=1"
        mot_canh(goc, d, c, k["fps"], hdr, o / ten, ma)
        x = {"path": ten, "start": round(c["bat_dau"], 4), "duration": round(c["dai"], 4), "type": "video"}
        if c["cach"] == "cat":
            x["scale"] = round(max(W / d["rong"], H / d["cao"]) / min(W / d["rong"], H / d["cao"]), 4)
        hinh.append(x)
    track = [{"type": "video", "name": "Hinh", "items": hinh}]
    n = k.get("nhac")
    if n:
        ten = "nhac" + pathlib.Path(q[n["clip"]]["tep"]).suffix.lower()
        shutil.copy2(goc / q[n["clip"]]["tep"], o / ten)
        track.append({"type": "audio", "name": "Nhac", "items": [{"path": ten, "start": 0, "sourceStart": n["tu"], "volume": n["am"],
                      "duration": round(min(k["dai"], q[n["clip"]]["dai"] - n["tu"]), 3)}]})
    l = k.get("loi_doc")
    if l:
        ten = "loi-doc" + pathlib.Path(q[l["clip"]]["tep"]).suffix.lower()
        shutil.copy2(goc / q[l["clip"]]["tep"], o / ten)
        track.append({"type": "audio", "name": "Loi doc", "items": [{"path": ten, "start": l["bat_dau"], "volume": l["am"],
                      "duration": round(min(k["dai"] - l["bat_dau"], q[l["clip"]]["dai"]), 3)}]})
    s = goc / "dung/phu-de.srt"
    if s.exists():
        shutil.copy2(s, o / "phu-de.srt")
        track.append({"type": "text", "name": "Phu de", "items": [{"text": x, "start": b, "duration": round(e - b, 3), "fontSize": 8, "color": "#FFFFFF", "y": -0.6} for b, e, x in doc_srt(s)]})
    ghi(o / "capcut-cli.json", {"name": k["ten"], "width": W, "height": H, "fps": k["fps"], "ratio": k["khung"] if k["khung"] != "4:5" else "original", "tracks": track})
    (o / "DOC-TRUOC.txt").write_text(
        f"""LÀM TIẾP TRONG CAPCUT (máy tính)

1. Tạo dự án mới, chọn tỉ lệ {k['khung']}, {k['fps']} fps.
2. Kéo cả các tệp 01_, 02_... vào kho phương tiện, sắp theo tên, chọn hết rồi kéo xuống timeline.
   Các clip đã cắt sẵn, đúng thứ tự, còn nguyên khung gốc để bạn dời khung.
3. {'Captions > Add captions > Import file, chọn phu-de.srt.' if s.exists() else 'Chưa có phụ đề. Muốn có thì chạy bước chep và phu-de rồi đóng gói lại.'}
4. {'Kéo tệp nhac xuống, bắt đầu từ giây ' + str(n['tu']) + ', giảm âm lượng khi có lời.' if n else 'Chưa có nhạc.'}
5. {'Kéo tệp loi-doc xuống, bắt đầu từ giây ' + str(l['bat_dau']) + '.' if l else 'Không có lời đọc riêng.'}
6. Đừng chèn hay xoá clip trước khi nhập phụ đề, nếu không chữ sẽ lệch.

capcut-cli.json dành cho công cụ capcut-cli (không chính thức). Xem references/capcut.md.
""", encoding="utf-8")
    print(f"{len(hinh)} clip, " + ("có" if s.exists() else "chưa có") + f" phụ đề: {o}")


# ---------- soát ----------
def soat(goc, a):
    q, k = mo(goc)
    b = doc(goc / "dung/tam/ban-dung.json"); p = goc / "dung" / b["tep"]
    d = do_tep(p); loi = []
    if b["ke_hoach"] != dau_van(k):
        loi.append("kế hoạch đã đổi sau khi render, cần render lại")
    if abs(d["dai"] - k["dai"]) > 0.1:
        loi.append(f"dài {d['dai']:.2f}s, kế hoạch {k['dai']:.2f}s")
    e = ff("-i", p, "-vf", "blackdetect=d=0.4,freezedetect=n=-55dB:d=2", "-af", "ebur128=peak=true,silencedetect=n=-45dB:d=2", "-f", "null", "-").stderr
    I = float(re.findall(r"I:\s+(-?[\d.]+|-inf|nan) LUFS", e)[-1]); TP = re.findall(r"Peak:\s+(-?[\d.]+|-inf) dBFS", e)
    print(f"{p.name}: {d['rong']}x{d['cao']}, {d['fps']} fps, {gio(d['dai'])}, {I} LUFS, đỉnh {TP[-1] if TP else '?'} dBTP")
    if math.isfinite(I) and I > -70 and abs(I + 14) > 1.5:
        loi.append(f"âm lượng {I} LUFS, cách mức -14 khá xa")
    anh = [(c["bat_dau"], c["bat_dau"] + c["dai"]) for c in k["canh"] if q[c["clip"]]["loai"] == "anh"]
    loi += [f"hình đen từ {gio(float(x))}" for x in re.findall(r"black_start:([\d.]+)", e)]
    loi += [f"hình đứng yên từ {gio(float(x))}" for x in re.findall(r"freeze_start: ([\d.]+)", e) if not any(s - 0.1 <= float(x) <= t for s, t in anh)]
    loi += [f"không có tiếng từ {gio(max(0, float(x)))}" for x in re.findall(r"silence_start: (-?[\d.]+)", e)]
    cat = [c["bat_dau"] for c in k["canh"][1:]][:40]
    if cat:
        f = k["fps"]; chon = "+".join(f"eq(n,{round(t * f) - 1})+eq(n,{round(t * f)})" for t in cat)
        ff("-i", p, "-an", "-vf", f"select='{chon}',scale=240:-2,tile=8x{math.ceil(len(cat) / 4)}:padding=4", "-frames:v", "1", "-fps_mode", "vfr", "-q:v", "3", goc / "dung/soat-cat.jpg")
        print("dung/soat-cat.jpg: từng cặp hình ngay trước và ngay sau mỗi chỗ cắt")
    print("CẦN XEM LẠI:\n  - " + "\n  - ".join(loi) if loi else "Không thấy lỗi kỹ thuật. Vẫn cần xem và nghe hết một lượt.")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="lenh", required=True)
    for ten, ham in {"quet": quet, "chep": chep, "goi-y": goi_y, "kiem": kiem, "phu-de": phu_de, "render": render, "capcut": capcut, "soat": soat}.items():
        x = s.add_parser(ten); x.add_argument("thu_muc", type=pathlib.Path); x.set_defaults(ham=ham)
        if ten == "chep":
            x.add_argument("--lang", default="vi"); x.add_argument("--model", default="large-v3-turbo", help="máy yếu: small, nhưng sai nhiều từ tiếng Việt")
            x.add_argument("--tu-rieng", help="tên riêng, thương hiệu để chép đúng"); x.add_argument("--clip", nargs="*", help="chỉ chép các clip này; bắt buộc với tệp lời đọc, vd: --clip a02")
        if ten == "goi-y":
            x.add_argument("--khung", choices=KHUNG)
        if ten in ("goi-y", "phu-de"):
            x.add_argument("--lam-lai", action="store_true")
        if ten == "render":
            x.add_argument("--nhap", action="store_true"); x.add_argument("--khong-chu", action="store_true"); x.add_argument("--phong", default="Arial")
    a = p.parse_args()
    for t in ("ffmpeg", "ffprobe"):
        if not shutil.which(t):
            sys.exit(f"Chưa có {t}. Cài FFmpeg: brew install ffmpeg | winget install ffmpeg | apt install ffmpeg")
    goc = a.thu_muc.expanduser().resolve()
    if not goc.is_dir():
        sys.exit(f"Không có thư mục {goc}")
    try:
        a.ham(goc, a)
    except Loi as e:
        sys.exit(f"LỖI: {e}")


if __name__ == "__main__":
    main()
