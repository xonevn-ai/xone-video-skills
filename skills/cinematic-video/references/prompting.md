# Prompting

The template and fault table work for any model. The credit table is for Google Flow only.

## Google Flow credits

Values checked 22 December 2026. Source: support.google.com/flow/answer/16526234

| Model | Use | Credits (Plus / Pro) |
| --- | --- | --- |
| Omni Flash 1.2, 360p | Drafts | 1 per second up to 10 s |
| Omni Flash 1.2, 720p | Finals | 3 per second up to 10 s |
| Upscale to 1080p | Delivery | 0 up to 10 s |
| Veo 3.1 Lite, 720p | Filler shots | 10 per 4, 6 or 8 s clip |

Seconds 11-15 cost double in Omni Flash, so stay at 10 s or less.

## Template

```
Single continuous shot, no scene cuts.
[Subject and one action]. [Setting, with the one surreal rule stated as plain fact].
Camera: [one move, height, lens].
Light: [source, direction, colour, haze].
Audio: [ambience, one key sound].
No on-screen text.
```

- State the surreal thing as ordinary fact: "The ocean is one giant spinning vinyl record." Avoid words such as "surreal", "epic", "masterpiece".
- Give physical detail that proves scale: foam at the edge, a tiny figure, haze between layers.
- Exclusions are short sentences. There is no negative prompt and no seed.
- For several beats in one clip use back-to-back timecodes that fill the length: [0-3s], [3-8s].
- Quote any spoken line and name the speaker.
- Repeat the same character sentence word for word in every shot and attach the same reference images.

## Prompts for a clip that will be reversed

Describe what the model must film, not what the viewer will see. Check what looks wrong backwards: falling water, smoke, walking, splashes. Exclude them ("no waterfalls, dry facades"). Turning discs, wind in cloth and camera moves reverse well.

| The film shows | Ask the model for |
| --- | --- |
| City rises from the sea | Finished city sinks straight down in steps, buildings keep their shape |
| Flight ends on the logo frame | Start on the logo frame, fly backward and descend |

## Common faults

| Fault | Fix |
| --- | --- |
| Unwanted cut | Put "single continuous shot" first |
| Camera ignores the move | Remove other motion, keep one move |
| Looks like a game render | Add lens, haze, imperfect surfaces; remove "8K", "hyperrealistic" |
| Person looks like a child from above | State height of the camera, adult proportions, coat length |
| Eclipse looks like fire | "thin, soft, silky corona, like an astronomical photograph, not flames" |
| Buildings change style | Make the finished building the first frame and reverse the clip |
| Character drifts | Fewer words, same references, view from behind |
| Muddy colour | Name two colours and one light source |
