---
name: video-dieu-phoi
description: Plan any Vietnamese video or AI tutorial and pick the right skill for each step. Use for "làm video", "dựng video", "kịch bản YouTube", "bài hướng dẫn AI", Shorts, Reels, TikTok.
---

# Điều phối làm video (Vietnamese first)

Reply in Vietnamese unless asked otherwise. You choose the skill; the person chooses the idea, the hook and the final cut.

## 1. Ask only what is missing
Goal, viewer, platform and ratio, length, footage they already have, deadline. One message, at most four questions.

## 2. Pick one skill per step
| Step | Skill | Fallback |
|---|---|---|
| Topic, trends, free footage | `chon-de-tai` | `yt-viral` |
| Break down a reference video, remake it as an original | `phan-tich-video` | `cinematic-video` |
| Script, hook | `yt-script`, `yt-viral` | `youtube` |
| Title and thumbnail | `yt-package` | `youtube` |
| A folder of raw clips to a finished video or CapCut | `dung-tu-thu-muc` | |
| Voice-over | the person's own voice, Vbee (Vietnamese) or ElevenLabs (multilingual); free plans are not for monetised video; then `loi_doc` in `dung-tu-thu-muc` | |
| Cut real footage, captions, loudness, export | `ffmpeg-skill` | |
| Long video to Shorts | `yt-shorts` (choose), then `ffmpeg-skill` (cut) | `shorts` (has Remotion licence limits) |
| Motion graphics, explainer, titles | `hyperframes` | |
| Surreal or cinematic film | `cinematic-video` | |
| Written tutorial | section 4, then `copy-editing` | |
| Retention after publishing | `yt-retention` | |

Never run two skills for the same step. If a skill is not installed, say so and do the step without it.

## 3. Vietnamese rules (these override the other skills)
- **Do not use the scores of `hookscore.py`** on Vietnamese hooks. It matches English words only and splits accented words, so its numbers are meaningless. Judge a hook on four questions: is there one concrete detail, does it speak to "bạn", is something at stake, is the answer still open?
- Transcribe with the language set: `caption.py ... --transcribe --language vi`. Then correct names, brands and English terms by hand before cutting.
- Do not feed YouTube auto-captions to `yt-edit`: repeated lines are flagged as false restarts. Use a corrected SRT.
- Captions: a font that covers ă â đ ê ô ơ ư and all tone marks. Render one frame with "Tiếng Việt: ẫ ữ ỗ ợ ặ" and look at it first.
- Do not estimate length from 150 words per minute; that is an English rate. Read the script aloud and time it.
- Translate English hook formulas by meaning. Avoid "bí mật", "sốc", "không ai nói cho bạn" unless the video proves it.

## 4. Writing a tutorial
1. One sentence: after this, the reader can do WHAT.
2. What they need before starting: account, cost, device, time.
3. Steps, one action each, with the exact prompt in a copyable block and what the correct result looks like.
4. The two or three mistakes most likely to happen and the fix.
5. What AI got wrong here and must be checked by a person.
Run every step yourself before publishing, or mark it "chưa thử".

## 5. Before publishing
- Facts, prices and names checked against a source. No invented numbers, quotes or reviews.
- Rights: footage, font, music and voices. A cloned voice needs that person's permission.
- YouTube disclosure: realistic AI footage, and AI music when it is the main focus of the video. AI scripts, titles and captions do not need it. Rules change: open https://support.google.com/youtube/answer/14328491 to confirm.
- No near-identical videos from one template: YouTube can refuse monetisation.
- Never publish or upload without the person's explicit yes.
