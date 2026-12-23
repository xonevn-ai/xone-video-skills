#!/usr/bin/env python3
"""Kiểm tra bộ skill: đủ SKILL.md, tên khớp thư mục, có giấy phép, khớp catalog.json."""
import json, pathlib, re, sys
goc = pathlib.Path(__file__).resolve().parent.parent
cat = json.loads((goc / "catalog.json").read_text(encoding="utf-8"))
cua_xone = {"cinematic-video", "video-dieu-phoi", "dung-tu-thu-muc", "chon-de-tai", "phan-tich-video"}
khai = {s for r in cat["bundled"] for s in r["skills"]} | cua_xone
co = {p.name for p in (goc / "skills").iterdir() if p.is_dir()}
loi = [f"catalog có, thư mục thiếu: {s}" for s in sorted(khai - co)] + [f"thư mục có, catalog thiếu: {s}" for s in sorted(co - khai)]
for s in sorted(co):
    d = goc / "skills" / s
    f = d / "SKILL.md"
    if not f.is_file():
        loi.append(f"{s}: thiếu SKILL.md"); continue
    m = re.match(r"---\n(.*?)\n---\n", f.read_text(encoding="utf-8"), re.S)
    if not m:
        loi.append(f"{s}: thiếu phần khai báo đầu tệp"); continue
    ten = re.search(r"^name:\s*[\"']?([\w-]+)", m[1], re.M)
    if not ten or ten[1] != s: loi.append(f"{s}: tên trong SKILL.md không khớp thư mục")
    if not re.search(r"^description:", m[1], re.M): loi.append(f"{s}: thiếu description")
    if s not in cua_xone and not (d / "LICENSE").is_file(): loi.append(f"{s}: thiếu LICENSE")
for f in sorted((goc / "agents").glob("*.md")):
    if not re.search(rf"\A---\nname: {f.stem}\ndescription: .+", f.read_text(encoding="utf-8")): loi.append(f"agents/{f.name}: phần khai báo sai")
print("\n".join(loi) if loi else f"OK: {len(co)} skill hợp lệ")
sys.exit(bool(loi))
