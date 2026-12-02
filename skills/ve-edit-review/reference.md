# ve-edit-review reference

## 1. Note format

Plain text or a table. One row per note. Paste open notes into `edit-bible.md` (`ve-workflow`).

```
CUT: <file name, version, date>   RUNTIME: <mm:ss>   BRIEF: <one line, or "(assumed) ...">
GUT: <3 lines: what it is about / what I felt / where I was lost or bored>
MEASURED: <cut-analysis.py summary line(s), plus reference line(s)>

| #  | TC          | Sev | Symptom (viewer)                         | Likely cause                         | Fix (option)                           | Owner                 |
|----|-------------|-----|------------------------------------------|--------------------------------------|----------------------------------------|-----------------------|
| 1  | 00:02:10    | 2   | Lost who the man in the car is           | His intro scene was cut at 00:00:40  | Restore 4 s of intro, or name him in VO| ve-story-in-the-edit  |
| 2  | 00:05:30–07:00 | 2 | Sag; I checked the time                 | Scene repeats the 03:00 argument     | Remove-a-scene test on 05:30           | ve-story-in-the-edit  |
| 3  | 00:06:12    | 3   | Jarred on the cut to the wide            | Eyeline flips screen direction       | Use B-cam over-shoulder instead        | ve-cutting-grammar    |
| 4  | whole       | 3   | Speech dips under music in 3 places       | Music not ducked                     | Dialogue-first mix to platform target  | ve-sound-music        |
| 5  | —           | 4   | Polish: 3 lower thirds outside title-safe| —                                    | Batch fix                              | ve-color-graphics-finish |
```

Rules:

- Timecode is the program timecode of the cut reviewed. For ranges, give in and out.
- Severity from the `ve-workflow` scale: 1 breaks the purpose, 2 loses the audience, 3 noticeable to a careful viewer, 4 polish.
- Symptom in viewer language, first person if it was your reaction.
- Fix is an option, phrased so the owner can reject it.
- Owner is a `ve-*` skill or a person.

Screening marks used during the uninterrupted pass: `?` confused, `zz` sag, `!` moved, `ha` laugh landed, `x` jarred, `~` unsure. (House convention for this pack.)

## 2. Screening protocols

| Screening | When | Who | Conditions | What it can tell you |
|---|---|---|---|---|
| Solo cold | After every full cut | The editor after a break, or another editor | Full screen, target device, normal level, no stopping | Gut reaction; obvious sags and confusions |
| Director / creator | Rough and fine cut | Owner of the piece | Same; owner watches without the editor narrating | Whether it is their story |
| Friends and family | Rough cut onward | 3–10 people who have not seen it | Unfinished sound is fine; say so | Story clarity only (Hamilton, Frame.io Insider) |
| Recruited / target audience | Fine cut, high-stakes work | Representative audience, questionnaire, discussion | As finished as possible | Where interest drops, what confuses, which characters work |
| Platform test | Online work after publish | Real viewers | Live | Retention, rewatch, drop points (`ve-youtube-longform`, `ve-short-form-vertical`) |
| Venue check | Memorials, events, cinema | You, in the room | Real projector and speakers | Brightness, legibility, level, aspect (`ve-memorial-tribute`, `ve-wedding-event`) |

Protocol for an audience screening:

1. Before: one sentence to the room on what is unfinished. Nothing about what the piece means.
2. During: sit where you can see and hear the room. Note restlessness, laughs, silence by timecode. Record room audio if allowed (Murch recorded the final *Ghost* preview and used it in the mix; Art of the Cut). Watching the audience rather than the screen is common practice but not a sourced Murch rule (heuristic).
3. After, written first, before discussion: what they remember, what confused them, where they lost interest, favourite and least favourite moment.
4. Then a short discussion. Do not defend the cut. Ask "what were you feeling at...?", not "did you like...?".
5. Same day: merge marks and answers into one note list. Locations from the audience, causes from you ("referred pain").

## 3. Symptom → cause → fix, by layer

### Story and structure

| Symptom | Likely causes | Fixes | Owner |
|---|---|---|---|
| Don't know what it is about by the end of the first act/minute | No question raised; opening is setup | Start at stakes; move the inciting moment earlier | `ve-story-in-the-edit` |
| Middle sags | Scenes that do not turn; repetition; subplot with no payoff | Remove-a-scene test; merge; cut subplot | `ve-story-in-the-edit` |
| Confused at a later point | Earlier orienting line or scene removed (referred pain) | Restore or replace the setup upstream | `ve-story-in-the-edit` |
| Ending feels unearned | Setup for the payoff missing or buried | Plant earlier; strengthen the turn | `ve-story-in-the-edit` |
| Ending drags | Shots or scenes after the answer; two endings | End at the answer; pick one ending | `ve-story-in-the-edit` |
| Viewer ahead of the film | Over-explained; redundant narration | Cut the second explanation | `ve-story-in-the-edit` |
| Subject misrepresented (doc) | Reordered or frankenbitten answers | Restore context; check against transcript | `ve-documentary-nonfiction` |

### Scene

| Symptom | Likely causes | Fixes | Owner |
|---|---|---|---|
| Scene starts slow | Entered at arrival, before stakes | Enter late, mid-action | `ve-story-in-the-edit` |
| Performance feels flat | Wrong take; cut on lines not reactions | Rebuild from line strings across takes; play on listener | `ve-narrative-scripted`, `ve-taste-foundations` |
| Emotional peak doesn't land | Close-up spent too early; cut away too soon; music over-telling | Withhold the close-up; hold longer; pull music and retest | `ve-taste-foundations`, `ve-sound-music` |
| Joke doesn't land | Cut too late after the punchline, or reaction too long | Trim to the button; test frame offsets | `ve-rhythm-pacing`, `ve-narrative-scripted` |
| Geography unclear | No establishing information; line crossed | Add orientation shot or sound; respect the axis | `ve-cutting-grammar` |

### The cut

| Symptom | Likely causes | Fixes | Owner |
|---|---|---|---|
| Unintended jump | Mismatch where the eye is; similar framing on both sides | Cut on motion; change angle by more; insert reaction | `ve-cutting-grammar` |
| Eye hunts after a cut | Eye-trace broken: centre of interest moves across frame | Choose shots whose interest sits near the previous out-point | `ve-taste-foundations` |
| Flash frame / stray frame | Leftover frames | Remove; re-check with `min` shot in cut-analysis | `ve-cutting-grammar` |
| Transitions feel cheap | Effect transitions instead of cuts | Replace with straight cuts or motivated dissolves | `ve-cutting-grammar` |
| Jump cuts look accidental | Style not committed | Commit (consistent rhythm, framing changes) or cover with B-roll | `ve-cutting-grammar`, `ve-youtube-longform` |

### Rhythm and pace

| Symptom | Likely causes | Fixes | Owner |
|---|---|---|---|
| Monotonous | Low CV; all shots similar length; constant music bed | Vary lengths; build and release; drop music in places | `ve-rhythm-pacing` |
| Exhausting | No breath after peaks; uniformly fast | Add held shots after peaks | `ve-rhythm-pacing` |
| Climax feels slower than build | Pacing curve falls in the last tenths | Accelerate into the peak; trim the approach | `ve-rhythm-pacing` |
| Cutting fights the music | Cuts off the beat without intent | Align to downbeats or phrase changes, or cut against on purpose | `ve-rhythm-pacing`, `ve-music-video` |

### Sound

| Symptom | Likely causes | Fixes | Owner |
|---|---|---|---|
| Lines hard to hear | Music masking; level jumps; noisy source | Dialogue edit, duck music, clean-up | `ve-sound-music` |
| Cuts feel bumpy though picture is fine | Audio hard-cut with picture; no room tone | Split edits (J/L), room tone fill | `ve-sound-music`, `ve-cutting-grammar` |
| Too quiet or loud versus other videos | Integrated loudness off target | Mix to the platform target, measured | `ve-sound-music` |
| Distorts on phones | True peak too high | Limit to the spec | `ve-sound-music` |
| Music feels generic or wrong | Temp love; cue under every scene | Fewer cues; choose by scene emotion | `ve-sound-music` |

### Image, text and finish

| Symptom | Likely causes | Fixes | Owner |
|---|---|---|---|
| Shots look different within a scene | Unmatched colour or exposure | Shot match, then grade | `ve-color-graphics-finish` |
| Text unreadable | Size, contrast, duration, safe areas | Restyle; hold text long enough to read twice | `ve-color-graphics-finish` |
| Captions wrong | Errors, timing, line breaks | Caption pass to style rules | `ve-color-graphics-finish` |
| Name or date wrong | Unchecked | Severity 1. Verify against source | owner of the brief |

### Platform and genre

| Symptom | Likely causes | Fixes | Owner |
|---|---|---|---|
| Early drop-off online | Opening doesn't pay the title/thumbnail promise | Re-cut the first 30 s | `ve-youtube-longform` |
| Swiped away | First second has no hook; text off-safe-zone | Rebuild the first second | `ve-short-form-vertical` |
| Brand unremembered | Brand late or absent | Brand early and often | `ve-advertising-marketing` |
| Learners lost | Steps skipped or too fast | Segment; signal; slow on the step | `ve-corporate-education` |
| Family upset (memorial) | Wrong photo, name, or song choice | Severity 1; verify with family | `ve-memorial-tribute` |

## 4. cut-analysis.py: running it

```
python3 ve-workflow/scripts/cut-analysis.py CUT.mp4                 # human summary
python3 ve-workflow/scripts/cut-analysis.py CUT.mp4 --json > v3.json # full cut list for spot-checks
python3 ve-workflow/scripts/cut-analysis.py REF.mp4                 # one or two genre references
```

Needs `ffmpeg` and `ffprobe` on PATH. Output fields (from the tool): duration, shots, ASL, median, min, max, CV, cuts in first 3 s and 10 s, cuts per minute in each tenth of runtime, cut times, integrated LUFS, LRA, true peak.

Threshold (`--threshold`, scdet 0–100, default 10): lower finds more cuts. Adjusting to roughly 6–8 for low-contrast material or 15–20 for footage with flashes is this pack's heuristic, not a documented ffmpeg recommendation. Always spot-check five cut times against the picture.

Sample output (synthetic 12-second test clip, three shots, generated to check the tool, 2026-12):

```
t.mp4  12.0s
  shots 3   ASL 4.0s   median 4.0s   min 3.0s   max 5.0s   CV 0.2
  hook: 0 cuts in first 3s, 2 in first 10s
  cuts/min by tenth: 0 0 0 50 0 50 0 0 0 0
  loudness: -21.7 LUFS integrated, LRA 0.1 LU, true peak -12.6 dBTP
```

Reading notes:

- Cuts per minute by tenth is noisy on short videos; one cut in a 1.2-second tenth reads as 50. Use it for pieces over about two minutes, or read raw `cut_times_s` instead.
- Median well below ASL means a few long holds; find them by sorting shot lengths from `--json`.
- Compare versions: paste each version's summary into `edit-bible.md` *Measurements* with the date.

## 5. Worked review (illustrative)

A 9-minute YouTube video essay, version 2. Reference: two channel videos the creator wants to beat.

1. Brief: "Explain why city buses bunch, for curious non-experts; success = average view duration and comments saying 'never thought of that'."
2. Uninterrupted pass on a laptop at normal level. Marks: `zz` 01:40–02:30, `?` 04:05, `x` 06:12, `zz` 07:30–08:40.
3. Gut: about bus bunching; liked the animation at 03:00; lost at 04:05 ("headway"?); last minute felt like a second ending.
4. Measured: the cut's ASL is about twice the references'; the pacing curve is flat in tenths 2–3 and falls in tenths 9–10; loudness 3 LU below the references.
5. Diagnosis: 01:40–02:30 is a history of the bus that the question doesn't need (story, sev 2). 04:05: "headway" is used before it is defined at 04:40 (referred pain; story, sev 2). 06:12: a jump cut in an otherwise B-roll-covered section (cut, sev 3). 07:30–08:40: a recap after the answer (story, sev 2). Loudness (sound, sev 3).
6. Notes ranked: three severity 2 story notes first, then two severity 3, then polish batched.
7. After fixes: re-run, re-screen with two people who haven't seen it.

## 6. Giving and taking notes

Giving:

- Start with what works, specifically, so it survives the fixes.
- Describe your experience with a timecode. Offer a fix only as an option.
- Separate taste from problems. Label taste notes "(taste)" and put them last.
- For a director or creator, raise purpose problems in conversation, not in a list.

Taking:

- Write every note down without arguing.
- Find the note behind the note: what did they feel, and where did that feeling start?
- Answer with versions, not explanations (Baxter shows Fincher options in the material; Art of the Cut).
- Try each serious note once, screen it, and keep what the screening supports.
- Log reversals in `edit-bible.md` with the reason.

## 7. Sources (all URLs checked 2026-12)

- Walter Murch, Art of the Cut interview on books and methods (dailies notes, referred pain, *Ghost* preview recording, scene cards, remove-a-scene): https://www.provideocoalition.com/aotc-murch-books/
- Walter Murch, *In the Blink of an Eye*, 2nd ed. (Silman-James, 2001), chapter "Seeing Around the Edge of the Frame" (scaled audience silhouettes by the monitor). Chapter list confirmed via https://www2.powells.com/book/in-the-blink-of-an-eye-a-perspective-on-film-2nd-edition-9781879505629
- Eddie Hamilton, Frame.io Insider, "The Rough Cut: M:I 7 Editor Eddie Hamilton Sets the Pace for Dead Reckoning Part One": https://blog.frame.io/?p=25210
- Kirk Baxter, Art of the Cut on *Gone Girl*: https://www.provideocoalition.com/art-of-the-cut-with-kirk-baxter-a-c-e-on-cutting-gone-girl-in-premiere/amp/
- Steve Hullfish, *Art of the Cut: Conversations with Film and TV Editors* (Routledge, 2017).
- Gabriella Oldham, *First Cut: Conversations with Film Editors* (University of California Press, 1992).
- Bobbie O'Steen, *The Invisible Cut* (Michael Wiese, 2009).
- `ve-workflow/scripts/cut-analysis.py` in this repository (fields, limits).
