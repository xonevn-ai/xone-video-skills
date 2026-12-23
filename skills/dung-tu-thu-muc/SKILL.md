---
name: dung-tu-thu-muc
description: Turn a folder of raw clips into an edited video. Watches the footage, transcribes Vietnamese, proposes a cut, renders an MP4 or packs it for CapCut. Use for "dựng video từ thư mục", "ghép video".
---

# Dựng video từ thư mục

Reply in Vietnamese unless asked otherwise. You are the editor: you look at the footage and decide. The script only measures, cuts and renders. Never modify or move the original files; everything goes to `<folder>/dung`.

`D="python3 <this skill>/scripts/dung.py"`. Needs FFmpeg. Transcription needs `pip install faster-whisper`; ask before installing.

## 1. Look

1. `$D quet FOLDER`. Then **open every image in `dung/bang-anh`** and note, per clip: what happens, the best moment with its time, faults (shake, blur, thumb over lens, closed eyes). Times are printed on the frames; without them use `moc_giay` in `dung/quet.json`.
2. If anyone speaks: `$D chep FOLDER --tu-rieng "names, brands"`. The default `large-v3-turbo` downloads about 1.6 GB once. `--model small` is lighter but mishears many Vietnamese words. A voice-over file is transcribed only when named: `--clip a02`.
3. Tell the user in a few lines what the footage contains and what is missing. Ask at most three things you cannot see: purpose and viewer, length, ratio.

## 2. Propose

Offer two cuts that differ in idea, not in detail (for example: story in order, or best moment first). For each: opening shot, order, length, what is left out and why. Recommend one. **Wait for the user's choice.**

## 3. Cut

1. `$D goi-y FOLDER --khung 9:16` writes a draft: speech without pauses, plus the sharpest seconds of silent clips. It has not seen the content. Rewrite `dung/ke-hoach.json` yourself; fields are in `references/ke-hoach.md`.
2. Editing rules:
   - First shot within 2 seconds shows why to keep watching. No greeting, no logo.
   - Of repeated takes keep one, usually the last complete one. Remove "ờ thì", restarts and wrong lines.
   - Change size or subject between neighbouring shots of the same person, or cover the cut with another clip.
   - Silent shots 1.5 to 4 seconds. Speech runs until the thought ends.
   - Never cut so that a person appears to say something they did not mean.
3. `$D kiem FOLDER`, open `dung/duyet.jpg`, fix every warning or say why it stays.

## 4. Preview, then finish

1. `$D phu-de FOLDER`, then **read and correct `dung/phu-de.srt`**: names, English words, misheard words. Show uncertain lines to the user.
2. `$D render FOLDER --nhap`, `$D soat FOLDER`, open `dung/soat-cat.jpg`. Give the preview to the user and wait.
3. After approval ask how to finish:
   - **MP4 now:** `$D render FOLDER`, then `$D soat FOLDER`. Result: `dung/thanh-pham.mp4`, −14 LUFS. Use `--phong "Font"` for another font; check one frame for Vietnamese marks.
   - **Continue in CapCut:** `$D capcut FOLDER`. Result: `dung/capcut` with numbered clips, SRT, music and steps. Read `references/capcut.md` before promising a ready-made CapCut project.
4. You cannot hear the result. Say so, and ask the user to listen once from start to end.

If `ke-hoach.json` changes after the captions were made, run `phu-de --lam-lai`; it replaces manual corrections, so carry them over.

## Limits

No motion graphics, transitions, multicam sync or stabilisation. Use `hyperframes` for titles, `ffmpeg-skill` for stabilising or colour, CapCut for effects. Music and footage must be licensed for the intended use.
