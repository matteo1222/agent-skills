---
name: ve-short-form-vertical
description: Editing vertical short-form video for YouTube Shorts, TikTok and Instagram Reels. Covers the first second and the hook, viewed vs swiped away and stayed-to-watch metrics, engaged views vs views, loops and rewatch, length choices (Shorts and Reels up to 3 minutes, TikTok longer), burned-in captions and on-screen text, reading speed, 9:16 framing and per-platform safe zones (Meta 14/35/6 percent, TikTok safe-zone files, Google vertical guidance), reframing 16:9 into 9:16, trends and sounds, music limits and copyright blocks on Shorts over one minute, originality and watermark rules, and clipping long-form videos and podcasts into shorts. Use when cutting a Short, TikTok or Reel, fixing a high swipe-away rate, choosing captions or text placement, checking safe zones, building a loop, adapting a trend, or turning a long video or podcast into vertical clips.
---

# Short-form vertical

This skill decides how a 9:16 video under about three minutes opens, holds, loops and reads on a phone in a swipe feed. It covers original shorts and clips cut from long-form. It hands off long-form structure to `ve-youtube-longform`, paid vertical ads to `ve-advertising-marketing`, caption styling and export specs to `ve-color-graphics-finish`, and music editing to `ve-sound-music`. Specs, safe-zone tables with URLs, and the bibliography are in [reference.md](reference.md).

## Success function

A short works when the viewer does not swipe in the first seconds, watches to the end, and does something: rewatches, sends it, follows, or clicks through to the long video.

| Signal | Platform term | What it tells the edit |
|---|---|---|
| Survived the first seconds | YouTube "Stayed to watch" / Studio's "Viewed (vs. swiped away)"; percentage of times viewers stayed past the initial seconds (**documented**) | The first frame and first line |
| Views vs engaged views | Since 31 March 2025 a Shorts view counts on every start or replay; the old metric is now "engaged views" (**documented**, reported by TechCrunch and others) | Compare across that date with engaged views only |
| Average percentage viewed over 100% | Loops and replays count (**heuristic** reading of third-party analytics guides) | The loop works, or one moment is being rewatched |
| Sends per reach | Instagram's top ranking signals are watch time, likes and sends; sends matter most for reaching non-followers (Adam Mosseri, January 2025, **documented**) | Is it worth sending to a friend |
| Watch completion | TikTok says finishing a video is a strong interest signal (reported secondhand) | Length matches content |

No platform publishes target benchmarks for these metrics. Third-party "good" numbers are vendor heuristics.

## Decision procedure

1. **Decide the one idea.** A short carries one premise, one payoff. Write it in under ten words; if you cannot, it is two shorts (Jenny Hoyos's rule of thumb from interviews, **heuristic**).
2. **Pick the length from the idea, not the cap.** Shorts and Reels allow up to 3 minutes; TikTok allows longer. Default: as short as the payoff allows, often 15–45 s for a single gag or fact; 60–180 s only for a story with a turn. On TikTok, the Creator Rewards Program pays only on videos over one minute (**documented**, TikTok newsroom), which is a business choice, not an editing one. On YouTube, a Short over one minute with any active Content ID claim is blocked globally (**documented**), so clear music first.
3. **Build the first second.** Frame 1 must already be the video: motion, a face mid-sentence, the object, the result. No black, no logo, no fade-in, no "so". Default: the first spoken words state the premise or the conflict; the first image shows it (**consensus**; TikTok tells advertisers to put the proposition in the first 3 s and the hook in the first 6 s, **documented**).
4. **Write the last line before the middle.** Decide the payoff and last line, then cut the middle to get there by the shortest believable route (Hoyos, interview summaries, **heuristic**).
5. **Design the loop.** Make the last frame or line flow back into the first, so a replay feels like continuation: an unfinished sentence completed by the opening, a matching image, a question the opening answers. Default: try a loop on every short; drop it if it costs clarity (**heuristic**).
6. **Cut tight, but leave reaction room.** Remove every breath and dead frame in talking sections. Hold one beat on the payoff so it registers. See `ve-rhythm-pacing`.
7. **Caption for sound-off and for sound-on.** Burn in captions for speech unless the platform's auto-captions are adequate and on-brand. Default: one to four words per caption card, synced to speech, high contrast, inside the safe zone. Ceiling: never faster than about 20 characters per second (Netflix English adult reading speed, **documented** as a subtitle standard). Add on-screen text for the premise in frame 1 if the hook is visual. TikTok still assumes sound-on; use sound as half the hook.
8. **Frame for 9:16 and the UI.** Shoot or reframe for vertical. Keep faces, captions and key text out of the top bar, the bottom caption and username area, and the right-side button rail. Default box on 1080×1920: keep critical elements between about y = 270 and y = 1250, and x = 120 to 780 in the lower half (composite **heuristic** from Meta's published percentages and measured TikTok overlays; table in [reference.md](reference.md#safe-zones)).
9. **Choose sound.** Original voice first; then a trend sound only if the trend's format fits the idea. Check the platform's library and licence: YouTube's Shorts Audio Library allows most songs for up to 90 s in a 3-minute Short, some only 60 or 30 s (**documented**). On Instagram, original content is rewarded; reposts with only a watermark, border or subtitles are not original (**documented**, April 2026).
10. **End on the payoff.** No outro, no "follow for more" card after the punchline unless it is part of the loop. If clipping long-form, use YouTube's related-video link so the Short points to the source (added automatically by Studio's clip tool unless the Short is private, unlisted or made for kids, **documented**).
11. **Export clean per platform.** Upload without other apps' watermarks; Instagram avoids recommending Reels with other apps' logos, your own logo is fine (Mosseri, reported by Social Media Today). Export settings in `ve-color-graphics-finish`.
12. **Read back.** Check stayed-to-watch first. Low means the first second failed. High stay but low completion means the middle sags. Re-cut the next one, not just the caption.

## Clipping long-form and podcasts into shorts

1. Scan the transcript and retention graph of the long video. Spikes and topic starts are candidates.
2. Pick moments that stand alone: one claim, one story, one reaction. A clip that needs "as I said earlier" fails.
3. Start inside the moment. Cut the question and keep the answer's first strong sentence; add the question as on-screen text if needed.
4. Reframe: track the speaker; in two-shots, cut between singles rather than squeezing both into a letterbox. Avoid blurred-letterbox 16:9 unless the wide image is the point.
5. Trim every pause; tighten crosstalk.
6. End on the punchline or the turn, ideally looping to the opening line.
7. Caption everything; podcasts are almost all speech.
8. Link back to the source video.

## Principles

- **The first frame is the thumbnail.** In a swipe feed there is no package to set expectations; frame 1 does that job (**consensus** among short-form creators; YouTube's stayed-to-watch metric measures exactly this). Break it never.
- **A hook should not feel like a hook.** The best openings start the story at its most interesting point rather than announcing that something interesting is coming (Jenny Hoyos, interviews, **heuristic** via summaries).
- **One idea, then stop.** Short-form rewards a single payoff delivered fast (**consensus**). Break it for multi-part series, where the cliffhanger is the payoff.
- **Loops turn completion into rewatch.** A seamless end-to-start join adds replays, which now count as views on Shorts (**documented** counting; loop effect **heuristic**).
- **Sound-on platform, sound-off viewer.** TikTok calls itself a sound-on experience (**documented**); many viewers still watch muted. Make the video work both ways.
- **Text must be readable at feed speed.** Use the platform's UI-safe area and a reading speed under about 20 cps (Netflix English guide). TikTok's ad guidance recommends 5–10 words per second of displayed text (**documented**, but read it as a density ceiling, not a target).
- **Native beats polished.** TikTok advises a DIY, not over-polished look so creative fits the feed (**documented**, ad best practices). Break it for formats whose appeal is craft: animation, high-end b-roll, satisfying process.
- **Original beats reposted.** Instagram stops recommending accounts that mostly repost others' content; a watermark or added subtitles do not make a repost original (**documented**, April 2026).
- **Trends are formats, not songs.** Adopt a trend when its structure carries your idea; the sound is secondary (**heuristic**). Trends go stale in days; check TikTok Creative Center's trend pages on the day you cut.

## Taste: top tier vs competent

**Top tier**
- The first frame contains motion, a face and the premise at once.
- Captions are edited, not transcribed: filler removed, emphasis words styled, timed to land with the beat.
- Every cut changes information. Nothing repeats except the loop.
- The loop is invisible: viewers are on the second play before they notice.
- Clips from long-form feel written for vertical: reframed, re-captioned, re-opened.

**Competent but not top tier**
- Good hook, then a flat middle with no turn.
- Captions correct but crammed into a two-line block in the bottom third, under the UI.
- A trend sound used because it is trending, not because it fits.

**Amateur tells**
- A fade-in or black first frame; a logo intro.
- "Wait for it" or "watch till the end" instead of an actual hook.
- 16:9 footage letterboxed in a 9:16 frame with tiny faces.
- Captions or the key text hidden behind the like/comment rail or the caption area.
- A competitor's watermark on the upload.
- An outro card after the punchline.
- A one-minute-plus Short with unlicensed music (blocked globally on YouTube).
- Clips that begin with "So, as I was saying".

## Diagnostic checklist

1. Is the premise visible or audible in the first second?
2. Can the idea be said in under ten words?
3. Is there anything before the hook (fade, logo, breath, "so") to cut?
4. Does every cut add information?
5. Does the payoff get a beat to land?
6. Does the end flow into the start?
7. Are captions present, synced, high-contrast, and slower than about 20 cps?
8. Are faces, captions and text inside the safe box on all target platforms?
9. Is the sound licensed for this platform and this length?
10. Is the upload free of other apps' watermarks?
11. Does a clipped short stand alone without the long video?
12. Is the length chosen by the idea, not by the platform cap?
13. Is there a reason to send it to a friend?
14. Is the long-form source linked where available?

## Study list

- **Jenny Hoyos's YouTube Shorts.** Watch for the hook stated in a handful of words, story compression, and endings that cut back into the start. Her interviews (Creator Science, *My First Million*) explain the write-the-last-line-first method.
- **MrBeast's Shorts.** Scale shown in frame 1; no setup.
- **TikTok Creative Center Top Ads and trend pages.** Study current hooks and formats by industry; check on the day you cut.
- **Podcast clip channels of large shows.** Watch how the question is dropped and the answer starts the clip; how captions carry the pace.
- **Instagram's @creators account.** Platform statements on originality, ranking signals and new Reels features.

## Hand-offs

- `ve-youtube-longform`: the long video the clips come from; packaging; retention graphs over 60 s.
- `ve-advertising-marketing`: paid vertical ads, Spark Ads, UGC ads, ABCD and platform creative guidance.
- `ve-color-graphics-finish`: caption styling, fonts, export settings, safe areas for other formats.
- `ve-sound-music`: cutting music, trending sound edits, loudness.
- `ve-rhythm-pacing`: micro-timing of jokes and beats.
- `ve-cutting-grammar`: match and graphic cuts used for loops and transitions.
- `ve-highlights-montage`: gaming and sports vertical clips, fan edits.
- `ve-music-video`: lyric shorts and performance clips.
- `ve-edit-review`: a formal notes pass on a batch of shorts.
