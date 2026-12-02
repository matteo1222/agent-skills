---
name: ve-workflow
description: Project router for the video-editing skill set. It adds no craft of its own. It classifies a video job by genre and deliverable (film, documentary, trailer, music video, YouTube long-form, Shorts/TikTok/Reels, ad, corporate or tutorial, highlights or montage, memorial or tribute, wedding or event). It routes the job through the edit stages (brief, ingest and logging, selects, assembly, rough cut, fine cut, picture lock, sound, colour and graphics, delivery). It names which ve-* skill to call at each stage, gives each stage a deliverable and an exit check, and keeps project state in edit-bible.md so work resumes across sessions. Use when starting or resuming an edit, when the user asks what to do next on a video, when a request mixes several genres or stages, or when you need the editing term glossary.
---

# Edit project router

This skill only sequences and stores. It decides which stage the project is in, which skill owns that stage, what counts as done, and where the state lives. All craft lives in the other `ve-*` skills. The `edit-bible.md` template, per-stage worksheets and the entry-path details are in [reference.md](reference.md). The glossary is in [terms.md](terms.md).

## 1. Session protocol

**Start**

1. Look for `edit-bible.md` in the working folder or the one the user names.
2. **Found.** Read only *Brief*, *Current stage* and *Decisions*. Restate in three sentences what the video is, where it stands, and what was last decided. Then continue the current stage. Do not reopen settled decisions unless the user does.
3. **One-off request** (a single critique, a quick cut list, a question). Skip the bible. It solves lost context across sessions, nothing else.
4. **Not found, ongoing project.** Classify the job (section 3), create `edit-bible.md` from the template, fill *Brief* from what the user already said, and mark guesses "(unconfirmed)". Ask at most three questions, and only ones the footage and brief cannot answer.

**During**

- Write each stage's deliverable into the bible when it is done and advance *Current stage*.
- Log every reversal of a decision (new structure, new song, cut a subject) with date, change and reason.
- Keep the bible to conclusions. Cut lists, transcripts and EDLs live in their own files. The bible names them.

**End.** Update the bible. Its last line is `Next:` and one sentence.

## 2. Stage map

| # | Stage | Skills | Deliverable | Exit check |
|---|---|---|---|---|
| 0 | Brief | this skill and the genre skill | Purpose, audience, platform, length, deadline, success function, references | You can say in one sentence who it is for and what they should feel or do |
| 1 | Ingest and logging | `ve-story-in-the-edit` | Organised bins, synced audio, transcripts, log notes, flagged moments | Every clip watched or transcribed once. Nothing important lives only in memory |
| 2 | Selects | `ve-story-in-the-edit`, `ve-taste-foundations` | Selects and stringouts by scene, theme or beat | Selects are a fraction of the footage, and every select earns a reason |
| 3 | Structure | `ve-story-in-the-edit` and the genre skill | Paper edit, radio edit or beat map | The spine works as audio or as text before the picture is polished |
| 4 | Assembly / rough cut | genre skill, `ve-cutting-grammar` | First full-length cut | It plays start to finish. Story and runtime are visible |
| 5 | Fine cut | `ve-rhythm-pacing`, `ve-cutting-grammar`, `ve-taste-foundations` | Trimmed cut, temp sound and music | Every cut has a reason by the Rule of Six. Pacing curve matches intent |
| 6 | Review and lock | `ve-edit-review` | Screening notes, fixes, locked picture | No open note at severity 1 or 2. `ve-workflow/scripts/cut-analysis.py` numbers fit the genre |
| 7 | Sound | `ve-sound-music` | Dialogue edit, effects, music edit, mix to the target loudness | Integrated loudness and true peak are within the platform spec, measured |
| 8 | Colour, graphics, finish | `ve-color-graphics-finish` | Grade, titles, captions, safe-area check | Shots match. Text sits inside safe zones. Captions pass the style rules |
| 9 | Delivery | `ve-color-graphics-finish`, genre skill | Masters and cutdowns per platform | Each file plays on its real target (platform preview, venue screen, phone) |

**Stages loop back.** If the fine cut will not play, the problem is usually in selects or structure. Go back, fix it there, and log it.

**Short jobs compress stages.** A 15-second ad or a Short runs 0 → 3 → 5 → 6 → 7–9 in one sitting. Do not skip 0 and 6.

## 3. Entry paths by genre

Pick the genre skill first. It sets the success function, the default structure and the tells to avoid. Then use the core skills at the stages above.

| The job | Genre skill | Watch for |
|---|---|---|
| Feature, short film, TV drama, sitcom, sketch | `ve-narrative-scripted` | Performance and take selection lead. Script order is a draft, not a contract |
| Documentary, interview film, archival, essay film, reality and unscripted | `ve-documentary-nonfiction` | Structure is written in the edit. Radio edit first. Ethics of compression |
| Trailer, teaser, promo, game trailer | `ve-trailers-promos` | Music-led structure. Promise without spoiling |
| Music video, lyric video, visualizer, concert film | `ve-music-video` | The song is the timeline. Decide with or against the beat on purpose |
| YouTube video, vlog, video essay, video podcast | `ve-youtube-longform` | The retention graph is the screening. Packaging promise shapes the first 30 s |
| YouTube Shorts, TikTok, Reels, clips from long-form | `ve-short-form-vertical` | First second, loop, captions, 9:16 safe zones |
| Ad, brand film, product launch, UGC, testimonial, cutdowns | `ve-advertising-marketing` | Brand early, one message, cutdowns planned up front |
| Training, tutorial, screencast, explainer, course, keynote, webinar | `ve-corporate-education` | Learning outcome over polish. Segment and signal |
| Sports highlights, gaming montage, fan edit, AMV, travel montage, sizzle or demo reel | `ve-highlights-montage` | Peak moments, music sync, escalation |
| Memorial, funeral, celebration of life, tribute, retirement, anniversary, birthday, pet memorial | `ve-memorial-tribute` | The family is the audience. Consent, accuracy of names and dates, venue playback test |
| Wedding film, event recap, conference, live multicam event | `ve-wedding-event` | Story of the day. Vows and speeches as spine. Fast turnaround |
| "Make my edit better" (any genre) | `ve-edit-review`, then the genre skill | Diagnose before you trim |
| "How did X cut that?" or style study | `ve-master-editors` | Steal methods, not looks |

**Mixed jobs.** Split them. A product launch with a keynote cut, a hero film and Shorts is three deliverables: `ve-corporate-education`, `ve-advertising-marketing`, `ve-short-form-vertical`. Each gets its own success function in the bible.

## 4. When core skills enter regardless of stage

- `ve-taste-foundations`: whenever two cuts both "work" and you must choose. Also when a user asks why a cut feels wrong.
- `ve-rhythm-pacing`: when a section drags or rushes, and before lock with `ve-workflow/scripts/cut-analysis.py`.
- `ve-cutting-grammar`: when a cut jars by accident, or you want it to jar on purpose.
- `ve-sound-music`: from the rough cut on. Temp music and room tone change how picture reads. Do not judge pacing on a silent timeline.
- `ve-color-graphics-finish`: at stage 0 for delivery specs and aspect ratio, which decide framing. Again at stage 8.
- `ve-edit-review`: after every full cut, not only at the end.
- `ve-master-editors`: at stage 0 for references, and at stage 5 when a scene needs a model to beat.

## 5. Tools

Paths are relative to the skills folder that holds `ve-workflow` (for example `~/.claude/skills`). Needs ffmpeg.

- `ve-workflow/scripts/cut-analysis.py VIDEO` measures shot count, average and median shot length, rhythm variation, cuts in the first 3 and 10 seconds, the pacing curve by tenth of runtime, and loudness (integrated LUFS, loudness range, true peak). Run it on the user's cut and on one or two reference videos in the same genre, and compare. `ve-rhythm-pacing` and `ve-sound-music` say how to read the numbers.
- `ve-workflow/scripts/check-skills.py` validates this skill pack. It is for maintainers, not edit jobs.
