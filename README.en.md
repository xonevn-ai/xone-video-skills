# XONE Video Skills

A free, curated set of AI agent skills for video production and tutorial writing, designed for Vietnamese first. Selected and maintained by [XONE](https://xone.vn); no XONE account is required. · [Tiếng Việt](README.md)

**31 bundled skills** from six open-source projects plus five by XONE, all under the MIT or Apache 2.0 licence. A further nine projects are linked only, because of licence, cost or size. Measurements and pinned commits: [catalog.json](catalog.json).

## Installation in Claude Code

```bash
git clone https://github.com/xonevn-ai/xone-video-skills
cd xone-video-skills
bash scripts/cai-dat.sh                 # 15 recommended skills into ~/.claude/skills
bash scripts/cai-dat.sh --tat-ca        # all 31 skills
bash scripts/cai-dat.sh yt-script       # selected skills only
```

The installer never overwrites an existing skill and downloads nothing. On claude.ai, compress one folder from `skills/` as a ZIP and upload it under Skills ([official guide](https://support.claude.com/en/articles/12512180)).

## Important notes

- **`dung-tu-thu-muc` was tested** on sample footage with Vietnamese speech, mixed orientations, photos, music and voice-over: it turns a folder of raw clips into an MP4 or a CapCut package. Among third-party skills only `ffmpeg-skill` has been executed. Their selection rests on source review, licences and third-party tests.
- **The hook score in `yt-script` is valid for English only.**
- **`shorts` depends on Remotion,** which is free for individuals and organisations of up to three people. Larger companies need a licence.
- **HyperFrames sends usage data by default outside Europe.** To disable it: `npx hyperframes telemetry disable`.

## Documentation

- **[Break down a video, then make your own](docs/en/video-breakdown.md)**
- **[Choosing a topic: a worked example](docs/en/topic-research.md)**
- **[From a folder of raw clips to a finished video](docs/en/folder-to-video.md)**
- [Creator guide](docs/en/creator-guide.md)
- [Choosing an AI voice](docs/en/voiceover.md)
- [References and test record](docs/nguon-tham-khao.md) (Vietnamese)
- [Third-party notices](THIRD_PARTY_NOTICES.md)

## Connecting XONE (optional)

[XONE](https://xone.vn) is a Vietnamese music platform with image and video generation tools and a music catalogue, available to AI assistants through MCP. Connection steps, account requirements and costs: [xone.vn/huong-dan/api](https://xone.vn/huong-dan/api) (Vietnamese). Generation through XONE consumes credits. These skills do not call XONE unless you have connected it.

## Licence

Work by XONE is released under the [MIT licence](LICENSE), excluding the XONE name and logo. Each third-party skill retains its own licence. XONE is not affiliated with those authors.
