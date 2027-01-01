# Pacing: borrow it from a reference

Load this when the owner names a film whose speed they like, when you set the pace in the brief, or when a cut feels too fast or too slow. Different films keep different time, and a pace can be measured and copied like a colour.

## Measure it

```bash
python3 $SKILL/scripts/research/pace_profile.py my-film.mp4 --ref reference.mp4 [more.mp4 ...]
```

It prints, for each film: how much of it is still, how many times a minute it rests (half a second or more with almost nothing moving), how long a typical rest lasts, and the longest stretch without one, with the second that stretch starts at. A low-bitrate copy is fine: six films re-encoded at 700 kbit/s moved by 2 points of stillness at most.

It can't see typing speed. Step through the frames, note the first and last character, and the frame where Send is pressed.

`library/pacing.csv` already has these numbers for 121 films (36 launch films, 85 feature demos). Look there before downloading anything.

## Four ways to pace a film

Medians over the 121 films:

| Pacing | Still | Rests a minute | One rest | Longest run | Mostly | Films to watch |
|---|---|---|---|---|---|---|
| **Stops often:** short moves, a rest after each | 64% | 27 | 1.0 s | 4.0 s | feature demos (35 of 44) | Grok Bot *Cancel a phone plan*, Claude *Dispatch*, Manus *Browser Operator* |
| **Runs long:** several moves before a rest | 47% | 16 | 1.1 s | 7.3 s | launch films that show a lot | *Grok Bot 1.0*, *Claude Design*, *Grok 4.5* |
| **Holds still:** a fixed frame, one thing changes | 86% | 24 | 1.7 s | 1.4 s | single effects, APIs; half run under 16 s | Google *Ask Photos*, Claude *Computer use* |
| **Cuts hard:** the whole picture jumps | 58% | 25 | 0.8 s | 5.0 s | energy, when each shot reads in a second | *Arc for Students*, *Claude Fable 5* |

The sorting rule, in this order: 15 or more full-picture cuts a minute is "cuts hard", 75% still or more is "holds still", 20 or more rests a minute is "stops often", and the rest "runs long".

A rest lasts about a second in most films (half sit between 0.9 and 1.5 s). What separates them is how often they rest.

## Pick the right reference

- **Same kind.** A typical feature demo rests 24 times a minute and never runs past 4.0 s. A typical launch film rests 19 times and its longest run is 5.7 s.
- **Same length.** Films over a minute rest about 19 times a minute, with a longest run of 8 s. Films of 15 to 60 s rest about 23 times.
- **One maker can keep both.** Grok Bot's ten feature demos are 55% still with 24 rests a minute. Grok Bot's own 79 s launch film is 34% still with 14.

The worked example got this wrong once. The owner liked Grok Bot's feature demos, and a two-minute launch film was given their rhythm (56% still, 22 rests a minute). It still dragged in two places: a 122-character line typed at 18 characters a second, and friends picked one slow tap at a time. The final 95 s cut sped those up and rests 14 times a minute, which is the rhythm of Grok Bot's launch film.

## Turn it into targets

Write one line in `film/brief.md`, and time the storyboard to it:

> Pace: like *Grok Bot 1.0*. About 35% still, 14 rests a minute, 1 s each, no run over 10 s. Typing 20–25 characters a second, 0.5 s before Send.

- **Copy** how often it rests, how long a rest lasts, and the longest run.
- **Time typing on its own.** Measured speeds:

  | Film | Characters a second | Held before Send |
  |---|---|---|
  | Grok Bot, a 28-character question | 12 | not measured |
  | Grok Bot *Spending*, 20 characters | 16 | 0.8 s |
  | Grok Bot *Restaurants*, 53 characters | 19 | 0.4 s |
  | Grok Bot *Reports*, 57 characters | 23 | 0.9 s |
  | Worked example, final cut, 122 characters | 29 | 0.5 s |
  | Worked example, October cut, the same line | 41 | 0.05 s: felt rushed |

- **Don't copy** the speed of repeated taps. The viewer has understood them after the first (`motion-craft.md`, Pace).

## Check the cut

Run the script on the silent cut, then again on the final. Look at the longest run first: it is where viewers lose the thread. In the worked example the whole pizza split, 10 s, has no rest at all, and one 19 s feature demo opens with 11 s of movement. Neither was noticed until they were measured.

A number outside the reference's range is a question for the owner, not a failure. The worked example's final Vietnamese cut is busier than most launch films (38% still), and the owner called it good.
