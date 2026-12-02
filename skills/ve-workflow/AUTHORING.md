# Authoring contract

Every skill in `skills/` follows this file. Writers read it before writing and do not edit it.

## What the pack is for

An agent with these skills should edit, plan, or critique any kind of video the way a top working editor would. That means taste backed by named principles, the classic texts, expert practice, and current platform evidence. It is not a summary of books. Every section must change a decision the agent makes about a cut.

## The skills (closed list)

Name only these skills. `ve-workflow/scripts/check-skills.py` fails on any other `ve-*` name.

**1. Core craft (genre-independent)**

| Skill | Owns |
|---|---|
| `ve-workflow` | Router and project state. Stage map (ingest → selects → assembly → rough → fine → lock → sound/colour/finish → deliver), entry paths by genre, the `edit-bible.md` state file, term glossary. |
| `ve-taste-foundations` | What editorial taste is and how it is built. Murch's Rule of Six, the Kuleshov effect, invisible vs expressive cutting, emotion before continuity, eye-trace, the blink, restraint and the cut not made, how top editors train taste. |
| `ve-rhythm-pacing` | Pearlman's cutting rhythms (timing, pacing, trajectory phrasing; tension, release, synchronisation). Empirical shot-length research (Cutting, Bordwell, Salt). Pacing curves, acceleration, breathing room, comic timing, cutting to music. How to read `ve-workflow/scripts/cut-analysis.py` output. |
| `ve-cutting-grammar` | The continuity system and its deliberate violations. Match on action, 180° line, eyelines, screen direction, split edits (J/L), jump cuts, match and graphic cuts, smash cuts, cross-cutting, Soviet montage (Eisenstein's methods, Pudovkin), the Hollywood montage sequence, transitions. |
| `ve-story-in-the-edit` | Finding the story in the edit room. Logging, selects, stringouts, paper edit, radio edit, assembly → rough → fine, restructuring, deleting scenes, openings and endings, screenings and notes. |
| `ve-sound-music` | Sound as half the edit. Chion's audio-vision, Murch's encoded/embodied sound, dialogue editing, room tone, sound bridges, silence, music editing (cutting music, cutting to music), licensing hygiene, mix and loudness targets per platform. |
| `ve-color-graphics-finish` | Correction vs grade, shot matching, look design, skin tones, titles and typography, lower thirds, captions and subtitles, aspect ratios and safe areas, export and delivery specs per platform. |
| `ve-edit-review` | Critiquing a cut. Screening protocol, timecoded notes, symptom → cause → fix tables, severity, using `ve-workflow/scripts/cut-analysis.py`, giving and taking notes. |

**2. Genre layer**

| Skill | Owns |
|---|---|
| `ve-narrative-scripted` | Features, shorts, TV drama and comedy. Coverage, performance editing, reaction shots, take selection, scene construction, sitcom and sketch timing. |
| `ve-documentary-nonfiction` | Feature docs, vérité, interview-led, archival, essay film, unscripted and reality TV (story producing, frankenbite ethics). |
| `ve-trailers-promos` | Film, series and game trailers, teasers, TV promos, the three-act trailer, buttons, music-driven structure. |
| `ve-music-video` | Performance, narrative, concept and one-take MVs, cutting with and against the beat, lip-sync, multicam, lyric videos, visualizers, live concert edits. |
| `ve-youtube-longform` | YouTube long-form: hooks, intros, retention graphs, pacing for attention, B-roll density, talking-head jump-cut style, vlogs, video essays, video podcasts, packaging and the edit. |
| `ve-short-form-vertical` | Shorts, TikTok, Reels: first second, loops, on-screen text and captions, 9:16 framing and safe zones, trends and sounds, clipping long-form into shorts. |
| `ve-advertising-marketing` | Performance and brand ads, product and launch films, UGC ads, testimonials, cutdowns (60/30/15/6), bumpers, platform creative guidance (Google ABCD, Meta, TikTok). |
| `ve-corporate-education` | Training, tutorials, screencasts, explainers, courses, internal comms, keynote and webinar edits. |
| `ve-highlights-montage` | Sports highlights, gaming montages, fan edits and AMVs, travel montages, sizzle reels and editor demo reels. |
| `ve-memorial-tribute` | Memorial and funeral videos, celebration-of-life slideshows, tributes, retirement, anniversary and birthday videos, pet memorials. Consent, sequencing, restoration, music, venue playback. |
| `ve-wedding-event` | Wedding films (highlight, feature, ceremony, same-day edit), event recaps, conferences, live multicam events. |

**3. Masters**

| Skill | Owns |
|---|---|
| `ve-master-editors` | Case studies of landmark cuts and editors, as working methods to steal. Soviet montage, Godard, Dede Allen, Murch, Schoonmaker, Sixel, Machliss, Baxter, Walker, Cross, Lee Smith, Ozu, Tarkovsky, Wong Kar-wai/William Chang, Kurosawa, Hitchcock, and others the writer can source. |

## File contract

Each skill is a directory `skills/<name>/` with:

- `SKILL.md`, at most about 250 lines.
- `reference.md`: tables, worked analyses, specs, the full bibliography. Split into `reference-<topic>.md` only if one file would pass about 600 lines.

`SKILL.md` frontmatter has exactly these keys:

```
---
name: <directory name>
description: <one line, 400–1000 characters. What it covers, with the concrete nouns a user would type. It ends with a "Use when ..." clause listing trigger situations.>
---
```

`SKILL.md` body, in this order. Drop a section only if it truly does not apply.

1. **One paragraph** on what the skill decides and what it hands off. Link `reference.md` with a relative markdown link.
2. **Success function.** What "working" means for this kind of video, and who or what measures it (audience metric, client, screening reaction, platform). Genre skills must have this.
3. **Decision procedure.** Numbered steps the agent follows when editing or planning this kind of video. Make them concrete. Each step names the choice and the default.
4. **Principles.** Each principle carries its source in parentheses, e.g. "(Murch, *In the Blink of an Eye*)". A principle is phrased as a rule the agent can apply, followed by when to break it.
5. **Taste: top tier vs competent.** What the best practitioners do that competent ones do not. Then **amateur tells**, the specific mistakes that mark an edit as unskilled.
6. **Diagnostic checklist.** 10–15 numbered yes/no questions to run on a cut.
7. **Study list.** Specific works to watch, with what to watch for. Give a timestamp or scene when you know it.
8. **Hand-offs.** Which other `ve-*` skills to call, and when.

## Sourcing rules

- Name the source of every principle and number: author, title, chapter where known. Prefer primary texts (the books, the platform's own documentation, published research, editor interviews such as Hullfish's *Art of the Cut*) over blog digests.
- Platform numbers (loudness targets, safe zones, durations, retention benchmarks, ad specs) change. Verify each one with a web search this session. In `reference.md`, record the URL and "checked 2026-12" beside it. If you cannot verify a number, write it as "practitioner heuristic" and say whose.
- Do not invent quotes. Paraphrase with attribution. Direct quotes stay under 15 words, at most one per section, in quotation marks.
- Do not invent film titles, timestamps, or editor credits. If unsure, leave the timestamp out.
- Label claims by confidence where it matters: **documented** (the source says it), **consensus** (several top editors say it), **heuristic** (common practice, weakly evidenced).

## Voice

- English. Imperative mood: "Cut on the blink", not "Editors may wish to consider...".
- Short declarative sentences. No filler, no hype, no "in today's fast-paced world".
- Tables for comparisons and specs. Prose for judgment.
- Tell the agent what to do. Explain why only where the rule is confusing without it.
- Do not restate another skill's content. Name the skill instead.

## Verification contract (writers)

1. Write only inside your assigned skill directories.
2. Run `python3 ve-workflow/scripts/check-skills.py`. Your skills must pass with no errors or warnings that name them. Ignore `ve-workflow does not route to ...` until the router exists.
3. Do not commit. Report back with: skills written, line counts, the 5–10 sources you leaned on most, every number you could not verify, and any scope you think belongs in another skill.
