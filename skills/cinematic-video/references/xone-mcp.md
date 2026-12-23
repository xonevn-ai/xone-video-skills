# XONE MCP (optional)

Only when the user has connected XONE. Guide: https://xone.vn/huong-dan/api. Trust the live tool list over this file.

- Server: `https://xone.vn/api/mcp`. In claude.ai the user adds it as a custom connector and signs in (OAuth, 2FA, daily credit cap). That connection covers image and video only.
- Music, library and music-video tools need an API key, set up in Claude Code or Claude Desktop. Never ask the user to paste a key into chat.
- Eligibility: AI Nâng cao or AI Chuyên nghiệp plan, verified account, 2FA.

## Order of calls

1. `get_balance`, then `list_models` or `suggest_models`. Models and prices are only reliable at runtime.
2. `check_prompt` and `optimize_prompt` for each shot.
3. `estimate_cost` for every shot. Show the user the total and wait for a yes.
4. `upload_file` for reference images. Images can be base64 up to 10 MB; audio and video must be https URLs.
5. `create_task` with the approved cost limit, then `wait_for_task` (up to 60 s per call) or `get_task`.
6. Look at the result before starting the next shot. Use `reuse_task_output` to carry a still into a video shot.
7. `cancel_task` refunds a queued task in full; a task already sent to a model is not refunded.

Useful when available: `create_element` and `generate_character_view_set` keep a character consistent; `create_video_project`, `draft_project_storyboard`, `run_video_project`, `export_video_project` build a multi-scene film from a song.

Confirm commercial rights: free or promotional credits are for personal use only.

## Notes

- Stills: `image_role: THAM_CHIEU`. Clips: `image_role: KHUNG`, one first frame only on this model.
- `reuse_task_output` turns a still into an input image; the id expires after 7 days.
- `list_models` accepts `view: summary` for a short list.
- Download through `proxyDownloadUrl` from `get_task` when the storage domain is blocked. Links last 24 hours.
- `search_songs` is a loose match. Read `bpm` and `key` with `get_song`, and read `usage`: the MCP does not grant a licence, and `previewUrl` is for choosing and for rough cuts, never for release.

If the connector is missing, say so and offer Google Flow (`prompting.md`) as the fallback.
