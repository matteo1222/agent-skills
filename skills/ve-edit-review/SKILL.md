---
name: ve-edit-review
description: Critiquing a cut of any video, yours or someone else's. Covers the screening protocol (solo cold viewing, real playback conditions, test and friends-and-family screenings, recorded audiences), timecoded notes with a shared severity scale, measuring the cut with ve-workflow/scripts/cut-analysis.py (shot count, average shot length, rhythm variation, hook cuts, pacing curve, LUFS loudness and true peak), symptom to cause to fix tables for story, scene, cut, rhythm, sound, image and platform problems, Murch's "referred pain", and how to give and take notes with directors and clients. Use when asked to review, critique, give notes on, or "make better" an edit; before picture lock; after any full cut; when a client or audience says something feels off but cannot say what; or when comparing a cut against reference videos.
---

# Edit review

This skill turns watching a cut into a ranked list of fixes. It owns the screening protocol, the note format, the measurement pass with `ve-workflow/scripts/cut-analysis.py`, and the diagnosis that routes each problem to the skill that fixes it. It does not fix things itself; each table row names the owner. Note templates, the full routing tables, a worked review and sources are in [reference.md](reference.md).

## Success function

A review works when the notes, once applied, change how the next audience responds, and nothing at severity 1 or 2 reaches delivery. Measure it by:

- **Next screening.** The sags and confusions logged last time are gone, and no new ones appeared where you cut.
- **Note quality.** Every note has a timecode, a severity, and an observed symptom; owners can act on it without a meeting.
- **The decision-maker.** The director, creator or client agrees the notes describe their experience, even when they reject a fix.

Severity uses the shared scale from `ve-workflow`: 1 breaks the purpose, 2 loses the audience, 3 noticeable to a careful viewer, 4 polish.

## Decision procedure

1. **Read the brief first.** Purpose, audience, platform, length, success function, from `edit-bible.md` or the user. A note is only right relative to what the piece is for. Default: if no brief, write a one-line assumed brief and mark it "(assumed)".
2. **Set real playback conditions.** Full screen, intended device or screen size, sound at normal listening level, captions as they will ship. Vertical work on a phone. Venue work on the venue system if you can. Default: the audience's most common screen.
3. **Screen once without stopping.** Do not pause, scrub, or take long notes. Mark only a timecode and a one-word reaction: `?` confused, `zz` sag, `!` moved, `ha` laugh landed, `x` jarred. There is only one first viewing; protect it (Murch, Art of the Cut).
4. **Write the gut summary.** Three lines, before any analysis: what it is about, what you felt, where you were lost or bored. This is the note the audience would give.
5. **Measure.** Run `python3 ve-workflow/scripts/cut-analysis.py CUT` and the same on one or two reference videos in the genre. Read it with the table below. Numbers locate problems; they do not prove them. Default: threshold 10; drop to 6–8 for soft-contrast footage, raise to 15–20 if flashes and pans fire false cuts (spot-check five cut times).
6. **Second pass: diagnose.** Go to each mark. Name the symptom in viewer terms, then find the cause with the tables below. Check upstream: a sag at minute 9 may come from a scene at minute 3 that already told us everything ("referred pain", Murch). Default: look one structural level up before you trim.
7. **Write notes in the house format.** `TC | Sev | Symptom | Likely cause | Fix (option) | Owner skill`. Symptom is what the viewer feels; fix is a proposal, not an order.
8. **Rank and cap.** Sort by severity, then by runtime affected. Lead with at most five notes at severity 1–2. Batch severity 4 into one line per category. Default: a review over 25 notes is a structure problem; say so instead.
9. **Screen with others when the cut is whole.** Friends and family first for story, then a recruited or target audience when the stakes justify it. An early screening without finished sound or music tests story only; say so to the room (Hamilton, Frame.io Insider). Record the audience's audio if you can; Murch recorded a final preview on *Ghost* and played it during the mix (Art of the Cut).
10. **Interpret audience notes.** Audiences are reliable about where they felt something and unreliable about why or what to do (Murch's "referred pain"). Trust the location, diagnose the cause yourself. Repeat a fix until the specific complaint stops (Hamilton: the *Dead Reckoning* car chase was trimmed until audiences stopped calling it too long).
11. **Log and re-measure.** Put open notes into `edit-bible.md` (`ve-workflow`). After fixes, rerun `cut-analysis.py` and paste the summary under *Measurements*, so versions are comparable.

## Reading cut-analysis.py output

The tool measures; `ve-rhythm-pacing` and `ve-sound-music` own the norms. Use the numbers to point the second pass.

| Output | What to check | Route |
|---|---|---|
| `ASL`, `median` far from the reference | Pace off-genre; median below ASL means a few long holds inflate the mean | `ve-rhythm-pacing` |
| `CV` low compared to reference | Monotone rhythm: every shot similar length, no breathing or acceleration | `ve-rhythm-pacing` |
| `max` shot an outlier | Find it in `cut_times_s`. Either a deliberate hold (keep) or a forgotten sag | `ve-taste-foundations`, `ve-rhythm-pacing` |
| `min` very short | Flash frames or false detections. Spot-check; real flash frames are a severity 3 note | `ve-cutting-grammar` |
| `cuts_first_3s`, `cuts_first_10s` | Hook density versus references. Zero is not wrong for drama; it is a red flag for short-form and ads | genre skill |
| `cuts/min by tenth` | The pacing curve. Flat when the story escalates, or falling into the climax, is a structural note | `ve-rhythm-pacing`, `ve-story-in-the-edit` |
| `integrated LUFS`, `true peak` off the platform target | Loudness and clipping | `ve-sound-music` |
| `LRA` very wide or very narrow for the venue | Dialogue lost on phones, or a flat mix | `ve-sound-music` |

Limits (from the tool's own docstring): scene detection misses dissolves and fades and can fire on flashes and fast pans. Treat `cut_times_s` as a draft. For one-take or dissolve-heavy work, use the loudness numbers and trust your eyes for the rest.

## Symptom → cause → fix (summary)

Full tables by layer are in [reference.md](reference.md). The most common:

| Symptom (viewer) | Usual cause | Fix | Owner |
|---|---|---|---|
| "Slow" in the middle | A scene that does not turn; information repeated | Delete or merge the scene before trimming frames | `ve-story-in-the-edit` |
| Confused who/where/why | Missing setup, or a cut removed the line that oriented us | Restore setup earlier; check referred pain upstream | `ve-story-in-the-edit` |
| Emotional beat does not land | Cut before the reaction; music telling us what to feel | Hold on the listener; pull the music and retest | `ve-taste-foundations`, `ve-sound-music` |
| Cut "jumps" unintentionally | Eyeline, screen direction or match broken where the eye is | Recut on motion, insert a reaction, or flip coverage | `ve-cutting-grammar` |
| Rushed and tiring | No release after peaks; uniform short shots | Add a breath shot after each peak; vary lengths | `ve-rhythm-pacing` |
| Starts slow | Setup before stakes | Start at the first moment something is at stake | `ve-story-in-the-edit`, genre skill |
| Ending drags | Shots after the answer; two endings | Stop at the answer | `ve-story-in-the-edit` |
| Dialogue hard to follow | Level jumps, music masking speech, missing room tone | Dialogue edit and mix | `ve-sound-music` |
| Looks cheap | Shots don't match; text outside safe area; inconsistent type | Match, grade, fix titles | `ve-color-graphics-finish` |
| Viewers drop at a point (platform) | Promise broken, or a dead stretch | Read the retention graph at that timecode | `ve-youtube-longform`, `ve-short-form-vertical` |

## Principles

1. **Trust the location, not the diagnosis.** Audiences point at where it hurts, but the cause is often elsewhere (Murch, "referred pain"; on *Ghost*, the fix for one complaint was an earlier scene). **Documented.** Break: technical notes ("I couldn't hear that line") are usually literal.
2. **Notes describe experience.** Write "I lost track of who the man in the car is", not "add a close-up". The owner may find a better fix. **Consensus** (Hullfish, *Art of the Cut*; Oldham, *First Cut*). Break: severity 1 factual and legal errors; state the fix.
3. **One first viewing.** First reactions are data that cannot be recovered; record them before analysis (Murch, Art of the Cut). **Documented.** Break: never.
4. **Judge at real speed and real size.** Never approve or condemn a cut from a scrub or a thumbnail. Murch keeps scaled audience figures by his monitor to remember the screen's real size (*Blink*, "Seeing Around the Edge of the Frame"). **Documented.** Break: none.
5. **Structure before trim.** A sag is more often a scene problem than a frames problem (Murch's remove-a-scene test). **Consensus.** Break: when the structure is locked by contract; then trim within scenes.
6. **Answer with the cut, not an argument.** Baxter does not debate Fincher verbally; he shows options in the material (Art of the Cut). **Documented.** Break: notes about purpose or ethics, which need a conversation.
7. **Try every serious note once.** Make the version; screen it; let the cut decide. **Heuristic** (common practice). Break: notes that would change what a real person said or meant (`ve-documentary-nonfiction`).
8. **Measure against a reference, not a rule.** Compare to two videos the brief wants to beat. Norms vary by genre and era (`ve-rhythm-pacing`). **Heuristic.** Break: platform specs (loudness, safe zones) are rules; check them against the spec.
9. **Cap the notes.** A cut with forty notes needs a structural pass, not forty fixes. **Heuristic.** Break: final polish passes, where a long list of severity 4 notes is normal.

## Taste: top tier vs competent

| Competent | Top tier |
|---|---|
| Lists everything noticed | Ranks by what costs the audience most, and stops |
| Notes where it hurts | Finds the upstream cause, often minutes earlier |
| Prescribes fixes | Describes the experience, offers options, lets the editor solve |
| Reviews in the timeline | Reviews in the audience's conditions, then goes to the timeline |
| Takes audience fixes literally | Takes audience locations literally and their fixes as hints |
| Measures nothing | Uses numbers to find, eyes to judge |

**Amateur tells (in a review)**

- Notes without timecodes, or "feels long" without where.
- Fixes prescribed frame by frame on a cut whose structure fails.
- Taste notes ("I'd use a different song") mixed in with severity 1 problems, unranked.
- Judging from a laptop with speakers muted.
- Quoting a pacing number as if it were a verdict.

## Diagnostic checklist

1. Did you read the brief and success function before watching?
2. Did you screen once, uninterrupted, at real size and level?
3. Did you write the three-line gut summary before analysing?
4. Did you run `cut-analysis.py` on the cut and at least one reference?
5. Did you spot-check the detected cut times?
6. Does every note have a timecode, severity, symptom and owner?
7. For each sag or confusion, did you look upstream for the cause?
8. Are severity 1–2 notes at the top and capped at about five?
9. Are loudness and true peak within the platform target (`ve-sound-music`)?
10. Is all on-screen text inside safe areas and spelled right (`ve-color-graphics-finish`)?
11. Did an outside viewer see the cut, and are their notes logged?
12. After fixes, did you re-screen and re-measure?

## Study list

| Work | Watch or read for |
|---|---|
| Murch, Art of the Cut interview on books and methods | Dailies notes, referred pain, recording the preview audience |
| Hamilton, Frame.io Insider on *Mission: Impossible – Dead Reckoning* | Screening without finished sound, trimming a chase until the note stops |
| *Apocalypse Now* (1979), *Redux* (2001), *Final Cut* (2019) | Review three cuts of one film: what the added scenes cost |
| *Blade Runner* theatrical (1982) vs *The Final Cut* (2007) | How narration and an ending change a review's verdict |
| Your own cut, run through `cut-analysis.py` beside two references | Where your curve departs from theirs, and whether you meant it |

## Hand-offs

- `ve-workflow`: severity scale, `edit-bible.md` open notes and measurements.
- `ve-story-in-the-edit`: structure, deletions, openings and endings.
- `ve-taste-foundations`: whether a cut works; emotion versus continuity.
- `ve-rhythm-pacing`: reading ASL, CV and the pacing curve; drag and rush.
- `ve-cutting-grammar`: unintended jumps, eyelines, transitions.
- `ve-sound-music`: loudness targets, dialogue clarity, music choices.
- `ve-color-graphics-finish`: shot matching, text, captions, delivery specs.
- Genre skills for genre norms: `ve-narrative-scripted`, `ve-documentary-nonfiction`, `ve-trailers-promos`, `ve-music-video`, `ve-youtube-longform`, `ve-short-form-vertical`, `ve-advertising-marketing`, `ve-corporate-education`, `ve-highlights-montage`, `ve-memorial-tribute`, `ve-wedding-event`.
- `ve-master-editors`: a model scene to measure the fix against.
