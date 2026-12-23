# Production notes

Lessons from a finished 30-second film about an eclipse, a vinyl record and a flooded city. Follow the order; change the content.

## Order and cost

1. Contact with the user: idea, song, storyboard. Gate 1.
2. One still per shot. View them side by side. Redo stills until person, place and light agree.
3. One draft clip per shot. Contact sheet for each.
4. `beats.py` on the song, then `retime.py` per shot to the frame count between two cuts.
5. `sfx.py` for the cues, mix under the music, loudness to -14 LUFS.
6. Rough cut with music and logo. Strict review. Gate 2.
7. Final quality only for approved shots.

Ask for one credit budget per round and report what is left. Do not spend outside it.

## Frame arithmetic

Film time = song time minus the start offset. Frames for a shot = round((cut out - cut in) x 24). Count the frames of every part before joining; a two-frame error is visible on a hard beat.

## Shots

| Shot | First frame given to the model | Played | Reason |
| --- | --- | --- | --- |
| Drop wakes the eclipse | Drop above still water | Forward | The change is the shot |
| Man on the record | Close view from above | Forward | The person must be right when he is large |
| City rises | Finished city | Reversed, surge every 2 beats | Buildings cannot be invented by the model |
| Man, close | Behind his head, eclipse in front | Forward | The human moment before the climax |
| Flight to the logo | Logo frame above the flooded city | Reversed | The last frame carries the logo |

## Joining two shots with the same object

Compare the last frame and the first frame. If the eclipse gets smaller or darker across a forward move, the cut feels like a step back. Start the second shot zoomed and brighter with `retime.py --match-in 1.4,1.3,2.0`. Look for ghost edges where the interpolation meets fast buildings.

## Mistakes already made

- Started from low rooftops and asked for growth: the model invented Gothic spires.
- Started wide from above: the man came out short, in another coat, in daylight.
- Let the model end the flight: the sea city became land with streets.
- The first review was too kind. List faults before strengths.
- Put the web address on the golden light path: unreadable. Check end text at phone size.
