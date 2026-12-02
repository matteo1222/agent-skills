# Corporate and education: reference

Companion to [SKILL.md](SKILL.md).

## 1. Mayer's multimedia learning principles: evidence table

Source: Richard E. Mayer, "Research-Based Principles for Designing Multimedia Instruction", reporting the meta-analysis in Mayer, *Multimedia Learning* (3rd ed., Cambridge UP, 2021). PDF hosted by UNH: https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf (checked 2026-12). Effect sizes are median Cohen's d; Mayer follows Hattie in treating d > 0.40 as educationally important. Learning is measured by transfer tests.

| Principle | Rule | Tests supporting | Median d | Editing move |
|---|---|---|---|---|
| Multimedia | Words and graphics beat words alone | 13 comparisons | 1.35 | Never ship narration over a static title card when a diagram or demo exists |
| Coherence | Delete extraneous material | 18 of 19 | 0.86 | Cut tangents, decorative B-roll, music under explanation |
| Signaling | Highlight essential material and structure | 26 of 28 | 0.70 | Chapter cards, step numbers, highlight boxes, spoken outlines |
| Redundancy | Don't add on-screen text that duplicates narration over graphics | 8 of 12 | 0.10 | Short labels only; captions as a toggle |
| Spatial contiguity | Put printed words next to the part of the graphic they describe | 9 of 9 | 0.82 | Callouts beside the UI element, not in a corner legend |
| Temporal contiguity | Present spoken words at the same time as the corresponding graphic | 8 of 8 | 1.31 | Cut or zoom on the word |
| Segmenting | Present in learner-paced segments | 7 of 7 | 0.67 | Short videos, chapters, pauses at step boundaries |
| Pre-training | Teach names and characteristics of key concepts first | 10 of 10 | 0.78 | 20–40s "parts list" segment before a process |
| Modality | Spoken words beat printed words with graphics | 18 of 19 | 1.00 | Narrate animations; do not caption them as the main channel |
| Personalization | Conversational style beats formal | 13 of 15 | 1.00 | Keep "you" and "we"; cut stiff scripted reads in favour of looser takes |
| Voice | Human voice beats machine voice | 6 of 7 | 0.74 | Prefer recorded human narration; recent TTS narrows the gap (Craig & Schroeder, 2017, 2018, cited by Mayer) |
| Embodiment | High-embodiment onscreen agents (gesture, eye contact) beat static ones | 16 of 17 | 0.58 | Keep the take where the presenter gestures toward the content |
| Image | Simply adding the speaker's static image does not help much | 7 tests, 3 negative | 0.19 | A face only helps if it is alive (moving, looking, gesturing) |
| Generative activity | Prompted summarising, drawing, self-testing help | various | 0.71 (Mayer's own) | End segments with a prompt or question |

Boundary conditions Mayer notes: coherence and signaling help most for low prior-knowledge learners; segmenting helps most when material is complex and fast-paced; temporal contiguity matters most in long lessons; pre-training may not help high prior-knowledge learners; personalization may not help experienced learners or long lessons.

**Conflict to resolve in the edit: redundancy vs accessibility.** Mayer's redundancy finding is about adding duplicate on-screen text *for hearing learners in a narrated animation*. It does not argue against closed captions as an accessibility feature. Resolution: no burned-in full-narration text over graphics; always ship closed captions as a toggle (WCAG). For sound-off social cutdowns, burned-in captions are the right call; that is a different viewing context.

## 2. Guo, Kim & Rubin (2014): edX engagement study

Philip J. Guo, Juho Kim, Rob Rubin, "How Video Production Affects Student Engagement: An Empirical Study of MOOC Videos", *Proc. ACM Learning at Scale (L@S)*, 2014, pp. 41–50, doi:10.1145/2556325.2566239. PDF: https://www.cs.rochester.edu/hci/pubs/pdfs/edX-MOOC-video-production-and-engagement_LAS-2014.pdf (read in full, checked 2026-12).

Data: 6.9 million video-watching sessions across four Fall 2012 edX courses (862 videos, 127,839 students; paper's Table 2). Engagement = time spent watching, plus whether the student attempted a following problem. Retrospective, not a controlled experiment; math and science courses only; early-adopter learners.

| Finding (paper's Table 1) | Recommendation | Detail |
|---|---|---|
| Shorter videos are much more engaging | Plan in pre-production to segment into chunks under 6 minutes | Median engagement time is at most 6 minutes regardless of video length |
| Talking head interleaved with slides beats slides alone | Insert the instructor's head at opportune times in post | Producers had been splicing heads in when it "felt right"; the paper urges doing it systematically. Some staff worried about jarring switches; picture-in-picture suggested as an alternative |
| A personal feel may beat high-fidelity studio recording | Try an informal setting with good eye contact | 6.00x (desk, tight frame, eye contact) engaged about 2× longer on 6–12 min videos and about 3× on 12+ min videos than PH207x (podium, TV studio). One course pair only; instructor skill is a confound |
| Khan-style tablet drawing beats slides or code screencasts for tutorials | Add motion and continuous visual flow, with extemporaneous speaking | 1.5–2× longer engagement; 40% vs 31% problem attempts after the video |
| Pre-recorded classroom lectures chopped up for MOOCs engage less | Plan for the online format even when recording live | CS188.1x (planned in chunks) vs 3.091x (old lectures chopped): 55% vs 41% problem attempts |
| Fast, enthusiastic speakers are more engaging | Bring out enthusiasm; don't slow down; edit out fillers and pauses | Speaking rates 48–254 wpm (mean 156). Engagement rose up to 2× with speaking rate within a length bucket; mid-speed (145–165 wpm) speakers were least energetic. The paper treats speed as a proxy for enthusiasm: speeding up a dull speaker won't help |
| Lectures and tutorials are watched differently | Lectures: optimise first watch. Tutorials: support re-watching and skimming | Tutorials watched only 2–3 minutes on average regardless of length; re-watched more than lectures; suggests visual signposts and bookmarks |

## 3. Length and engagement benchmarks (vendor data)

| Claim | Source | Status |
|---|---|---|
| 3–5 min videos average 43% engagement; instructional 3–5 min videos average 74% | Wistia, *State of Video 2024*, via https://wistia.com/blog/insights-state-of-video-report | Reported in search results (checked 2026-12); not read in the full report. Vendor data. |
| Under-1-min videos average 52% engagement; recommended lengths by goal: explain/demo 1–5 min, convert/nurture (webinars, walkthroughs) 5–30 min, train 30+ min | Wistia, *State of Video 2026*, https://wistia.com/blog/optimal-video-length (checked 2026-12) | Vendor data |
| A plurality (over 30%) of viewers prefer 3–6 minute instructional videos | TechSmith, *Video Viewer Trends* 2024, https://techsmith.com/2024-video-viewer-trends-report.html | Reported via TechSmith blog summary (checked 2026-12); survey preference, not behaviour |

Use these to sanity-check, not to set length. Length follows the outcome (section 2).

## 4. Accessibility

W3C, WCAG 2.2, Guideline 1.2 Time-based Media (checked 2026-12):

| SC | Level | Requirement | Editing consequence |
|---|---|---|---|
| 1.2.2 Captions (Prerecorded) | A | Captions for all prerecorded audio in synchronized media | Caption file for every deliverable; include speaker IDs and meaningful sounds |
| 1.2.3 Audio Description or Media Alternative | A | Audio description or a full text alternative | Narrate on-screen actions; or supply a transcript describing visuals |
| 1.2.5 Audio Description (Prerecorded) | AA | Audio description for all prerecorded video | Not needed if all important visual information is already in the audio; write narration to satisfy this |

https://www.w3.org/WAI/WCAG22/Understanding/audio-description-prerecorded (checked 2026-12); https://www.w3.org/WAI/WCAG21/Understanding/captions-prerecorded.html (checked 2026-12). Many organisations' policies and some laws reference WCAG AA; confirm the client's requirement. Caption style and timing: `ve-color-graphics-finish`.

## 5. Format playbooks

All **heuristic** unless sourced above; these are practitioner defaults.

### Screencast / software tutorial
- Record at a display scale that keeps UI text legible on a phone; in post, zoom to the working area (typical 150–200%) and pan with the action.
- Cut cursor wander and loading waits; speed-ramp long waits with a "time passes" signal.
- Highlight the click target a beat before the click; narrate the action ("open Settings, top right").
- One step per chapter; step title card or overlay at each start.
- Keep keyboard shortcuts on screen as a small badge when used.

### Explainer (animated or live)
- Script to one idea; storyboard so each sentence has one picture.
- Visual appears on the noun; text labels are nouns, not sentences.
- Music low and sparse, drops out under the hardest explanation.

### Lecture to course module
- Paper edit first (`ve-story-in-the-edit`): list concepts, find each concept's start and end, discard references to the room ("as Jane said in section").
- Cut each concept into its own video; write a 10–20s cold open recapping the prior concept only if needed.
- Use the speaker shot for the frame and the slide/screen shot for the detail; never hold a static slide alone for long.

### Training and compliance
- Scenario first, rule second: show the situation, pause for the decision, then the rule.
- Keep each module to one behaviour.
- Legal or policy language goes on screen exactly as approved; narration paraphrases.

### Internal comms / CEO update
- Lead with the change and what it means for the viewer; reasons second; thank-yous last or cut.
- Cut to one camera angle per thought; use jump cuts honestly rather than hiding them under B-roll.
- Under 3 minutes unless it is an all-hands record.

### Keynote and webinar edits
- Make two products: the full archival record (cut only dead air, tech failures, housekeeping) and a highlight edit.
- In the highlight edit, open on the best demo or announcement, not the welcome.
- Move Q&A answers next to the section they extend; cut questions to their shortest form.
- Multicam: speaker for emphasis, slides for content, audience only for real reactions.
- Replace slide footage from a camera with the original slide files, conformed to timing, when available.

## 6. Worked restructure: 60-minute webinar to on-demand

| Original order | Minutes | Decision |
|---|---|---|
| Housekeeping, intros, sound checks | 0–6 | Cut. Replace with 15s title and a one-line promise |
| Speaker background and company slide | 6–12 | Cut to one lower-third and one sentence |
| Problem framing | 12–20 | Keep, tighten to about 4 min |
| Live demo (with a failed attempt) | 20–38 | Keep; cut the failure unless it teaches; zoom screen |
| Customer story | 38–45 | Keep 2 min; move after demo payoff |
| Q&A | 45–60 | Distribute best 3 answers into the demo and problem sections |
| Result | about 18 min, chaptered | Plus a 2–3 min highlight with the demo's payoff first |

## 7. Bibliography

- Mayer, Richard E. *Multimedia Learning*. 3rd ed. Cambridge UP, 2021.
- Mayer, Richard E., and Logan Fiorella, eds. *The Cambridge Handbook of Multimedia Learning*. 3rd ed. Cambridge UP, 2022.
- Mayer, Richard E. "Research-Based Principles for Designing Multimedia Instruction." In Overson, Hakala, Kordonowy & Benassi, eds., e-book on applying the science of learning, APA Division 2, 2023 (UNH-hosted PDF above).
- Guo, Philip J., Juho Kim, and Rob Rubin. "How Video Production Affects Student Engagement: An Empirical Study of MOOC Videos." *L@S 2014*. doi:10.1145/2556325.2566239.
- Sweller, John. Cognitive load theory, foundational to Mayer's extraneous/essential/generative split; see Sweller, Ayres & Kalyuga, *Cognitive Load Theory* (Springer, 2011).
- Clark, Ruth C., and Richard E. Mayer. *e-Learning and the Science of Instruction*. 4th ed. Wiley, 2016.
- W3C. *Web Content Accessibility Guidelines (WCAG) 2.2*, Guideline 1.2.
- Wistia, *State of Video* reports, 2024 and 2026.
- TechSmith, *Video Viewer Trends* report, 2024.
