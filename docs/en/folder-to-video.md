# From a folder of raw clips to a finished video

Place your footage in one folder and state what you want. The assistant reviews each shot, transcribes speech, proposes how to cut it, and delivers an MP4 or a package for CapCut. Original files are never modified.

**Requirements:** an assistant that can run commands and read skills, such as Claude Code; FFmpeg; and, for speech, `pip install faster-whisper` (about 1.6 GB is downloaded once; transcription then runs locally). Frames from your footage are viewed by the AI assistant you use.

## Steps

1. **Collect** the clips, photos and one licensed music track in a folder. Name a separate voice-over `loi-doc.mp3`.
2. **Ask:** "Edit a video from ‹folder›. Purpose: ‹…›. Audience: ‹…›. For ‹Reels, vertical›, about ‹30 seconds›. Review all footage first, then propose two cuts."
3. **Choose** a proposal and adjust it in plain language.
4. **Review the preview**, starting with the captions.
5. **Finish:** request the final MP4 (`dung/thanh-pham.mp4`), or the CapCut package (`dung/capcut`) with numbered clips, captions, music and instructions.
6. **Check:** ask for the `soat-video` agent, then watch the full video with sound yourself.

CapCut offers no public API and does not import timelines. The package relies on its official caption import. A ready-made project through `capcut-cli` is experimental, and CapCut 10 and later are reported to reject such projects; see [the CapCut notes](../../skills/dung-tu-thu-muc/references/capcut.md) (Vietnamese).

**Limitations:** no transitions, motion titles, stabilisation or multicam synchronisation. Testing used short clips; divide long shoots by day or location.
