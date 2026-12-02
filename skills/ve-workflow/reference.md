# ve-workflow reference

## edit-bible.md template

Copy this into the project folder. Keep it short enough to read in one pass. Conclusions only.

```markdown
# <Project title>

## Brief
- Genre / deliverable:            (e.g. YouTube long-form, 14 min)
- Audience:                       (who watches, where, on what screen)
- Purpose / success function:     (what they should feel, know or do; how it is measured)
- Platforms and specs:            (aspect ratios, max length, loudness target, captions)
- Deadline and review rounds:
- Decision-maker:                 (who approves; who else gives notes)
- References:                     (2–3 videos to beat, with what to take from each)
- Hard constraints:               (must-include shots, legal, music licence, names to spell right)

## Material
- Footage:                        (cameras, hours, formats, frame rates)
- Audio:                          (sources, sync status)
- Transcripts / logs:             (file names)
- Music:                          (tracks, licence status)
- Graphics / archival:            (status, rights)

## Current stage
<0–9 from ve-workflow, one line on where it stands>

## Structure
<the spine in 5–15 lines: beats, sections, or song sections; link the paper edit file>

## Decisions
- <decision> — <reason>
- Ethics calls also go here: frankenbites used or refused, reconstructions, re-timed archival, AI-generated voice or imagery, and anything shown to subjects or family for approval.

## Open notes
| # | TC | Severity | Note | Owner | Status |
|---|----|----------|------|-------|--------|

## Decision log
| Date | Change | Why |
|------|--------|-----|

## Measurements
<paste cut-analysis.py summary per version: v1, v2…>

Next: <one sentence>
```

## Stage worksheets

### 0 Brief — questions to settle before touching footage

1. Who watches, on what screen, with sound on or off?
2. What single feeling, idea or action should they leave with?
3. How will we know it worked? (metric, client sign-off, family's reaction, festival)
4. Hard length? Platform maximums?
5. Which deliverables and aspect ratios? (decide framing now; reframing later costs)
6. What must be in it? What must not?
7. Two or three reference videos, and the specific thing to take from each.

### 1 Ingest and logging — checks

- Folder and bin structure by day/camera/scene or by subject/theme.
- Audio synced; dual-system sound checked for drift.
- Transcripts for every interview or talk (searchable text beats memory).
- One pass watching everything. Mark moments with a reason ("laugh", "best line", "visual payoff").

### 2 Selects — checks

- Selects per scene/theme with a one-word reason per clip.
- Ratio of selects to footage written into the bible.
- Alternates kept on a separate track or bin, not deleted.

### 3 Structure — tools by genre

| Genre | Structure tool |
|---|---|
| Narrative | Script order as starting point; scene cards for restructuring |
| Documentary, interview, corporate | Paper edit from transcripts → radio edit (audio only) |
| Music video, montage, highlights, trailer | Beat map: song sections and downbeats as markers |
| YouTube | Hook / setup / escalation / payoff outline mapped to the title promise |
| Short-form | 3-line script: hook, turn, payoff (or loop point) |
| Ad | Message hierarchy: hook, brand, proof, call to action; cutdown plan |
| Memorial | Life chapters in order, with the music sections that carry them |
| Wedding | Timeline of the day; vows/speech audio as spine |

### 6 Review — severity scale (shared with ve-edit-review)

| Severity | Meaning |
|---|---|
| 1 | Breaks the purpose (wrong message, factual error, a name misspelled, legal issue, unwatchable) |
| 2 | Loses the audience (drag, confusion, weak hook, emotional beat missed) |
| 3 | Noticeable to a careful viewer (jarring cut, level jump, colour mismatch) |
| 4 | Polish |

## Genre → default deliverable checklist

| Genre | Typical deliverables |
|---|---|
| Narrative | Picture-locked master, stems (DX/MX/FX), caption file, trailer-ready selects |
| Documentary | Master, textless version, stems, caption file, archival/music cue sheet |
| Trailer | 2:00–2:30 trailer, teaser, 30/15/6 s social cuts |
| Music video | 16:9 master, 9:16 clip versions, lyric/visualizer variants |
| YouTube | 16:9 master, chapters list, 2–5 Shorts clips |
| Short-form | 9:16 master with burned-in captions, no-caption version for platforms that caption |
| Ad | Hero length + 30/15/6 s cutdowns, square and vertical versions |
| Corporate/education | Master, caption file, chaptered versions, transcript |
| Highlights/montage | Master, vertical cut |
| Memorial | Venue master (tested on the venue system), family share file, livestream-safe version |
| Wedding | Highlight film, feature/documentary edit, full ceremony/speeches, teaser |
