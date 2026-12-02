---
name: ve-rhythm-pacing
description: Rhythm and pacing in the edit for any video. Covers Karen Pearlman's cutting rhythms (timing, pacing, trajectory phrasing; tension, release, synchronisation; physical, emotional and event rhythm), empirical shot-length research (James Cutting's average shot length and 1/f findings, Bordwell's intensified continuity, Barry Salt's statistics), average shot length (ASL), median shot length, cuts per minute, pacing curves, acceleration into a climax, breathing room, comic timing, cutting to music and the beat, and how to read the output of ve-workflow/scripts/cut-analysis.py. Use when a cut feels slow, rushed, flat or exhausting, when setting a target pace for a genre, comparing a cut against reference films, reading ASL or CV numbers, shaping a build to a climax, timing a joke, or cutting picture to music.
---

# Rhythm and pacing

This skill decides when cuts happen and how fast the piece moves, at three scales: the frame of a single cut (timing), the rate across a passage (pacing), and the shape of energy across a sequence or whole piece (trajectory). It also tells you how to read the numbers from `ve-workflow/scripts/cut-analysis.py` and gives measured reference ranges. It inherits priorities from `ve-taste-foundations` and leaves continuity mechanics to `ve-cutting-grammar`. Full data tables, worked readings and sources are in [reference.md](reference.md).

## Success function

Pacing works when the viewer stays in sync with the movement of the piece: never ahead of it (bored), never behind it (lost), and fresh at the end. Pearlman names the two jobs of rhythm: build cycles of tension and release, and synchronise the audience with the film (Pearlman, *Cutting Rhythms*). Measure it with:

- **Screening restlessness** at the same timecodes across viewers (`ve-edit-review`).
- **Retention curves** on platforms: dips mark where pace failed (`ve-youtube-longform`, `ve-short-form-vertical`).
- **The cut-analysis pacing curve** compared with a reference piece of the same genre (below).

## Decision procedure

1. **Find the rhythm sources in the material.** Physical (bodies, camera, objects in motion), emotional (performance energy), event (story beats) (Pearlman). Default: let the strongest source set the cut; in dialogue that is usually emotional rhythm, in action physical, in montage event or music.
2. **Choose a target pace from a reference.** Pick one or two finished works the piece should feel like. Measure them with `ve-workflow/scripts/cut-analysis.py`. Default: aim within the reference's ASL ±30%, then adjust by feel. Genre ranges are in the table below.
3. **Draw the trajectory before trimming.** Sketch the intended energy curve: where tension builds, where it releases, where it peaks. Default for story pieces: shots shorten through the setup, hold steady in the middle, shorten into the climax, lengthen in the ending (Cutting, "The evolution of pace in popular movies", 2016).
4. **Set timing cut by cut.** Choose the frame where the shot's energy turns: after a thought completes, at the peak or the start of a movement, on the beat or against it. Default: cut on the turn, not the stop (Pearlman; Dmytryk "cut in movement").
5. **Build runs, not alternation.** Group shots into fast passages and slow passages. Neighbouring shots in modern films correlate in length and form 1/f-like patterns (Cutting, DeLong & Nothelfer 2010). Default: change pace in phrases of several shots, not shot by shot.
6. **Give the big moments air.** After a peak, hold. Release is what makes the next tension readable. Default: the shot after a climax or revelation runs longer than its neighbours.
7. **Time comedy on the audience's laugh.** Let the setup land, cut to the reaction or button on the beat, hold for the laugh. Default: cut the button a beat early in rehearsal cuts and widen it after a test screening. **Heuristic.**
8. **Fit music deliberately.** Decide per section: cut on the beat (metric drive), cut on phrases (flow), or cut against the beat (tension). Default: cut on downbeats and phrase changes, not every beat (`ve-sound-music` owns music editing itself).
9. **Measure, then trust your eyes.** Run `ve-workflow/scripts/cut-analysis.py` on the cut and the reference. Treat numbers as symptoms. If a tenth of the runtime has the slowest rate and the screening dipped there, fix it; if the numbers differ from the reference but the screening worked, keep it.
10. **Re-watch at delivery speed and size.** A big screen takes longer to scan, so cutting that reads fine on a monitor can feel too fast in a theatre (Murch on screen size, *Blink*; Bordwell 2002 reports Michael Bay finding a draft of *The Rock* too rapid on a big screen). **Documented.** Judge theatrical work large and vertical work on a phone.

## Principles

1. **Rhythm is time, energy and movement shaped by timing, pacing and trajectory phrasing** (Pearlman, *Cutting Rhythms*, chs. on timing, pacing and trajectory phrasing). Control all three. Break: never; even a single long take has a trajectory.
2. **Performance guides the cutting** of emotional rhythm (Pearlman, ch. on emotional rhythm). Cut where the actor's energy turns. Break: when the performance is weak and pace must carry it; then cut away from the weak beats.
3. **Pace is a curve, not a number.** In popular films, shots shorten through the setup, stay level in the middle, shorten again through the climax and lengthen in the epilogue; the pattern is strongest in 1990–2015 films (Cutting 2016). **Documented.** Break: slow cinema and contemplative work flatten the curve on purpose.
4. **Shorter shots need more motion.** In contemporary films, shorter shots carry proportionally more motion; in older films there is no such link (Cutting et al., "Quicker, Faster, Darker", 2011). Do not cut static shots fast; cut busy shots fast. Break: graphic static montage (photos, title cards) cut to music.
5. **Phrase pace in runs.** Shot lengths in modern films correlate with their neighbours and approach a 1/f structure, most clearly in action films (Cutting, DeLong & Nothelfer 2010; Cutting, DeLong & Brunick 2018). Change speed in phrases. Break: deliberate shock cuts that interrupt a run.
6. **Faster is not stronger.** ASL fell from about 10.5 s (1930–55) to about 4.3 s (1990–2015) (Cutting 2016), but the decline appears to have stopped around 2000 (Salt 2022). Bordwell calls the fast style "intensified continuity": the same continuity logic at higher pitch (Bordwell 2002). Speed is one tool. Break: never treat a lower ASL as the goal.
7. **Tension needs release.** Unbroken intensity numbs; the audience stops tracking. Build cycles (Pearlman). Break: a final sustained push only when the release follows immediately after.
8. **Hold a cut long when undecided** (Dmytryk rule 2). Break: action and comic buttons.
9. **Music sets a grid; picture chooses when to obey.** Eisenstein's metric montage cuts to length like a musical measure; rhythmic montage follows movement inside the frame (Eisenstein, "Methods of Montage", *Film Form*). Mix them. Break: lyric and dance content where the beat grid is the content (`ve-music-video`).

## Reading `ve-workflow/scripts/cut-analysis.py`

Run: `python3 ve-workflow/scripts/cut-analysis.py VIDEO [--threshold 10] [--json]`. It detects cuts with ffmpeg `scdet`, then reports:

| Field | What it is | How to read it |
|---|---|---|
| `shots` | Detected shots (cuts + 1) | Sanity check against a manual count of the first minute |
| `ASL` | Mean shot length = duration ÷ shots | Compare with the genre table. Cuts per minute ≈ 60 ÷ ASL |
| `median` | Middle shot length | Shot lengths are right-skewed (Cutting et al. 2011), so the median is usually below the ASL. Median ≪ ASL means a few long holds dominate; use the median to compare cutting tempo (Redfern) |
| `min` / `max` | Shortest and longest shot | Min under ~0.3 s: check for false cuts (flashes, whip pans) or flash frames. Max: find it and ask if that hold is earned |
| `CV` | Std. dev. ÷ mean of shot lengths | Unevenness. Low CV = metronomic; high CV = sharp contrasts between fast runs and long holds. See bands below |
| `hook` | Cuts in first 3 s and first 10 s | Opening density. Compare with references in short-form and YouTube skills; not a quality score |
| `cuts/min by tenth` | Cut rate in each tenth of runtime | The pacing curve. Look for its shape, not its values |
| `loudness` | Integrated LUFS, LRA, true peak | Hand to `ve-sound-music` for targets |

**CV bands (heuristic, this pack's working calibration; verify on your references):** below 0.5 reads as even or metronomic; 0.5–1.0 is ordinary varied cutting; above 1.0 means long holds against fast runs. Shot lengths are roughly log-normal (log-transformed lengths are near-normal, Cutting et al. 2011), and a log-normal spread typical of features gives a CV near 1. Calibrate by running the tool on two references of the target genre.

**Reading the curve.**

- Classic story shape: higher rates early as the setup accelerates, a level middle, the peak in tenths 8–9, a drop in tenth 10 (Cutting 2016).
- A flat curve on a story piece means no build. A peak in tenth 3 with a sag after means the climax came early or the middle lacks event rhythm.
- On clips under about 60 s, each tenth is a few seconds and one cut swings the rate by 10–40 cuts/min. Read the cut list (`--json`, `cut_times_s`) instead.

**Know the detector's limits.** `scdet` misses dissolves, fades and soft cuts, and fires on flashes, strobes and fast pans (tool docstring). Lower `--threshold` (e.g. 5–8) for soft-cut material; raise it (15–25) for strobe-heavy music video. Spot-check five cut times against the picture before trusting the numbers.

## Genre reference ranges

ASL is the mean. Cuts/min ≈ 60 ÷ ASL. Sources and full tables in [reference.md](reference.md).

| Material | ASL | Cuts/min | Evidence |
|---|---|---|---|
| Hollywood early sound, 1930–55 | ~10.5 s | ~6 | Documented (Cutting 2016, 60 films) |
| Hollywood 1930–60, studio era | 8–11 s | 5–8 | Documented (Bordwell 2002) |
| Hollywood 1960–85 | ~7.0 s | ~9 | Documented (Cutting 2016) |
| Hollywood 1970s typical | 5–8 s | 8–12 | Documented (Bordwell 2002) |
| Hollywood 1990–2015 | ~4.3 s | ~14 | Documented (Cutting 2016) |
| Mainstream features today, any genre | 3–5 s | 12–20 | Documented (Bordwell, Artforum interview) |
| Fast action extremes | 2.2–2.7 s | 22–27 | Documented (*Rocky IV* 2.2 s, Cutting 2011; *The Crow*, *Sleepy Hollow* 2.7 s, Bordwell 2002) |
| Long-take studio extreme | 26.2 s | ~2 | Documented (*The Seven Year Itch*, Cutting 2011) |
| Modal (most common) shot in films | 2–3 s | — | Documented (Chen, Cai & Bao 2020) |
| Music video, one measured case | ~2 s | ~30 | Single case (Doxa Comunicación 2017) |
| Trailers, music videos, ads, short-form, YouTube | see reference | — | Practitioner heuristic; measure references |

## Taste: top tier vs competent

| Competent | Top tier |
|---|---|
| Trims every shot tighter to "keep it moving" | Shapes a curve: speeds up, slows down, places the release |
| Cuts on every beat of the music | Cuts on chosen beats and phrases; lets one shot ride across a bar for weight |
| Same pace through the whole piece | Pace that changes with what the viewer needs to absorb |
| Fast cuts on static shots | Fast cuts where motion carries them, holds where faces carry them |
| Cuts the laugh off | Holds for the laugh, then moves |
| Treats ASL as the target | Treats the screening as the target and ASL as a symptom |

**Amateur tells**

- Uniform shot lengths (CV well under 0.5) in non-musical content.
- A climax cut no faster, or slower, than the setup.
- No hold after the biggest moment.
- Cutting exactly on every beat for minutes at a time.
- Clipped reaction shots: the thought never lands.
- A long middle with a flat cut-rate curve and no event changes.
- Pauses removed from every line of dialogue, so performances lose breath.

## Diagnostic checklist

1. Can you draw the intended energy curve, and does the cut-rate curve roughly follow it?
2. Is the climax the fastest or most intense passage, and is there a release after it?
3. Is the ASL within the range of a named reference, or is the difference deliberate?
4. Is the median close to the ASL, or do a few long holds skew it, and are those holds earned?
5. Is CV in a sensible band for the genre?
6. Does pace change in phrases rather than random alternation?
7. Do the fastest runs use shots with motion?
8. Does every peak have a hold after it?
9. Do comic buttons leave room for the laugh?
10. Does music cutting mix on-beat, phrase and against-beat choices?
11. Did you spot-check the detector's cut list before trusting the numbers?
12. Did you watch at delivery size?
13. Do screening dips line up with flat or sagging tenths?

## Study list

- ***Whiplash* (2014, ed. Tom Cross).** Cutting to drum performance; how the final solo accelerates and where it holds.
- ***Mad Max: Fury Road* (2015, ed. Margaret Sixel).** Very short shots kept readable by centre framing; fast runs broken by quiet passages.
- ***Baby Driver* (2017, eds. Paul Machliss, Jonathan Amos).** Picture locked to the music track; note where it obeys and where it slips.
- ***Battleship Potemkin* (1925), Odessa Steps.** Metric and rhythmic montage; acceleration and the slowed pram.
- ***Hot Fuzz* (2007, ed. Chris Dickens).** Comic timing at high cut rates; fast inserts against held reactions.
- ***Tokyo Story* (1953, Ozu).** Pacing by holds; measure it with the tool and compare with any 2010s drama.

More in [reference.md](reference.md).

## Hand-offs

- Why a cut exists at all; emotion first: `ve-taste-foundations`.
- Match cuts, continuity, montage methods in full: `ve-cutting-grammar`.
- Music editing, loudness targets from the tool's output: `ve-sound-music`.
- Turning measurements into notes: `ve-edit-review`.
- Hooks, retention, opening density: `ve-youtube-longform`, `ve-short-form-vertical`.
- Genre pacing norms: `ve-trailers-promos`, `ve-music-video`, `ve-advertising-marketing`, `ve-highlights-montage`.
