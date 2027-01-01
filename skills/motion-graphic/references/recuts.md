# Re-cuts: new pacing, new ratios, new languages, a newer app

Load this when the film already exists and something about it has to change. In the worked example the film was signed off in October and re-cut in December: a longer version, a shorter one, two languages, then a 16:9. Most of what went wrong was an approved thing lost along the way.

## Before touching anything

1. **List what is approved.** Write the last approved version's beats in `film/beats.md`: every scene with its start time, every morph and transition, every on-screen action (select, delete, retype), and the wording. A re-cut keeps all of them unless the owner removes one. One December version simplified the opening morph and dropped the delete-and-retype beat; the owner's answer was that this was an edit of the movement, "not like a complete revamp".
2. **Work in a copy.** Keep the approved version's source, takes, mix and masters untouched and able to render. Archive them at every delivery, for every language. The first Vietnamese edit was made two days after the archive and lost, so its later changes had to be spliced into the finished video.
3. **Compare every screen with the current build.** Put a frame of each product screen in the film next to the same screen in today's app, on every platform shown. The December cut was rendered three times before anyone did this. Most of its mobile screens were out of date, and so was the web app.
4. **Check that nobody else is on it.** Look for a running render and for other sessions or teammates holding the same film. Two sessions once rendered the same 16:9 films at once, one of them from source that was missing the framing fixes. One owner per output file.

## Changing the pace

`motion-craft.md`, Pace, says what should be quick and what should hold, and `pacing.md` how to match a reference. To change it without rebuilding scenes:

- Give each scene a table of pairs, `[new second, original second]`, and read the scene's clock through it: `s = interpolate(elapsed, newTimes, originalTimes)`. Every reveal, camera key and tap that is driven by `s` moves together.
- Run the sound cues through the same table, so clicks stay on their taps. Then re-mix; never stretch the finished mix, because that drags the music.
- Play the music at its own speed. To shorten it, cut whole bars and crossfade.
- **Recordings do not follow the table.** `Clips` plays each segment in a `<Sequence>` on the composition's clock, so a remapped `s` shows the wrong segment. For a scene built on recordings, edit the segment list (`t0`, `t1`, `src`, `rate`) instead.
- Change what is slow or rushed, then check the total. Making everything slower by the same amount is how the 83 s film became a dull 120 s one.

## Adding a ratio later

A composition that renders in the new ratio has not been framed for it. Before the full render, take two stills a second through the whole film in the new ratio, in every language, and look at every scene. Going from 4:5 to 16:9, the worked example needed these fixes:

| Shot | What broke in 16:9 | Fix, for 16:9 only |
|---|---|---|
| Typing in the browser | the camera followed the caret and cut off the start of the sentence | hold on the whole sentence |
| Friends joining a split | avatars cropped by the shorter frame | pull back and re-centre |
| Dragging the split bar | the phone ran off the right edge | keep the phone centred while the finger moves |
| Two result cards | the headline overlapped the taller card, in one language only | smaller cards, placed lower |
| Corner clock | sat on the web app's sidebar | move it to the other corner |

Branch each fix on the ratio so the approved cuts do not move, and leave the scene times alone. Then prove the timing is the same:

```bash
python3 $SKILL/scripts/delivery/compare_cuts.py approved_4x5.mp4 new_16x9.mp4 --starts 0,27.75,29.6
```

It compares frame counts and audio, and lines up the motion scene by scene. The 16:9 film matched the 4:5 to within a frame in all 14 scenes.

The same film can still feel faster in 16:9. On a phone held upright, a 1920 px wide frame is shown at the same width as a 1080 px one, so its UI is much smaller: the friend-picking sheet came out about 2.4 times smaller than in 4:5, with the same time to read it. If the owner says a new ratio is too fast, run the comparison first, then offer tighter framing or longer holds on the two or three quickest beats.

## Another language

- Start from the last approved film in that language: its wording, its meals or sample data, its examples. The owner rejected a translated English demo: "you should reuse our wording in the previous vietnamese version? not invent new vocab and demo?"
- Record the app in that language with data that belongs to it.
- Sentence lengths differ, so typing, holds and card heights do too. Check overlaps in each language.
- When a fix lands in one version, list every other version (language and ratio) and apply it there, or write down why not.

## Rendering and joining

- Preview the changed scenes at low resolution first. A 20-minute render is a poor way to find a cropped avatar.
- Re-render only the changed frame range, then join. Before joining new frames to an old master, render one frame of an unchanged scene from the source and compare it with the master at the same frame. If they differ beyond encoder noise, the source is not the one that made the master.
- Split a long film into ranges at scene starts. Check each part's frame count, then the total, then look at the frames on both sides of every join.
- Watch memory and disk. On an 8 GB Mac, closing the simulator and the dev server was needed to keep a render moving.
