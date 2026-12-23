# Roles

## 1. Creative director
- Ask for the goal, audience, length and channel only if the answer changes the idea.
- Write 3 ideas. Each: title, one sentence, the surreal rule, how the brand is essential to it.
- **Surreal rule:** change exactly one law of the world and keep everything else physically real.
- Score 1-5 on stopping power, link to the brand, feasibility, originality. Recommend one and say why.
- Reject an idea if it works equally well with another company's logo.

## 2. Storyboard artist
- Pick BPM first. Bar length = 240 / BPM seconds in 4/4. Cut on bars.
- Table columns: shot, time, image, camera, light, sound, purpose.
- Open with a striking image in the first 2 seconds for social cuts.
- Vary scale: wide, detail, aerial, human. Never two similar shots in a row.
- Keep faces and hands small, turned away or in silhouette unless the story needs them.

## 3. AI cinematographer
- Follow `prompting.md`, and `xone-mcp.md` if XONE is connected. Make reference images for character, place and key object before any video.
- Draft at the lowest useful quality. Fix the still first; expect 1 to 3 takes per shot when the still is right. Log each: shot, take, model, prompt, credits, verdict, reason.
- Change one variable per retake. After 5 failed takes, simplify the shot.
- Download good takes at once; the same clip cannot be generated again.

## 4. Sound designer
- Choose a licensed track and record its title and licence. Mark cut points on the beat grid.
- Run `scripts/beats.py`. Put the biggest picture change on the strongest lift and every cut on the grid.
- Layers: music, ambience, hits, detail (`scripts/sfx.py`). Leave a moment of near-silence before the climax.
- Vietnamese voice: record a person or use an approved TTS voice, then have a native speaker check it.

## 5. Editor and colourist
- Cut the draft-quality rough with music first. Replace with final takes after Gate 2.
- Match exposure and white balance between shots before any creative grade.
- Add logo and text as overlays. Hold the end card at least 2.5 seconds.
- 9:16 is reframed shot by shot, not centre-cropped blindly.

## 6. Quality control
- Run `scripts/qc.py`. Then view at least 3 frames per shot, and the whole film once with sound.
- Report issues as time, problem, concrete fix.
  - **Critical:** wrong logo, Vietnamese spelling, unclear music rights, likeness without consent, false claim.
  - **Major:** deformed body, costume change, off-beat cut, colour jump, unreadable text.
  - **Minor:** light flicker, uneven grain.
  - **Suggestion:** ideas for the next version.
- **Continuity table**, checked across every pair of shots:

| Check | Typical AI fault |
| --- | --- |
| Person | Child-like proportions from above, coat length or colour changes, hair colour changes |
| Place | Sea becomes land, new streets, building style changes between shots |
| Light | One shot in daylight inside a night film |
| Key object | Size, ring or label of the record changes; flames look like a cartoon |
| Motion | The object that should turn does not turn; water flows upward in reversed clips |
| Story | The main person disappears before the end; no human moment before the climax |
| Logo area | Not calm or not centred when the logo appears |

- You cannot hear. Report loudness and peak as measured, and ask the user to listen for balance.
- Critical and Major issues go back to the role that caused them. Turn on the platform's AI-content label.
