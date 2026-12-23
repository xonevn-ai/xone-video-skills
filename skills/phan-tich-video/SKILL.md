---
name: phan-tich-video
description: Analyse a reference video (link or file) shot by shot, explain why it moves people, then design a better original version around the user's own character. Use for "phân tích video", "làm lại video này", "làm giống nhưng hay hơn", "video này hay ở chỗ nào", "remake", "breakdown".
---

# Phân tích để làm hay hơn (Vietnamese first)

Reply in Vietnamese unless asked otherwise. Learn **how** the film works, then make a new one. For an exact rebuild of a video the user owns, use `reverse-any-video`.

## 1. Watch all of it
- **File:** `python3 <skill>/scripts/mo.py VIDEO` gives cuts, pace, colour, motion, loudness, a contact sheet (`bang-1.jpg`) and a rhythm strip (`nhip.png`). Look at the sheet. For speech, use `dung-tu-thu-muc` (`chep`).
- **Link:** open it in the browser the user is signed in to and view frames through the page. Do not get around a login, block or download limit. If it cannot be viewed, ask for the file.
- **Take it apart shot by shot** with [rea-video](https://github.com/JuneYaooo/rea-video) (Apache-2.0) when it is installed: `rea-video --lang en decompose VIDEO -o out/NAME`, then `rea-video review out/NAME`, look at every sheet it lists, write the answers, `rea-video apply-review out/NAME --by NAME`. Do the review step: without it the labels are guesses from pixels. Install only with the user's agreement, in its own environment. It does not judge story or likeness.
- **Measure acting, not camera:** `python3 <skill>/scripts/cu-dong.py VIDEO [SECOND_VIDEO]` prints how much people and things move in each shot with the camera move removed, and compares two films.
- Never write a new story from a few frames of the reference. If you could only see part of it, say so and ask for the file first.
- Note the author, watermark, reposter, length and shape. A reposting account is not the author.
- You cannot hear. Say that music and voice were not judged, or ask the user to describe them.

## 2. Explain why it works
Fill the table in `references/khung-phan-tich.md`. Separate what is **measured** (seconds, cuts, colour), **seen** (action, text) and **your reading** (emotion, meaning). The most useful question: which gesture or object returns, and what has changed when it does?

**Can a stranger follow it with the sound off?** Answer from the pictures alone:
1. Who are they, and when is that clear (second)?
2. What binds them, and which line or action says so?
3. Which one gesture is planted early, and in which later shot does it return?
4. How does the viewer see time pass (same frame, same clothes, one thing changed)?
5. What does the last line answer?

A film that needs narration to pass this test has a picture problem. Fix the pictures first.

Then name the weak points honestly: borrowed emotion, lines that explain the picture, repeated shots, a character with no wish of their own, continuity faults.

## 3. Write a new film
Keep the mechanism, replace the expression. Change **at least four**: premise, relationship, character design, repeated gesture, setting, ending, dialogue. Never reuse the reference's frames, lines, music, faces or watermark. Check: with the titles removed, would a viewer call it a copy? If yes, change more.

Better means something specific. State it in one sentence, such as "the ending gives instead of taking".
- One idea, one returning gesture, seen three times with a new meaning each time.
- Show what the character is in the first 8 seconds, by an action, not by a title.
- Film the gesture in a close-up **with one fixed frame**, and reuse that frame each time: young hand, old hand, roles reversed.
- Two outfits at most for each person. A costume change reads as a new character.
- Every line of dialogue does a job. The last line answers an earlier one.
- The strongest moment has the fewest words.
- Build it from something true in the user's own photos, work or life. Ask, do not invent a biography.
- Do not end on suicide, self-harm or death as proof of love.

## 4. The user's character
- Use photos the user supplied, of themselves or of someone who agreed. Do not put another real person in.
- Make a character sheet first: front, three-quarter, side, full body, and each age in the story. Get it approved before any scene.
- Lock what must not change: face shape, hair, one garment, one object. Write the same words in every prompt.
- Ageing or illness of a real person needs that person's clear yes.
- Before animating, put every face in the film side by side in one sheet, with the real photos of the same age. Redo what drifts. A drifting still cannot be saved by a better video model.
- Check the geometry of the still: a vehicle stands in line with its road, the vanishing point sits behind it.
- Give each clip one visible action with a beginning and an end (takes, pulls back, turns). "Looks", "smiles softly" and a slow push-in come out as a still picture.
- Generate a still for each shot, choose, then animate. Test the hardest face shot first, because it decides whether the film is possible.

## 5. Deliver in this order
1. Breakdown: acts, returning gesture, numbers, strengths, weak points.
2. New idea in three sentences and what makes it better.
3. Shot table: length, picture, movement, meaning, method (generate, reuse, film with a phone).
4. Cost: exact price from the tool, a small test first, then the whole film. Wait for a yes before spending.
5. After approval: test, review with `soat-video`, then the rest. Cut with `dung-tu-thu-muc`.
6. Before sending the cut, run `cu-dong.py` on it next to the reference. Aim for a similar length per shot, and explain or fix every shot marked "gần như đứng yên". Stillness is right when it is chosen, such as the silence before an answer. Tell the user both numbers. For a still shot, first look for the action elsewhere in the same clip (a 5-second clip often moves only in its second half) and re-cut there. That costs nothing. Generate again only if no part of the clip works.
7. If one shot fails twice at the provider, stop retrying it. Reframe the still or use another model, and check the price against the approved ceiling.

Label AI content where the platform requires it.
