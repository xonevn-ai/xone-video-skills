---
name: cinematic-video
description: Plan and produce surreal, cinematic AI videos, from idea and storyboard to prompts, sound, edit and quality check. Use for a film, ad, teaser or music video.
---

# Cinematic video

Produce films that stop the viewer and leave one clear thought behind. Reply in the user's language (Vietnamese by default). Write generation prompts in English.

## Workflow

Work through six roles in order. Read the matching section of `references/agents.md` when you take a role. Run the roles yourself, one after another; start separate subagents only if the user asks for them.

| Role | Input | Output |
| --- | --- | --- |
| 1. Creative director | Brief | 3 scored ideas, 1 recommended |
| 2. Storyboard artist | Chosen idea | Timed shot table on a beat grid |
| **Gate 1** | | User approves idea and storyboard |
| 3. AI cinematographer | Storyboard | Reference images, one prompt per shot, draft takes |
| 4. Sound designer | Storyboard | Track, cut points, effects |
| **Gate 2** | | User approves the rough cut with music |
| 5. Editor and colourist | Approved takes | Graded master, logo, 16:9 / 9:16 / 1:1 |
| 6. Quality control | Master | Issue list: Critical, Major, Minor, Suggestion |
| **Gate 3** | | User approves the release |

Never pass a gate without the user's yes. Before any generation, state the estimated credits and wait for approval. Make low-cost drafts first; final quality comes after Gate 2.

## Method that works

Details in `references/production.md`; read it before generating.

1. **Still first.** Approve a still for every shot, then animate it. A still costs about an eighth of a clip.
2. **Lock the frame that matters.** Most models accept only a first frame. If the end of the shot is what must be right (a finished city, a clean logo area), make that the still, ask for the reverse action, and reverse the clip in the edit.
3. **Look before you talk.** Make a contact sheet of every take and view it. Never judge from the task status.
4. **Cut on measured beats**, not on the clip's natural length.
5. **Review as a stranger.** Run the continuity table in `references/agents.md` and list every fault, worst first, before showing the user. Praise nothing that has an open Major.

## Fixed rules

- Fill in `references/brand.md` with the user before the first film: name, colours, logo, one recurring visual signature.
- Use the video tool the user already has. If they have XONE connected, read `references/xone-mcp.md`; for Google Flow, `references/prompting.md`.
- One shot has one action and one camera move.
- Text and logos are added in the edit. Never let a video model draw them.
- Music needs a clear licence for this use. Record title, artist and licence. If a track is a placeholder, say so.
- Real people: use a likeness only with that person's consent, through the tool's own avatar feature. Otherwise use silhouettes or invented characters.
- Do not name living artists, films or brands in a prompt. Describe the look.
- Model names, prices and limits change often. Read them live from the MCP or the official Flow credits page before quoting any.
- If context is missing, state the assumption and take the safest option.

## Scripts

- `scripts/assemble.py`: join clips in order, add music, normalise loudness, optional 2.39:1 bars.
- `scripts/sheet.py`: contact sheet of a take or film for visual review.
- `scripts/beats.py`: tempo, beat grid and strongest lifts of a track. Pass `--bpm` when `get_song` gives it.
- `scripts/retime.py`: trim, reverse, change speed, surge on the beat, push in, to an exact frame count.
- `scripts/sfx.py`: synthesise drops, risers, booms, surges and wind in the song's key from a cue list.
- `scripts/qc.py`: check resolution, frame rate, duration, loudness, true peak, black and frozen sections.

All need ffmpeg; the new ones also need numpy, and `retime.py` needs opencv-python, `sfx.py` needs scipy. Run with `-h` for options. They measure technical faults only; always look at frames from every shot as well.
