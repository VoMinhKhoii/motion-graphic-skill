# The direction sheet: let the owner mix the references

Load this at Step 5, once there are films, measurements and technique cards. In the worked example the agent did the combining and the owner picked from five finished ideas. Later its pace came from another maker's feature demos although it was a launch film, and nothing in the process caught the mismatch. The sheet puts each of those choices in front of the owner.

A direction is eight parts, and each part has one source.

| Part | It settles | Options come from |
|---|---|---|
| Pace | how often the film rests, its longest run, typing speed | `pacing.md`, `library/pacing.csv` |
| Look | the ground, framing and camera the owner's brand is staged in | "our own look" (the default) or a direction (`distilling.md` §2) |
| Opening | the first two seconds | H cards |
| Words | how lines arrive and leave | T cards |
| Product shots | how close, how cropped, what leads the eye | P cards, with C cards for framing |
| Transitions | how one shot becomes the next | X cards |
| Sound | what makes noise, and where it goes quiet | S cards |
| Ending | the last three seconds | E cards |

## Ask in three short rounds

Recommend an answer every time, and accept "you pick".

1. **Keep or drop.** Show 8–12 films, each with a frame, its rhythm and one line on why it is there. The owner marks each one: keep, drop, or "only for its ___". Ask what the film must not look like.
2. **Fill the sheet.** Show all eight parts already filled in from the films they kept, each with a frame and the number to hit. The owner changes a part by naming a film or a card: "pace from Grok Bot 1.0, opening H3". Show more options only for the parts they question.
3. **See it on their product.** Make three stills for each of two or three directions, using the owner's real screens: the sheet as filled, one safer, one braver. Each names the parts it changed. The owner picks one, or swaps a part.

"You pick, and show me" means: choose, give the reason in one line, and show it on the owner's screens, as a still in round 3 or on the storyboard. For a part that only reads in motion, render a test clip of a few seconds.

### When the owner pastes a sheet

A message that already lists parts with films or card codes answers rounds 1 and 2, and most of Step 1.

1. Check its numbers, links and timestamps against `library/pacing.csv` and the cards. Where they differ, use the library's and say so.
2. Look for clashes, and offer a named replacement for each.
3. Ask only for the lines of the sheet below that are empty. Find "Only ours" yourself. Say what you assume: the pace film's length, no voiceover, nobody on camera.
4. Send all of it as one numbered list with a pick for each, so "go" accepts everything. Their reply confirms the sheet. A launch film then goes to round 3, a feature demo straight to its storyboard.

## Rules for mixing

- **One film leads.** It sets the pace, and usually the look. Take from it every part it does itself, unless this kind of film rules it out (a demo never opens on a title), and let as few guests as possible fill the rest. Say it in one line: "Grok 4.5 leads with the pace, opening, transitions and sound; ChatGPT Work lends the words and the ending." In the worked example every one of the five ideas drew on two directions at most.
- **Never average two paces.** Pick one film of the same kind and about the same length (`pacing.md`).
- **The product beats the reference.** Its fonts, colours, icons and own motion stay. A reference decides staging and timing.
- **Borrow moves, never pictures.** No third-party footage, frames or music reaches the film, and no film's signature shot is copied whole.
- **Scale the times.** A card's times come from its own film. If the music hits on the first result at 11.6 s there, it hits on your first result, whenever that is.
- **Say why for every default.** "P1, because your input is a sentence" can be argued with. "Recommended" cannot.

## Clashes to catch before building

| On the sheet | Tell the owner |
|---|---|
| A launch film's pace on a feature demo, or the reverse | The two kinds rest at different rates; offer a film of the right kind |
| More movement than the pace has room for. The film's length × (1 − still %) is all the movement there is; add up one use of every card that moves the whole picture, from its recipe (P1 about 2.8 s, X6 2 s, X8 0.5 s). Over half is too much | Hold the camera (P3), cut to the result (X5) or grey the line out (X9), or pick a busier pace |
| A pace that holds still, with something flying or bursting (X6, X8, X12) | It breaks the stillness even when it fits. Offer X5, X9 or X3 |
| A typed headline on white (D1), or warm cream paper (D2), and nothing only this product owns | It will read as an OpenAI or a Claude film; name the motif first |
| A look that needs material nobody has: cut-outs (D3), macro footage (D4), hand drawing (D8) | What it costs in days, and the nearest look that needs none |
| S2, the product as the soundtrack, for a product that makes no sound | Offer S1 or S3 |
| A feature demo opening on H4, H5, H6, H7, H8 or H9 | Those suit a launch film; a demo starts inside the product (`branches.md`). Offer H1 if the product starts with typing, H3 if not |
| A feature demo whose pace film never shows its product (*Voice cloning quiz*) | It can't teach how to stage one; offer a demo that does |
| More than five source films (a card counts as the lead's when the lead uses it too) | Which guests to cut |

## The sheet

Write it to `film/direction.md` and keep it current.

```
Kind:           launch film or feature demo, target length
Post on:        platforms, so the shapes are known before the storyboard
Show:           the moments in order, or the one task and its example
Pace:           film · % still · rests a minute · one rest · longest run · typing speed
Look:           our own look, staged like <direction>
Opening:        card or film · the number to hit
Words:          …
Product shots:  …
Transitions:    …
Sound:          …
Ending:         …
Only ours:      the motif, and the product's own motion we will use
Not like:       films or accounts to avoid
Changes:        date, part, why
```

**Gate: the owner has confirmed the sheet.**

## What it feeds

- **Ideas (Step 7).** Every idea follows the sheet and names any part it changes. On-system ideas change none, a stretch changes one or two, the wildcard may change the look.
- **Storyboard (Step 8).** Beat times come from Pace. Show the Opening and the Ending at full size.
- **This film's checklist (`quality-bar.md` §2).** One checkable line per part.
- **Review (Step 12).** Compare the cut with the sheet, part by part. "Make it faster" changes the sheet first, then the film.

## Feature demos

One film leads everything; change single parts only where the owner asks. Skip the safer and braver versions. `branches.md` has the rest of the short route.
