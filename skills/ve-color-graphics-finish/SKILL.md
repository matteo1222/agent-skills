---
name: ve-color-graphics-finish
description: Picture finishing for any video. Covers colour correction vs colour grading, the order of operations (contrast, balance, shot matching, secondaries, look), scopes (waveform, parade, vectorscope), skin tones and memory colours, look design, SDR Rec.709 vs HDR PQ/HLG, titles and typography, lower thirds, on-screen text, captions, closed captions, SDH and subtitles (Netflix Timed Text Style Guide, BBC Subtitle Guidelines, WCAG), aspect ratios, reframing, title and action safe areas, platform UI safe zones, flashing-content checks, and export and delivery specs per platform (YouTube, Shorts, Spotify video, TikTok, Reels, Netflix IMF). Use when grading or matching shots, fixing skin, designing a look, setting titles or lower thirds, writing or timing captions and subtitles, choosing an aspect ratio, checking safe areas, preparing an export, or running final QC before delivery.
---

# Colour, graphics and finish

This skill decides how the locked cut looks and leaves the building: correction and grade, text on screen, captions and subtitles, framing for each aspect ratio, export settings, and the final QC pass. It assumes picture is locked (hand-off `ve-story-in-the-edit`) and sound is mixed to spec (`ve-sound-music`). Platform-specific packaging and on-screen-text style for vertical video belong to `ve-short-form-vertical`. Delivery tables, caption rules, safe-area numbers and the bibliography live in [reference.md](reference.md).

## Success function

Finishing works when:

- Nobody notices the correction. Shots in a scene look like one place at one time; skin looks like skin.
- The look, if there is one, tells the audience something about the story and holds across the whole piece.
- Every word on screen can be read in the time given, on a phone and on a TV, by a viewer with low vision or no sound.
- The file passes the receiver's QC first time: correct resolution, frame rate, colour tags, captions in the right format, no flashing failures, audio in spec.
- The picture looks the same on the platform as it did in the suite (no washed-out blacks, no shifted gamma, no cropped titles).

## Decision procedure

1. **Read the delivery spec first.** Write down resolution, frame rate, colour space (Rec.709 SDR, or Rec.2020 with PQ or HLG for HDR), codec, caption format, and every aspect ratio required. Default without a spec: 1920×1080 or 3840×2160, source frame rate, Rec.709, H.264 per YouTube's recommended settings (table in [reference.md](reference.md#export-and-delivery-specs)).
2. **Set up a trustworthy monitor.** Grade on a calibrated display in the target colour space, in a dim room. If you only have a laptop screen, rely on scopes for levels and balance, and say so in the delivery notes.
3. **Correct contrast first.** On the waveform, set blacks and whites for each shot so detail is kept and the image has depth. Keep SDR deliverables inside legal range unless the spec says full range (Van Hurkman, *Color Correction Handbook*, contrast chapter).
4. **Balance colour second.** Neutralise casts with the RGB parade and vectorscope: whites and greys line up, blacks sit together. Keep a deliberate cast (sunset, tungsten interior) only if the scene's story wants it.
5. **Match shots to a hero shot.** In each scene pick the best-lit, most important shot. Match every other shot to it on contrast, then colour, then saturation. Compare side by side or with a split screen; check skin against skin.
6. **Protect skin.** Skin of every complexion clusters near one hue on the vectorscope (the skin-tone or "flesh line"). Keep faces near it unless the look requires otherwise; when pushing a look, isolate skin with a qualifier and hold it back (Van Hurkman).
7. **Design the look last, per scene or per world.** Decide what it means first (time period, location, character state, two timelines). Express it with a few controls: overall contrast curve, a split between shadows and highlights, saturation. Apply one look per story world, consistently. Default: no stylised look; a clean, consistent correction.
8. **Set the type system.** One typeface family, two weights, a fixed size ladder for titles, lower thirds, labels and captions. Sans-serif for screen text by default. Text stays inside title safe or the platform's UI-safe zone.
9. **Time on-screen text so it can be read.** Default: on screen long enough to read twice at a calm pace (**heuristic**); captions follow the reading-speed limits in [reference.md](reference.md#captions-and-subtitles).
10. **Make captions or subtitles as a deliverable, not an afterthought.** Closed captions (sidecar file) are the default for long-form and broadcast. Burned-in (open) captions only for social where sound-off viewing dominates (hand-off `ve-short-form-vertical`). Follow the receiver's style guide; default to Netflix's rules for English when none is given.
11. **Frame every aspect ratio deliberately.** If 16:9, 9:16, 1:1 and 4:5 are all needed, reframe shot by shot; do not centre-crop blindly. Keep faces and text inside the intersection of the safe zones.
12. **Export to spec and verify the file.** Tag colour metadata correctly (Rec.709 primaries, transfer and matrix for SDR). Check with `ffprobe` that resolution, frame rate, codec, colour tags and audio match the spec.
13. **Run final QC.** Watch the export end to end on a phone and on a TV. Check: flashing (WCAG 2.3.1: no more than three flashes in any one second), black frames, flash frames, caption sync, safe areas, spelling in every title, audio loudness (`ve-workflow/scripts/cut-analysis.py`, read via `ve-sound-music`).

## Principles

1. **Correct before you grade** (Van Hurkman, *Color Correction Handbook*). A look applied over unbalanced shots multiplies the mismatch. Balance, match, then stylise. Break it only for a one-shot piece where the look is the correction.
2. **Contrast before colour** (Van Hurkman, contrast chapter). Contrast sets perceived sharpness, depth and mood. Fix black and white levels before touching hue.
3. **Audiences judge an image by memory colours: skin, sky, foliage** (Van Hurkman, memory-colour chapters). Get those right and other errors are forgiven. Push them only with a story reason.
4. **Match within a scene before you match across scenes** (Van Hurkman, shot-matching chapter; consensus). Continuity within a scene is invisible editing; across scenes, a shift can be a story choice.
5. **A look is a meaning, not a filter** (Bellantoni, *If It's Purple, Someone's Gonna Die*; consensus). Assign colour to an idea, character or world and keep the assignment. A look applied because it is fashionable dates the piece.
6. **Restraint in saturation** (consensus among colourists). Over-saturated skin and clipped highlights are the fastest way to look amateur. Lift saturation in a qualifier, not globally.
7. **Text must be readable at the smallest screen it will play on** (BBC Subtitle Guidelines, sizing section; WCAG 1.4.3 for contrast). Use at least 4.5:1 contrast between text and its background (WCAG AA); add a shadow, box or scrim on busy images.
8. **Captions are part of the film** (Netflix Timed Text Style Guide; BBC Subtitle Guidelines). Time them to speech and shot changes, break lines by sense, and identify speakers and meaningful sounds. Bad captions are an edit error the deaf audience sees in every scene.
9. **Respect safe areas for every display the file will reach** (SMPTE ST 2046-1; platform UI templates). Key text and faces go inside title safe on broadcast and clear of platform buttons and captions on social.
10. **Never break the picture with the finish** (WCAG 2.3.1). Rapid full-frame flashes and saturated red flashes can trigger seizures. Keep flashes to three per second or fewer, or below the area thresholds.
11. **Title design is an edit** (consensus; Saul Bass and Kyle Cooper title sequences as models). Titles have rhythm, enter on a beat or cut, and leave before they overstay. Animate only when motion means something.
12. **Tag colour honestly** (YouTube upload and HDR documentation). Untagged files are assumed Rec.709; wrong tags cause shifted gamma or washed-out blacks on the platform. HDR without correct transfer, primaries and mastering metadata will not be treated as HDR.

## Taste: top tier vs competent

Top-tier colourists and finishing editors:

- Spend most time on balance and matching; the look is a few decisions on a solid base.
- Use the look to separate story worlds (two timelines, inner vs outer life) and hold that code all the way through.
- Keep shadows and highlights clean: rich blacks without crushing faces, highlights rolled off, not clipped.
- Treat titles as part of the rhythm: they land on cuts, sit in deliberate positions, and share one type system with the captions and lower thirds.
- Reframe each aspect ratio as a new composition and check text in every version.
- Deliver captions that follow the receiver's style guide line by line, timed to shot changes.

Competent finishers produce clean, matched, legal pictures. They rarely let colour carry meaning, and they treat captions as a box to tick.

**Amateur tells**

- Teal-and-orange or a LUT dropped on every shot regardless of source, skin turning orange or green.
- Shots in one scene with visibly different white balance or black levels.
- Crushed blacks that lose eyes and hair; clipped white skies; skin over-saturated.
- Five typefaces, centred text everywhere, drop shadows on everything, lower thirds that change position from person to person.
- Titles or captions under the TikTok buttons or YouTube progress bar; text cut off in the 9:16 version.
- Auto-captions shipped uncorrected: misspelt names, no punctuation, three-line blocks, captions crossing hard cuts.
- Washed-out or darker export on YouTube because of wrong range or colour tags.
- Flash frames or a stray black frame at an edit; rapid strobing in a title sequence.

## Diagnostic checklist

1. Do all shots in each scene match on black level, white level, colour balance and saturation?
2. Does skin sit near the vectorscope skin line in every shot, unless a stated look moves it?
3. Are blacks and highlights holding detail where it matters (eyes, hair, sky)?
4. Can you state in one sentence what the look means? Is it applied consistently?
5. Does the SDR export stay in legal range with correct Rec.709 tags (or correct HDR tags and metadata)?
6. Does every title, lower third and caption sit inside title safe or the platform's UI-safe zone in every aspect ratio?
7. Is there one type system (family, weights, sizes) across titles, lower thirds and captions?
8. Is every on-screen text readable on a phone, with contrast of at least 4.5:1 against its background?
9. Are captions or subtitles within the target style guide limits (characters per line, lines, reading speed, minimum duration)?
10. Do captions respect shot changes and identify speakers and meaningful sounds?
11. Are names, titles and numbers on screen spelt correctly and approved by the client?
12. Does any sequence flash more than three times in one second?
13. Is the file free of flash frames, black frames and frozen frames at edits?
14. Do resolution, frame rate, codec, audio and caption format match the delivery spec, verified with `ffprobe`?
15. Has the export been watched end to end on the target device class?

## Study list

- *O Brother, Where Art Thou?* (Coen brothers, 2000; cinematographer Roger Deakins). An early feature finished through a digital intermediate to turn green Mississippi summer into dusty gold: the grade as production design.
- *Traffic* (Soderbergh, 2000). Each storyline carries its own colour and texture so the audience always knows where it is.
- *The Matrix* (Wachowskis, 1999). A green cast for the simulated world, cooler blue for the real one.
- *Amélie* (Jeunet, 2001). A saturated green-red-gold palette held consistently as the film's fairy-tale world.
- *Mad Max: Fury Road* (Miller, 2015). Saturated orange days and blue day-for-night; then compare the "Black & Chrome" edition to see how much the grade carries.
- *Moonlight* (Jenkins, 2016). Three chapters, distinct colour handling; skin rendered with care in strong colour light.
- *Vertigo* (1958), *Anatomy of a Murder* (1959), *Psycho* (1960): Saul Bass title sequences. Type and graphics as the film's first act.
- *Se7en* (Fincher, 1995): Kyle Cooper's title sequence. Hand-made type, jittery cuts, title design as character.
- *Sherlock* (BBC, 2010–2017). Text messages and deductions placed in frame as typography; on-screen text that moves with the camera.
- Any Netflix original with English SDH turned on: compare against the Timed Text Style Guide rules in [reference.md](reference.md#captions-and-subtitles).

## Hand-offs

- `ve-sound-music` for mix, loudness and the loudness line of `ve-workflow/scripts/cut-analysis.py`.
- `ve-short-form-vertical` for 9:16 packaging, burned-in caption style, hooks in text, and platform UI zones in practice.
- `ve-youtube-longform` for thumbnails and packaging decisions tied to the edit.
- `ve-advertising-marketing` for ad cutdown formats and platform ad specs beyond the tables here.
- `ve-documentary-nonfiction` for archival restoration and mixed-source matching in docs; `ve-memorial-tribute` for restoring old photos and venue playback.
- `ve-cutting-grammar` for transitions as editing grammar (dissolves, fades, graphic matches).
- `ve-edit-review` to turn finishing problems into timecoded notes.
- `ve-workflow` for where finishing sits in the stage map and the edit bible.
