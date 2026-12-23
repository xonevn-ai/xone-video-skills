#!/usr/bin/env bash
# Cài skill vào Claude Code. Không ghi đè skill đã có. Không tải gì từ mạng.
#   scripts/cai-dat.sh                  -> bộ gọn (khuyên dùng), vào ~/.claude/skills
#   scripts/cai-dat.sh --tat-ca         -> toàn bộ
#   scripts/cai-dat.sh --dich ./.claude/skills ffmpeg-skill yt-script
set -euo pipefail
goc="$(cd "$(dirname "$0")/.." && pwd)"
dich="$HOME/.claude/skills"
gon=(video-dieu-phoi chon-de-tai phan-tich-video dung-tu-thu-muc cinematic-video ffmpeg-skill yt-script yt-package yt-shorts yt-retention hyperframes hyperframes-cli hyperframes-registry media-use copy-editing)
chon=()
while [ $# -gt 0 ]; do
  case "$1" in
    --dich) [ $# -ge 2 ] || { echo "Thiếu thư mục sau --dich" >&2; exit 2; }; dich="$2"; shift 2 ;;
    --tat-ca) for d in "$goc"/skills/*/; do chon+=("$(basename "$d")"); done; shift ;;
    -h|--help) sed -n '2,5p' "$0"; exit 0 ;;
    -*) echo "Không hiểu tuỳ chọn: $1" >&2; exit 2 ;;
    *) chon+=("$1"); shift ;;
  esac
done
[ ${#chon[@]} -gt 0 ] || chon=("${gon[@]}")
mkdir -p "$dich"
loi=0
for t in "${chon[@]}"; do
  if [ ! -f "$goc/skills/$t/SKILL.md" ]; then echo "KHÔNG CÓ  $t" >&2; loi=1
  elif [ -e "$dich/$t" ]; then echo "BỎ QUA    $t (đã có)"
  else cp -R "$goc/skills/$t" "$dich/$t"; echo "ĐÃ CÀI    $t"; fi
done
# agent soát video đi cùng, đặt cạnh thư mục skills
if [ "$(basename "$dich")" = skills ]; then
  mkdir -p "$(dirname "$dich")/agents"
  for f in "$goc"/agents/*.md; do
    d="$(dirname "$dich")/agents/$(basename "$f")"
    if [ -e "$d" ]; then echo "BỎ QUA    agent $(basename "$f" .md) (đã có)"; else cp "$f" "$d"; echo "ĐÃ CÀI    agent $(basename "$f" .md)"; fi
  done
fi
exit $loi
