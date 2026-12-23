# Break down a video, then make your own

Skill: `phan-tich-video`. Use it when a video moves you and you want that effect with your own story and character.

1. Send a link or a file. A file gives more accurate measurements.
2. The assistant splits the shots, measures pace and colour, finds the gesture or object that returns, and names the weak points.
3. It writes a new idea that keeps the storytelling method and replaces the characters, setting, gesture, dialogue and ending.
4. If you are the character, send three to six clear photos of yourself.
5. Approve a character sheet and one test shot before the whole film is made.

To measure a file only: `python3 skills/phan-tich-video/scripts/mo.py video.mp4` (needs FFmpeg, NumPy and Pillow).

To measure the acting and compare your cut with the reference: `python3 skills/phan-tich-video/scripts/cu-dong.py your-cut.mp4 reference.mp4` (also needs `pip install opencv-python-headless`). It removes the camera move, then lists the shots where people and things hardly move.

**Sound-off test before you post.** With no sound, a stranger should be able to say who they are, what binds them, which gesture returns, how time passes, and what the last line answers. If the film needs narration for that, fix the pictures first.

**For a shot-by-shot teardown,** install [rea-video](https://github.com/JuneYaooo/rea-video) (Apache-2.0) in its own environment. Its labels are guesses from the pictures, so review them.

**Limits:** the assistant cannot hear music, and dissolves may be missed. Do not reuse the frames, music, dialogue or faces of the original.
