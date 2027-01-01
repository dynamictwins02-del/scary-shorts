# scary-shorts

Makes short stick figure horror videos: `sh setup.sh`, then `python3 make_short.py stories/NAME.json videos/NAME.mp4`.
Add `--stills` to draw one picture per beat (`still0.png` ...) without rendering the video.

## Writing a story
- Original fiction only. 105 to 145 spoken words, 9 to 11 beats, finished length 42 to 58 seconds (the script stops at 59.5).
- First line is the hook. One clear situation, steady escalation, and an ending that changes what came before. Short sentences.
- Rotate the style: realistic, ghosts, internet horror, campus. Never reuse a premise or twist in `history.json`, and avoid the sets used in the last two entries.
- Build dread before the twist: three or more specific, sensory details (a sound, a smell, something cold, something almost normal), each worse than the last. Slow the scariest lines with beat `speed` .8 to .88. See `batch1_long.py`.
- Signature opening, same on every video: the light flickers on (engine does it, `opener` true by default), the action is already under way, and the first line states one strange fact calmly.
- Rotate the ending, never the same type twice in a row (check `ending` in `history.json`). Set the story's `ending`:
  - `monster`: show it. Last beat has `it`, size .6 or more, and a `blackout`; the camera lunges at its face by itself.
  - `mystery`: never show or explain it. Last line over `set: black`, or the hero alone with nothing there.
  - `narrator`: the viewer realizes the narrator was the problem all along. Plant two fair clues earlier.
- Suspense, not gore. No self-harm, no sexual content, no harm to children, no real people, brands or real crimes, never claimed as true.
- The stick figure `hero` must act in almost every beat, and the action must match the words.

## Story file
`{"slug","title","voice":"af_heart","speed":0.95,"beats":[...]}`. Voices: af_heart, af_bella, am_michael, am_fenrir, bm_george, bf_emma. A beat can have its own `voice`.

Beat: `set`, `cast`, `say`, `gap` (seconds of silence after speech), and optionally `msgs`, `pop`, `sfx`, `light`, `cam`, `blackout`, `still`.
- **set**: dorm door hall woods car stairs street library bathroom desk black
- **cast** item: `who` hero | friend | other | it (the black figure) | book (open book lying at x, y); `do` an action; `x` 0-1080; `to_x`; `y` offset from the floor (negative is up); `to_y`; `size` (0.8 normal); `to_size`; `face` 1 right, -1 left; `then` [[time, action], ...]; `from`/`until` movement times; `enter`/`exit` times
- **actions**: stand walk creep run back(walk backwards) read(open book) readup(looks up from it) readscared runbook phone reach knock scared look(over shoulder) crouch sit drive type sleep situp hide(lying flat, eyes wide; under the bed: x 380, y 0, size .5) bedphone(sitting up in bed texting) wave point talk loom crawl reachout fall
- **times** are seconds, or text such as "end+0.3", counted from the end of the speech
- **msgs**: [["them"|"me", text], ..., optionally ["typing",""]]. At most two short ones, or they cover the actors. The last appears at `pop`.
- **sfx**: [[name, time]]: buzz creak knock(three knocks after speech, use -1) step steps heart sting bang wind static breath scratch riser(ends on the scare; use end-2.2)
- **light**: flicker, dim. **cam**: push pull still shake zoom(slow creep in). **blackout**: time the screen cuts to black
- Close-ups without actors: `"scene":"door_feet"` or `"scene":"peephole"` in place of `set`. Use rarely.
- Positions that work: bed `x 380, y -205, size .62` with sleep/situp; sit on bed `x 420, y -60`; car driver `do drive, x 620, y -95, size .62`; car back seat `do sit, x 385, y -95, size .66`; desk chair `do type, x 410`; far end of hall `x 540, y -300, size .3` (list far actors first); in mirror `x 760, y -300, size .5`; stairs, each step is 92 right and 82 up from x 340.

See `stories/the-knock.json` for a full example.

## Captions
Always use popular horror hashtags, five per post, then swap in one that fits the story.
- YouTube description: teaser, then "Original fiction, made with AI narration.", then #shorts #horror #scary #scarystories #horrorshorts
- TikTok caption: teaser, then "Original fiction.", then #horror #horrortok #scary #scarystories #creepy. Do not mention AI narration in the caption; TikTok's own AI-generated label is used for that and is switched on by the owner when posting.
- Facebook: teaser, then "Original fiction, made with AI narration.", then #horror #scary #creepy #scarystories #reels
