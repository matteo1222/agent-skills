---
name: ve-corporate-education
description: Editing video whose job is to teach, explain or inform. Covers online courses and MOOC lectures, tutorials and how-to videos, software screencasts and product walkthroughs, animated and whiteboard explainers, employee training and onboarding, compliance and safety training, internal comms and CEO updates, all-hands and town-hall edits, conference keynote and webinar edits, talking-head plus slides, picture-in-picture, zoom-and-pan on screen recordings, chapters and segmenting, on-screen text and signaling, captions and accessibility (WCAG). Grounded in Richard Mayer's multimedia learning principles (coherence, signaling, redundancy, contiguity, segmenting, pre-training, modality, personalization) and Guo, Kim and Rubin's edX engagement study. Use when cutting a lecture into modules, editing a screencast or tutorial, building an explainer, tightening a webinar or keynote recording, editing internal or training video, or reviewing an instructional cut for clarity and drop-off.
---

# Corporate and education

This skill decides how to cut video so that a viewer understands, remembers and can do the thing. It owns the learning-specific choices: segment size, what to show while words are spoken, when to cut to the speaker, what to remove, how to signal structure, and how to package lectures, tutorials, screencasts, explainers, training, internal comms, keynotes and webinars. It does not own caption formatting and lower-third typography (call `ve-color-graphics-finish`), dialogue cleanup and loudness (call `ve-sound-music`), or YouTube packaging for public channels (call `ve-youtube-longform`). Evidence tables, worked restructures and the bibliography are in [reference.md](reference.md).

## Success function

Instructional video works when the viewer can explain or do the thing afterward, and stays long enough to get there.

| Type | "Working" means | Measured by |
|---|---|---|
| Course / lecture | Concept understood; learner attempts the next exercise | Engagement time, completion, quiz and problem-attempt rates (the measure Guo et al. used) |
| Tutorial / screencast | Viewer completes the task; finds the step again later | Task success, support-ticket deflection, rewatch and seek patterns |
| Explainer | Viewer can restate the idea in one sentence | Comprehension checks, conversion on product explainers |
| Training / compliance | Behaviour change; audit pass | Assessment scores, completion, incident data |
| Internal comms | Employees know what changed and why | Views, pulse surveys, questions asked |
| Keynote / webinar edit | On-demand viewers get the substance fast | Watch time on the edited version, leads, re-shares |

Mayer measures learning with transfer tests: can the learner apply it to a new problem? Prefer that over "did they finish".

## Decision procedure

1. **Name the learning outcome.** One sentence: after watching, the viewer can ___. Default: one outcome per video. If there are two, plan two videos.
2. **Classify: lecture (concept) or tutorial (procedure).** Lectures are watched once, start to finish; tutorials are re-watched and skimmed (Guo, Kim & Rubin, 2014). Default: optimise lectures for the first watch; build tutorials for seeking (chapters, step titles, visible signposts).
3. **Segment.** Default: under 6 minutes per lecture video; median engagement in the edX data was at most 6 minutes regardless of length (Guo et al.). Segment on concept boundaries, never on a clock. Learner-paced segments improve learning (Mayer, segmenting principle, 7 of 7 tests, d = 0.67).
4. **Front-load key terms.** If the topic has unfamiliar names or parts, put a short pre-training segment first that names them (Mayer, pre-training principle, d = 0.78).
5. **Cut the extraneous.** Remove tangents, jokes that do not serve the point, decorative B-roll, background music under narration, and long setup. Default: if removing it does not hurt understanding, remove it (Mayer, coherence principle, 18 of 19 tests, d = 0.86).
6. **Tighten speech, keep energy.** Cut fillers, false starts and dead pauses; do not slow a fast, enthusiastic speaker. edX producers cut "umm" and pauses, and faster, more energetic speakers held engagement better (Guo et al.). Default: jump-cut or cover cuts with screen content; keep breath pauses before key points.
7. **Show what is being said, when it is said.** Put the visual on screen at the same moment as the words that describe it (Mayer, temporal contiguity, d = 1.31). Put labels next to the thing they label (spatial contiguity, d = 0.82). Default: cut or zoom to the referenced part of the screen on the word, not after.
8. **Choose face vs content by moment.** Speaker on screen for framing, motivation, transitions and summaries; content full-screen while explaining details. Interleaving the instructor's head with slides beat slides alone (Guo et al.). Default: open and close on the face; picture-in-picture during long screen passages if the face adds warmth and does not cover content.
9. **Signal the structure.** Chapter cards, step numbers, highlight boxes, arrows, zooms and spoken outlines ("three things…"). Default: one signal per new step (Mayer, signaling principle, 26 of 28 tests, d = 0.70). Do not signal everything.
10. **Narrate graphics; do not caption them twice.** When narration explains an animation or diagram, do not also print the full narration as on-screen text (Mayer, redundancy principle; effect small, d = 0.10). Keep closed captions available as a toggle for accessibility; avoid burned-in full-text paragraphs. Short labels and key terms on screen are fine.
11. **Make it personal.** Conversational voice ("you", "let's"), human voice over synthetic where possible, an instructor who gestures and looks at the camera (Mayer: personalization d = 1.00, voice d = 0.74, embodiment d = 0.58). Tight framing and eye contact beat a podium in a studio (Guo et al.).
12. **Prefer motion to static slides for procedures.** Hand-drawn or live-annotated walkthroughs held attention 1.5–2× longer than slides or code screencasts (Guo et al.). Default: for a static slide longer than about 10 seconds, add progressive builds, annotation, or a cut to the speaker (heuristic).
13. **Close with retrieval.** End on a recap of the outcome, then a prompt to do or answer something. Default: no long outro; no "thanks for watching" montage.
14. **Deliver accessibly.** Closed captions for all prerecorded audio (WCAG 2.2 SC 1.2.2, Level A); audio description or described visuals where visuals carry information not spoken (SC 1.2.5, Level AA). Default: say on-screen actions out loud ("click Save, top right") so the narration doubles as description.

## Principles

1. **Delete to teach.** Extraneous material hurts learning (Mayer, coherence principle; Mayer 2021 meta-analysis via Mayer, "Research-Based Principles for Designing Multimedia Instruction"). **Documented.** Break: a short human aside that resets attention in a long lecture; keep it under 15 seconds and off the critical path.
2. **Segment on meaning.** Short, learner-paced segments beat continuous streams (Mayer, segmenting). Lectures planned in chunks for video beat lectures chopped up afterward (Guo et al., CS188.1x vs 3.091x). **Documented.** Break: a compelling single argument (a keynote, a story-led explainer) where the build depends on continuity; then add chapters instead.
3. **Words and pictures together, in time and space.** Temporal and spatial contiguity have some of the largest effects in the literature (Mayer). Rule: cut on the noun. Break: a deliberate pause to let the viewer predict before the reveal.
4. **Signal, don't decorate.** Cues that highlight structure help; ornaments compete (Mayer, signaling vs coherence). Rule: every arrow, zoom and colour must point to the next essential thing. Break: never add motion graphics for "energy" alone.
5. **Do not make viewers read and listen to the same words.** On-screen text identical to narration adds little or harms (Mayer, redundancy). **Documented**, small effect. Break: non-native speakers, noisy environments, sound-off feeds and accessibility needs; there, captions help and are required for access.
6. **The instructor is part of the content.** Faces add warmth and attention; production value matters less than eye contact and enthusiasm (Guo et al.; Mayer, personalization and embodiment). Break: when the speaker is uncomfortable on camera, keep voice and cut away more.
7. **Motion beats static for procedures.** Continuous visual flow (drawing, annotating, live demonstration) out-engages static slides (Guo et al., Khan-style finding). Break: reference material meant to be paused and read.
8. **Tutorials are for seeking.** Learners watched only 2–3 minutes of tutorials regardless of length and re-watched tutorials more than lectures (Guo et al.). Rule: chapter every step; put a visible title card at each step start. Break: none.
9. **Pace for the medium, not the room.** Remove live-lecture pauses; viewers can pause the video (edX producers, in Guo et al.). Break: leave a beat after a question you want the viewer to try to answer.
10. **Length is set by the outcome.** No universal ideal; shorter usually engages more, but instructional videos sustain engagement better than other types (Wistia 2024: 74% engagement for 3–5 minute instructional videos vs 43% for all 3–5 minute videos). Rule: cut until removing more would cost the outcome. Break: none.

## Taste: top tier vs competent

| Competent | Top tier |
|---|---|
| Removes "umms" | Restructures the lecture so each segment answers one question |
| Shows the full screen recording | Zooms to the 10% of the screen that matters, on the word |
| Adds captions | Writes narration that names every on-screen action, so captions and description come free |
| Uses a lower-third for every speaker every time | Uses a lower-third once, then trusts the viewer |
| Adds music for "energy" | Removes music under explanation; uses sound only at transitions |
| Covers every slide with stock B-roll | Shows the real thing: the product, the process, the hand doing it |
| Edits the webinar to remove dead air | Re-orders the webinar: best demo first, Q&A answers moved into the sections they belong to |
| Keeps the CEO's full statement | Keeps the one sentence employees will repeat, then the reasons |

**Amateur tells**

- A 45-minute lecture uploaded as one video with no chapters.
- Screen recording at full desktop resolution, text unreadable on a phone.
- Cursor wandering, menus opening and closing while the narrator thinks.
- Narration describes a button that appears three seconds later.
- Every word of narration printed on screen under an animation.
- Stock footage of handshakes and keyboards over abstract claims.
- Background music under detailed explanation.
- Transitions (spins, wipes) between slides.
- Speaker's face shrunk to a postage stamp over slides for the whole video, or covering the content.
- Webinar edit that keeps "can everyone hear me?" and the housekeeping.
- Long animated logo intro on a 2-minute tutorial.

## Diagnostic checklist

1. Can you state the single outcome in one sentence?
2. Is each video segmented on a concept boundary, with lecture segments around 6 minutes or less?
3. Does every on-screen visual appear at the moment the narration names it?
4. Are labels next to what they label, not in a legend?
5. Has every tangent, decorative shot and music bed under explanation been justified or removed?
6. Are fillers, false starts and dead pauses cut without slowing an energetic speaker?
7. Is the speaker's face used at openings, transitions and summaries, and off screen during detailed content?
8. Is screen text readable at phone size (zoomed screencasts, large fonts)?
9. Does each new step or section have one clear signal (chapter card, number, highlight)?
10. Is on-screen text limited to labels and key terms, not full narration?
11. For tutorials: are chapters and step titles in place for seeking and re-watching?
12. Are closed captions provided, and are visual-only actions spoken aloud or described?
13. Does the video end with a recap and an action or question, not a long outro?
14. For webinars and keynotes: is housekeeping cut and Q&A moved to where it helps?

## Study list

- **Khan Academy tutorials** (Sal Khan). Tablet drawing with live narration; motion and continuous visual flow; the format Guo et al. found most engaging for tutorials.
- **3Blue1Brown** (Grant Sanderson), e.g. the "Essence of linear algebra" series. Signaling through colour-coded terms; visuals and words in tight temporal contiguity; nothing decorative.
- **Kurzgesagt – In a Nutshell.** Animated explainer pacing; how a narrated animation stays coherent with dense information; note where music sits under narration and when it drops out.
- **CS50** (Harvard, David J. Malan). A live lecture edited for video: multicam switching between speaker and screen, chaptered online versions.
- **Apple WWDC 2020 keynote.** First fully pre-recorded WWDC keynote; study how presenters hand off across locations and how demos are cut tight to the action.
- **Steve Jobs, iPhone introduction, Macworld 2007.** Live keynote structure: the "three products" reveal as signaling and pre-training.
- **Fireship, "in 100 seconds" series.** Extreme coherence: a technology explained with every non-essential second cut; dense on-screen code with zooms.
- **Guo, Kim & Rubin (2014), Figure 3 stills.** Compare the tight desk framing of 6.00x with the podium framing of PH207x; the paper links the former to longer engagement.

## Hand-offs

- `ve-workflow`: set up the edit bible with outcomes per module and a segment map.
- `ve-story-in-the-edit`: paper edits and restructuring for long recordings, keynotes and webinars.
- `ve-rhythm-pacing`: pacing inside explainers and motion-graphic sequences.
- `ve-sound-music`: dialogue cleanup, room tone, music placement, loudness.
- `ve-color-graphics-finish`: captions, subtitles, lower thirds, screen-recording scaling, safe areas, export.
- `ve-youtube-longform`: public tutorial channels, thumbnails, retention graphs.
- `ve-short-form-vertical`: clipping lessons into Shorts, Reels and TikTok.
- `ve-advertising-marketing`: product demos meant to sell rather than teach.
- `ve-documentary-nonfiction`: employee stories and culture films built from interviews.
- `ve-wedding-event`: live multicam capture of conferences and events.
- `ve-edit-review`: stakeholder review of training and comms cuts.
