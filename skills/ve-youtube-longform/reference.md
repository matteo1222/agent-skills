# ve-youtube-longform reference

Specs, tables, worked analyses and sources for [SKILL.md](SKILL.md). Confidence labels: **documented** (the platform or author says it), **consensus** (several top practitioners say it), **heuristic** (common practice, weakly evidenced).

## Platform facts (verified 2026-12)

| Fact | Value | Source | Checked |
|---|---|---|---|
| Intro key moment | Share of audience still watching after the first 30 s. A high Intro may mean the first 30 s matched the expectation set by thumbnail and title | YouTube Help, "Measure key moments for audience retention", https://support.google.com/youtube/answer/9314415 | 2026-12 |
| Key moment types | Intro, Top moments (almost no one dropped off), Spikes (rewatched or shared), Dips (skipped or stopped watching) | same | 2026-12 |
| Graph shapes | Flat line = watched start to finish; gradual decline = losing interest over time; spike = more watching, rewatching or sharing; dip = leaving or skipping | same | 2026-12 |
| Key moments eligibility | Video at least 60 s long and at least 100 views; data takes 1–2 days | same | 2026-12 |
| Typical retention band | Compares against your 10 latest videos of similar length | same | 2026-12 |
| Absolute retention counts | Can exceed view count because one viewer may rewatch | same | 2026-12 |
| Test & Compare | Up to three titles, thumbnails, or combinations; winner chosen by watch time share, not CTR | YouTube Help, https://support.google.com/youtube/answer/16391400 and https://support.google.com/youtube/answer/13861714 | 2026-12 (via search summary of the Help pages) |
| Chapters | First timestamp 00:00; at least three timestamps in ascending order; each chapter at least 10 s | YouTube Help, "Video Chapters", https://support.google.com/youtube/answer/9884579 | 2026-12 (via search summary) |
| End screens | Last 5–20 s of a video; video at least 25 s; up to four elements on 16:9; not available on made-for-kids | YouTube Help, https://support.google.com/youtube/answer/6388789 | 2026-12 |
| Shorts vs long-form boundary | Square or vertical uploads up to 3 min are Shorts; 16:9 stays long-form at any length | YouTube Help, https://support.google.com/youtube/answer/15424877 | 2026-12 |
| Podcast audience | Over 1 billion monthly active viewers of podcast content (as of January 2025) | YouTube blog, https://blog.youtube/news-and-events/1-billion-monthly-podcast-users/ | 2026-12 |
| Podcasts on TV | Over 700 million hours of podcasts watched on living-room devices in October 2025, up from 400 million a year earlier | YouTube blog, https://blog.youtube/news-and-events/podcasts-living-room-in-2025/ | 2026-12 (via search summary) |
| Impressions CTR definition | How often viewers watched a video after seeing a thumbnail | YouTube Help, https://support.google.com/youtube/answer/9314355 | 2026-12 |

**Not verified this session.** The often-quoted line that "half of all channels and videos have an impressions CTR between 2% and 10%" did not appear on the current reach Help page. Do not cite it as a YouTube figure. Third-party "good retention" benchmarks (for example 50–60% still watching at 30 s, or 35–50% average percentage viewed) come from vidIQ, 1of10 and similar vendors; treat them as **practitioner heuristics** from those vendors.

## Reading retention graphs

YouTube documents four shapes (flat, gradual decline, spike, dip). The causes and fixes below are **heuristic** interpretations used by working YouTube editors; confirm each by rewatching the timecode.

| Shape | Where | Likely cause | Fix in the edit |
|---|---|---|---|
| Steep drop in first 30 s, below the typical band | 0:00–0:30 | Opening does not confirm the package; slow greeting; logo; recap of the title | Move the promise-confirming shot to frame 1; cut everything before the hook; restate the question in the first line |
| Second slide 0:45–2:00 | Just after the hook | "Context" or backstory dump before the first payoff | Move the first payoff earlier; trickle context into later beats; add a re-engagement beat |
| Cliff (sudden step down) at one timecode | Anywhere | Sponsor read, off-promise tangent, "before we start" housekeeping, audio problem, a spoiler in a chapter title that lets viewers skip | Move or shorten the segment; bridge the sponsor; rename the chapter |
| Gradual decline steeper than the typical band | Body | Uniform pace; no new questions; repetitive beats | Reorder beats by escalation; cut the weakest beat; add a re-engagement every 2–3 min |
| Flat plateau | Body | Working. Viewers watching start to finish | Study what is on screen there and reuse the pattern |
| Spike | Anywhere | Rewatching a great moment, or confusion (a number spoken too fast, a tiny on-screen detail), or a share | Rewatch: if confusion, slow it, add on-screen text; if delight, tease it earlier |
| Dip that recovers | Anywhere | Viewers skipping a section (seek bar), typically an intro, sponsor or recap | Shorten or cut the skipped section; it is telling you it is optional |
| Drop before the true end | Last 10–15% | Ending signalled early ("that's it for today", outro music) | Remove the early signal; end on the payoff; make the end screen content |
| Rise at the very end | Last seconds | Viewers seeking to the end to find the result | The payoff is the draw; keep it, but tease it so they watch through rather than seek |

Procedure:

1. Open the video's retention report after the 1–2 day processing window.
2. Compare the curve to the typical-retention band first; a curve that tracks the band is normal for this channel.
3. Note the Intro value. If it is under the band, the problem is the package-to-opening match, not the body.
4. List every dip and spike with timecode. Rewatch each with the shape table above.
5. Write the fix for the next video and, if the video is new, consider re-cutting (YouTube Studio's editor can trim without re-uploading; check current limits before promising this).

## The MrBeast production guide (leaked 2024)

Status: a 36-page onboarding document circulated in September 2024 and widely attributed to Jimmy Donaldson. Neither MrBeast nor Beast Industries is reported as confirming it (Tubefilter, 2024-09-17). Treat it as authored practitioner guidance from the most-watched channel, not as YouTube documentation.

Paraphrased content relevant to editing (from Alexander Jarvis's transcription and Simon Willison's excerpts):

| Section | The guide's job for it |
|---|---|
| Metrics | Track CTR, average view duration, average view percentage. AVP matters less to production staff because length is decided by leadership; aim to hold people as long as possible |
| First minute | The most important minute; most drop-off happens here. Good lighting, match the title and thumbnail, planned dialogue, interesting content early. Losing 21 million of 60 million first-minute viewers is described as a reasonably good result |
| Minutes 1–3 | Move from hype to showing the content; "crazy progression" compresses days of story early; a re-engagement near minute 3 |
| Minutes 3–6 | Fast, simple, quick scene changes, stimulating content tied to the story; viewers who make it through the first half are likely to finish; a second re-engagement near minute 6 |
| Minutes 6–end | Viewers are in a passive lull; longer explanations fit here; weak content still hurts. Do not signal the ending except to hype the final payoff; endings should be abrupt |
| Wow factor | Something no other creator would do (crane lifting a house onto the circle early in the 100-days video); not measurable, but builds the brand |

Use: the minute-by-minute jobs are the clearest public statement of a retention-structured edit. Do not transplant the pace into a calm essay or a podcast.

## Mode defaults

| Mode | Hook default | Cut density (heuristic) | B-roll | Music | Ending |
|---|---|---|---|---|---|
| Entertainment / challenge | The premise and scale in the first shot | Fast scene changes minutes 1–6, slower after | Coverage of the action itself | Constant, shifts by section | Abrupt after payoff |
| Talking-head explainer | Strongest claim or result first | Jump cuts on every dead pause; framing alternates wide/punch-in | Every concrete noun, number, place | Low bed, drops out for key lines | Restate the takeaway in one line, end |
| Vlog | A striking moment from later in the day, or a question for the day | Montage for logistics, held shots for people | Narrative inserts, time-lapses | Drives rhythm; changes mark scenes | Abrupt (Neistat lineage) |
| Video essay | The thesis or a provocative example | Slower; let images play; silences for looking | The evidence itself: clips, stills, documents, maps | Sparse; scored to argument turns | Return to the opening image with new meaning |
| Video podcast | A cold-open pull quote from the episode | Cut on speaker change only for full thoughts; hold reactions | Rare; occasional graphic or document | Intro sting only | Clean out, plus clip of next episode if any |
| Documentary-style report (Johnny Harris lineage) | The question and the place | Medium; maps and archive in sequence | Maps, archival, on-location reporter | Textured, tension-building | Answer the question, then a human beat |

## Talking-head jump-cut technique

| Choice | Default | Why |
|---|---|---|
| What to remove | Breaths over about half a second, ums, false starts, repeated phrases | Removes cost, not meaning (**consensus**) |
| What to keep | Thinking pauses before a key idea; laughs; a reaction | These carry personality and emphasis |
| Hiding the jump | Alternate between two framings (for example 100% and about 115–120% scale) at cut points | Reads as camera coverage, not a glitch (**heuristic**) |
| Emphasis zoom | Slow push or punch-in only on the sentence that matters most in a section | If every cut zooms, none mean anything |
| B-roll trigger | Concrete noun, number, place, product, quote | Shows the specific thing; resets the eye |
| Text pop-ups | Key term or number only; on screen long enough to read twice | Over-texting competes with the speaker |

Vendor descriptions of Ali Abdaal's style (shots of roughly 2–5 s, highlighted keywords) come from tool and freelancer marketing pages, not from Abdaal; treat as **heuristic**.

## Video podcast multicam rules (heuristic, consensus among podcast editors)

1. Default to the speaker's single. Hold it for the length of a complete thought.
2. Cut to a listener only for a visible reaction that adds meaning.
3. Use the wide shot to reset after crosstalk or a long exchange, and as the safe angle.
4. Do not cut on interjections under about a second; keep the speaker's shot and let the audio carry it.
5. Lead the cut slightly behind the audio (L-cut) when a new speaker starts, so the viewer hears before seeing (see `ve-cutting-grammar`).
6. Cold-open with the strongest 15–45 s from the episode, then the title.
7. Chapters per topic; they double as clip candidates for `ve-short-form-vertical`.

## Worked analysis: re-cutting a weak opening

Draft (explainer, 14 min): 0:00 logo sting (4 s), 0:04 "Hey everyone, welcome back" (6 s), 0:10 sponsor mention (12 s), 0:22 history of the topic (90 s), 1:52 first result.

Retention: Intro well under the typical band; a cliff at 0:10; steady slide to 2:00.

Re-cut:
1. Open on the first result's most surprising frame and the line that states it (from 1:52).
2. One sentence of stakes: why this result matters to the viewer.
3. One sentence of map: "To see why, we need to go back to ___."
4. History cut from 90 s to 35 s, with B-roll on every named thing.
5. Sponsor moved after the first payoff, around 2:30, bridged from an open question.
6. Logo and greeting deleted.

## Sources

Primary platform documentation (all checked 2026-12):
- YouTube Help, "Measure key moments for audience retention", https://support.google.com/youtube/answer/9314415
- YouTube Help, "Understand your YouTube video reach", https://support.google.com/youtube/answer/9314355
- YouTube Help, "Understand your YouTube content performance", https://support.google.com/youtube/answer/12220281
- YouTube Help, "A/B test titles & thumbnails", https://support.google.com/youtube/answer/16391400
- YouTube Help, "Video Chapters", https://support.google.com/youtube/answer/9884579
- YouTube Help, end screens, https://support.google.com/youtube/answer/6388789
- YouTube Help, "Understand three-minute YouTube Shorts", https://support.google.com/youtube/answer/15424877
- YouTube blog, 1 billion monthly podcast viewers, https://blog.youtube/news-and-events/1-billion-monthly-podcast-users/
- YouTube blog, "How podcasts took over the living room in 2025", https://blog.youtube/news-and-events/podcasts-living-room-in-2025/
- YouTube Culture & Trends, 2025 end-of-year summary, https://blog.youtube/culture-and-trends/end-of-year-summary-2025/

Practitioner sources:
- "How to Succeed in MrBeast Production" (leaked 2024). Transcription: https://www.alexanderjarvis.com/memo-how-to-succeed-in-mrbeast-production/ ; excerpts and commentary: Simon Willison, https://simonwillison.net/2024/Sep/15/how-to-succeed-in-mrbeast-production/ ; authenticity status: Tubefilter, https://www.tubefilter.com/2024/09/17/mrbeast-internal-production-guide-leaked-key-points/
- Paddy Galloway on *The Colin & Samir Show*, "The New Rules of YouTube", https://www.colinandsamir.com/resources/the-new-rules-of-youtube-from-paddy-galloway
- Tony Zhou and Taylor Ramos, "Postmortem: Every Frame a Painting" (Medium, 2017-12-03), https://medium.com/@tonyszhou/postmortem-1b338537fabc (page refused automated fetch; content taken from the Wikipedia summary, https://en.wikipedia.org/wiki/Every_Frame_a_Painting)
- Evan Puschak (Nerdwriter), Wikipedia, https://en.wikipedia.org/wiki/Evan_Puschak
- Lessons from the Screenplay background, https://independent-magazine.org/2021/08/19/education-meets-entertainment-in-lessons-from-the-screenplay/
- Casey Neistat practice: practitioner analyses (Artlist, No Film School, 2016), https://nofilmschool.com/2016/08/7-storytelling-techniques-you-can-learn-filmmaker-youtube-star-casey-neistat ; secondary, **heuristic** weight
- Johnny Harris process: David Perell, *How I Write* episode with Johnny Harris; map workflow via aescripts, https://aescripts.com/learn/how-johnny-harris-makes-maps ; secondary
- Todd Beaupré (YouTube) statements on length and TV viewing, as reported by PPC Land and YouTube's creator update with Rene Ritchie, https://blog.youtube/creator-and-artist-stories/youtube-update-august-22-2024/ ; secondhand

Craft texts this skill leans on but does not restate: Walter Murch, *In the Blink of an Eye*; Karen Pearlman, *Cutting Rhythms*. See `ve-taste-foundations` and `ve-rhythm-pacing`.
