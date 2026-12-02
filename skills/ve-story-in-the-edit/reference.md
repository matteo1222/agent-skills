# ve-story-in-the-edit reference

## 1. Logging template

One row per moment worth remembering. Keep it in a spreadsheet or the NLE's markers, exported to a file named in `edit-bible.md`.

| Clip | TC in | TC out | Who / what | Moment | Why it matters | Tag |
|---|---|---|---|---|---|---|
| A012_C004 | 01:02:14:03 | 01:02:31:10 | Maria, kitchen | Laughs, then stops mid-sentence | First crack in her composure; possible turn | turn, emotion |

Rules (Murch, Art of the Cut interview on dailies notes):

- Write the reason, not a grade. "Good" is useless when the story changes.
- Note odd, specific details. They trigger memory later.
- Note the room: who reacted, what the director said.
- Log during the first viewing. A second viewing cannot recover the first impression.

Tags to standardise: `turn`, `laugh`, `best line`, `visual payoff`, `B-roll`, `bridge`, `opening?`, `ending?`, `problem` (tech or legal).

## 2. Selects formats

| Material | Format | Source |
|---|---|---|
| Scripted dialogue, heavy coverage | **Line strings / selects sequences.** Each take split at the same edit points, all readings of a line in a row, takes ordered back to front. A three-minute scene becomes about twelve minutes of selects | Baxter, Art of the Cut (*Gone Girl*); Hamilton, Frame.io Insider (*Dead Reckoning*: "line strings", one setup per track, sub-clips colour-coded by character) |
| Interviews | Transcript highlights grouped by theme or question, one clip per thought, with a one-line summary | Audette, Art of the Cut (Frontline) |
| Vérité / observational | Scene stringouts: each event as one sequence, best moments marked | Practitioner heuristic (documentary consensus) |
| Action | Short action beats; strongest clips marked as dailies arrive | Hamilton, Frame.io Insider |
| Music-led | Performance passes stacked as multicam by song section | `ve-music-video` |

## 3. Paper edit and radio edit

**Paper edit.** A document of transcript excerpts in proposed order, each with clip name and timecode. Rules:

1. One idea per paragraph. If two excerpts make the same point, keep the stronger and log the other as alternate.
2. Mark bridges you lack ("need: transition to 1990") instead of writing narration at once.
3. Read it aloud at the speakers' pace and time it. Do not estimate from word count; speakers differ. A paper edit at double the target length is normal.

**Radio edit (radio cut).** Cut only the audio of the paper edit on the timeline. Rules:

1. Listen with eyes closed. If it works as radio, it is a story (Audette, Art of the Cut).
2. Leave gaps where picture will carry meaning; mark them.
3. Do not fix tone or jump cuts yet; B-roll and cutaways will cover them.
4. Only then lay picture.

Term note: "radio cut" is the common trade term; no guild or school standard defines it (searched 2026-12, none found).

## 4. Scene cards (Murch's method)

From the Art of the Cut interview with Murch (checked 2026-12):

- One card per scene, five or six words at most.
- Card colour = the scene's emotional tone.
- Card size = the scene's weight.
- Turning-point scenes rotated 45° into a diamond.
- Cards on a wall show the film's structure at a glance: runs of one colour, missing diamonds, clusters of small cards.

He also hangs still frames from every camera setup in a scene, so the whole scene's material is visible at once.

Use for: features, long documentaries, series. For short work, a list in `edit-bible.md` *Structure* is enough.

## 5. Shooting ratios and assembly lengths

Ratios tell you how much selection is ahead and why logging matters.

| Figure | Value | Confidence | Source |
|---|---|---|---|
| Average theatrical feature ratio | About 20:1 | Reported (Murch, *In the Blink of an Eye*, as quoted secondarily; print copy not checked) | Secondary: cinemontage.org (checked 2026-12) |
| *Apocalypse Now* footage | About 1,250,000 ft, about 230 h, against a release of about 2 h 25 min | Documented | https://cinemontage.org/walter-murch-apocalypse-now/ (checked 2026-12) |
| *Apocalypse Now* first assembly | None was ever completed; Murch estimated one would have run six or seven hours at least | Documented | same |
| *The Conversation* first assembly | About 4.5 h, final about 2 h | Documented | https://www.webofstories.com/play/56372 (checked 2026-12) |
| *The Talented Mr. Ripley* first assembly | 4.5 h; at least two hours removed | Documented | https://www.provideocoalition.com/aotc-murch-films/ (checked 2026-12) |
| *Particle Fever* | About 500 h of shot and archival material, no script | Documented | same |
| Ken Burns documentaries | 40:1 to 75:1 by his own account | Documented | https://www.pew.org/-/media/assets/2020/01/atf-transcript_episode-73_final.pdf (checked 2026-12) |
| Frontline documentaries | About 200:1 (Audette) | Documented | https://www.provideocoalition.com/art-of-the-cut-with-steve-audette-of-frontline/amp/ (checked 2026-12) |
| *Mad Max: Fury Road* | About 480 h of footage; three months to watch | Reported (press, via Wikipedia) | https://en.wikipedia.org/wiki/Mad_Max:_Fury_Road (checked 2026-12) |

Rule of thumb: plan logging time at least equal to footage duration (practitioner heuristic; it is the floor, since everything must be watched once).

## 6. Restructuring moves

| Move | Use when | Example |
|---|---|---|
| Delete a scene | It repeats information or emotion | Murch on *Julia*: removing a flashback clarified the story (Art of the Cut) |
| Delete, then replace | A cut scene carried an arc beat | Murch on *The English Patient*: a cut scene's arc job given to a replacement (Art of the Cut) |
| Restore | A late scene stopped working after a cut | Murch on *Ghost*: the complaint was about one scene, the fix was an earlier "shirt" scene (Art of the Cut) |
| Turn a scene into a dream or flashback | Coverage is incomplete or logic is missing | *The Conversation*: partly shot scene recast as a dream (Web of Stories) |
| Pre-lap / post-lap | A transition needs a bridge or a reveal needs delay | *Ripley* post-lap at the murder; *Particle Fever* pre- and post-laps (Art of the Cut) |
| Re-spine | The footage's real subject differs from the plan | *Annie Hall* (AFI catalog; Rosenblum) |
| Braid | Several storylines must peak together | *Gone Girl* late montage (Baxter); *Dunkirk* three timelines (`ve-master-editors`) |
| Compress connective tissue | Routine action, travel, arrivals | Fincher's "shoe leather" (Baxter, Art of the Cut) |

## 7. Openings and endings

**Openings.** Test each against these questions:

1. Does the first scene tell the audience what kind of piece this is (genre contract)?
2. Is a question raised that the piece will answer?
3. Is the most compelling material held back for later, or spent too early? Spend enough to earn attention, hold back the payoff.
4. Would the piece start better at the second scene? (Cut the first scene of the assembly as a test.)

Platform openings (hooks, first second, first 30 s) belong to `ve-youtube-longform`, `ve-short-form-vertical` and `ve-advertising-marketing`.

**Endings.**

1. Stop at the answer. Every shot after the emotional resolution costs.
2. One ending. If the cut has two, choose one; the other usually belongs earlier or nowhere.
3. Echo the opening when the arc is a change: the same image or line, now read differently.
4. An abrupt ending works when the story's violence or suddenness is the point (*Bonnie and Clyde*, Dede Allen; see `ve-master-editors`).

## 8. Worked analysis: interview-led 10-minute piece

1. 6 h of interviews, 3 h of B-roll. Log all of it (about 9 h). Transcripts for the interviews.
2. Paper edit: 34 excerpts, about 24 minutes read aloud.
3. Spine: "A baker who nearly lost her shop finds out what her neighbourhood owed her." Every excerpt tagged *loss*, *community*, *turn*, or *other*. Drop *other* first.
4. Radio edit: 15 minutes. Eyes-closed listen shows two excerpts making the same point about debt; keep the more specific one.
5. Remove-a-scene test on the founding story: without it, the stakes of losing the shop are unclear. Keep it, but shorten it to its single best anecdote.
6. Opening test: the assembly starts with the founding; moving the eviction-notice moment first raises the question immediately.
7. Ending test: the assembly ends on a thank-you montage after the crowd scene. Cut it. End on her line in the full shop.
8. Picture laid. Screen cold (`ve-edit-review`).

## 9. Bibliography

Primary texts

- Walter Murch, *In the Blink of an Eye*, 2nd ed. (Silman-James, 2001). Chapters confirmed via the publisher listing include "Cuts and Shadow Cuts", "Why Do Cuts Work?", "Most with the Least", "The Rule of Six", "Seeing Around the Edge of the Frame", "Dreaming in Pairs".
- Michael Ondaatje, *The Conversations: Walter Murch and the Art of Editing Film* (Knopf, 2002).
- Ralph Rosenblum and Robert Karen, *When the Shooting Stops... the Cutting Begins: A Film Editor's Story* (Viking, 1979).
- Sam O'Steen as told to Bobbie O'Steen, *Cut to the Chase* (Michael Wiese, 2002).
- Bobbie O'Steen, *The Invisible Cut* (Michael Wiese, 2009).
- Steve Hullfish, *Art of the Cut: Conversations with Film and TV Editors* (Routledge, 2017).
- Gabriella Oldham, *First Cut: Conversations with Film Editors* (University of California Press, 1992).
- Roger Crittenden, *Fine Cuts* (Focal, 2006; 2nd ed. Routledge, 2018).
- Andrei Tarkovsky, *Sculpting in Time* (University of Texas Press).
- François Truffaut, *Hitchcock/Truffaut* (Simon & Schuster).

Interviews and records (all checked 2026-12)

- Murch on books and methods, Art of the Cut: https://www.provideocoalition.com/aotc-murch-books/
- Murch on films, Art of the Cut: https://www.provideocoalition.com/aotc-murch-films/
- Murch on *The Conversation*, Web of Stories: https://www.webofstories.com/play/56372
- Murch on *Apocalypse Now*, CineMontage: https://cinemontage.org/walter-murch-apocalypse-now/
- Kirk Baxter on *Gone Girl*, Art of the Cut: https://www.provideocoalition.com/art-of-the-cut-with-kirk-baxter-a-c-e-on-cutting-gone-girl-in-premiere/amp/
- Steve Audette, Frontline, Art of the Cut: https://www.provideocoalition.com/art-of-the-cut-with-steve-audette-of-frontline/amp/
- Eddie Hamilton on *Dead Reckoning*, Frame.io Insider: https://blog.frame.io/?p=25210
- *Annie Hall*, AFI Catalog: https://catalog.afi.com/Film/55190-ANNIE-HALL
- Paul Hirsch on *Star Wars*, Gizmodo: https://gizmodo.com/in-an-edit-bay-far-far-away-star-wars-editor-paul-hir-1839699713
- "Made three times" proverb, USC Folklore Archives: https://folklore.usc.edu/occupational-proverb-film-production/
- Ken Burns ratio, Pew "After the Fact" transcript: https://www.pew.org/-/media/assets/2020/01/atf-transcript_episode-73_final.pdf
