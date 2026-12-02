# Colour, graphics and finish: reference

Companion to [SKILL.md](SKILL.md). Specs, tables and the bibliography. Platform numbers were checked in December 2026; each row gives its URL. Labels: **documented** (the source says it), **consensus** (several top practitioners say it), **heuristic** (common practice, weakly evidenced).

## Export and delivery specs

### YouTube (long-form and Shorts)

Source: YouTube Help, *Recommended upload encoding settings*, https://support.google.com/youtube/answer/1722171 (checked 2026-12). **Documented.**

| Setting | Value |
|---|---|
| Container | MP4, no edit lists, moov atom at the front (fast start) |
| Video codec | H.264, progressive, High Profile, 2 consecutive B-frames, closed GOP of half the frame rate, CABAC, variable bitrate, 4:2:0 |
| Frame rate | Same as recorded (24, 25, 30, 48, 50, 60 common). Deinterlace before upload (1080i60 → 1080p30). |
| Audio | AAC-LC, Opus or Eclipsa Audio; 48 kHz; mono 128 kbps, stereo 384 kbps, 5.1 512 kbps |
| Colour (SDR) | BT.709 primaries, transfer and matrix. Untagged files are assumed BT.709. Full range is converted to limited. RGB matrices not recommended. |

| Resolution | SDR, 24/25/30 fps | SDR, 48/50/60 fps | HDR, 24/25/30 fps | HDR, 48/50/60 fps |
|---|---|---|---|---|
| 8K | 80–160 Mbps | 120–240 Mbps | 100–200 Mbps | 150–300 Mbps |
| 2160p | 35–45 Mbps | 53–68 Mbps | 44–56 Mbps | 66–85 Mbps |
| 1440p | 16 Mbps | 24 Mbps | 20 Mbps | 30 Mbps |
| 1080p | 8 Mbps | 12 Mbps | 10 Mbps | 15 Mbps |
| 720p | 5 Mbps | 7.5 Mbps | 6.5 Mbps | 9.5 Mbps |
| 480p | 2.5 Mbps | 4 Mbps | not supported | not supported |

Upload above these minimums when you can; YouTube re-encodes everything.

| Topic | Rule | Source (checked 2026-12) |
|---|---|---|
| Aspect ratio | 16:9 is standard on desktop; the player adapts to vertical and square. Do not add black bars or padding to the file. 16:9 resolutions: 3840×2160, 2560×1440, 1920×1080, 1280×720 and lower. | https://support.google.com/youtube/answer/6375112 |
| HDR | PQ or HLG transfer, Rec.2020 primaries and non-constant-luminance matrix, 10 or 12 bit. PQ files should carry SMPTE ST 2086 mastering display data and MaxCLL/MaxFALL. Grade in Rec.2020; a DCI-P3 grade gives wrong results. Codecs: VP9 Profile 2, AV1, HEVC; ProRes and DNxHR work at high bitrates. | https://support.google.com/youtube/answer/7126552 |
| Shorts | Square or vertical uploads up to 3 minutes are Shorts (standard channels from 15 Oct 2024). Shorts over 1 minute with any active Content ID claim are blocked globally. | https://support.google.com/youtube/answer/15424877 |

Starter ffmpeg export matching the YouTube SDR spec (1080p, 24 fps example):

```
ffmpeg -i master.mov -c:v libx264 -profile:v high -pix_fmt yuv420p -b:v 10M -maxrate 16M -bufsize 20M \
  -g 12 -bf 2 -flags +cgop -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv \
  -c:a aac -b:a 384k -ar 48000 -movflags +faststart out.mp4
```

Set `-g` to half the frame rate. Verify with `ffprobe -v error -show_streams out.mp4`.

### Other platforms

| Platform | Key specs | Status | Source (checked 2026-12) |
|---|---|---|---|
| Spotify video podcasts | MP4 (or MOV); one video and one audio track of equal length; H.264 or HEVC; 1080p or higher; 16:9 (others letterboxed or pillarboxed; do not add borders); 25 Mbit/s CBR for 1080p, 35 Mbit/s for 4K; 24/25/30/50/60 fps; keyframe about every 1 s; Rec.709 SDR preferred (Rec.2020 and HDR are converted or tone-mapped); progressive; AAC-LC, PCM or FLAC ≥128 kbps stereo; under 10 GB and 4 h recommended (60 GB, 12 h max). | **Documented** | https://support.spotify.com/us/podcasters/article/video-specs/ |
| TikTok in-feed ads | 9:16 (recommended) min 540×960; 16:9 min 960×540; 1:1 min 640×640; up to 10 minutes; ≤500 MB; ≥516 kbps; .mp4/.mov/.mpeg/.3gp/.avi. Safe zone depends on caption length and add-ons: use TikTok's downloadable templates. | **Documented** | https://ads.tiktok.com/help/article/tiktok-auction-in-feed-ads |
| TikTok organic | 1080×1920 9:16 recommended. Maximum length and file size are reported inconsistently by third parties; no official page found. | **Heuristic** | No official URL found |
| Instagram / Facebook Reels | 9:16 full screen. Meta's Reels-ads documentation: keep the bottom 35% free of text, logos and key elements. Organic reel length reported as up to 3 minutes by trade press. | **Documented** (bottom 35%); length **heuristic** | https://developers.facebook.com/documentation/ads-commerce/marketing-api/creative/reels-ads |
| Netflix | IMF package to SMPTE ST 2067-21:2020 Application #2E; UHD 3840×2160 or HD 1920×1080; immersive audio as IAB Level 0 plug-in. Full picture and HDR requirements sit in the partner spec (v5.1), not re-read here. | **Documented** for the items listed | https://partnerhelp.netflixstudios.com/hc/en-us/articles/7262346654995 (redirects to Netflix studio partner portal) |
| Broadcast | Follow the broadcaster's own delivery spec (e.g. DPP in the UK). Safe areas below. | n/a | Broadcaster's spec |

## Safe areas

| Standard or platform | Action safe | Title / graphics safe | Status | Source (checked 2026-12) |
|---|---|---|---|---|
| SMPTE ST 2046-1 (16:9 HD/UHD) | 93% of width and height, centred | 90% of width and height, centred | **Documented** | https://pub.smpte.org/doc/st2046-1/20091123-pub/st2046-1-2009.pdf |
| ITU-R BT.1848 | 3.5% margin each edge | 5% margin each edge | **Documented** (via search summary) | https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.1848-1-201510-I!!PDF-E.pdf |
| Meta Reels (ads) | — | Keep bottom 35% clear | **Documented** | Meta Reels ads URL above |
| Meta Reels/Stories, top and sides | — | 14% top, 6% sides | **Documented** for Reels ads per Meta Ads Guide; owned by `ve-short-form-vertical` reference | see `ve-short-form-vertical` |
| TikTok | — | Use TikTok's safe-zone template; right-hand action buttons and bottom caption area vary with caption length | **Documented** (template-based) | TikTok in-feed ads URL above |
| YouTube Shorts | — | Keep text out of the bottom band (title, channel, buttons) and right edge; no official numbers found | **Heuristic** | n/a |

Practical rule for multi-platform 9:16 text: keep key text in the middle band, roughly between 15% and 65% of frame height and 6–10% in from each side (**heuristic**, the intersection of the quoted zones). Hand off detailed short-form layout to `ve-short-form-vertical`.

## Captions and subtitles

### Netflix English (USA) Timed Text Style Guide and general requirements

Sources (checked 2026-12, all **documented**):
https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide ;
https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements ;
https://partnerhelp.netflixstudios.com/hc/en-us/articles/360051554394-Timed-Text-Style-Guide-Subtitle-Timing-Guidelines

| Rule | Value |
|---|---|
| Characters per line | 42 |
| Lines | 2 maximum; one line where possible |
| Reading speed | Adult: up to 20 characters per second. Children's: up to 17 cps. |
| Minimum duration | 5/6 second (20 frames at 24 fps) |
| Maximum duration | 7 seconds |
| Gap between subtitles | 2 frames minimum; gaps should be either 2 frames or at least half a second (close 3–11 frame gaps at 24 fps) |
| In-time | First frame of audio (within 1–2 frames). If speech starts on or within half a second after a cut, start on the cut. |
| Out-time near a cut | If the out-time falls within half a second before a cut, extend to 2 frames before the cut. Last resort: up to 12 frames after the cut. |
| Out-time with no following subtitle | Ideally at least half a second after audio ends |
| Scene changes | Generally do not cross them |
| Position | Centred, top or bottom; move to avoid on-screen text |
| File format | TTML/IMSC per the delivery spec; percentage values, not pixels |
| Line breaks | Bottom-heavy pyramid. Break after punctuation, before conjunctions and prepositions. Never split article/adjective from noun, first from last name, subject pronoun from verb, verb from auxiliary or negation. |
| Italics | Narration, off-screen narrators, inner thoughts, sung lyrics, voices through devices when the speaker is not in the scene, foreign words not in the dictionary, titles of works |
| SDH | Speaker IDs and sounds in [square brackets], lowercase; describe sounds, not visuals; hyphen (no space) for two speakers, one per line; lyrics between ♪ marks; "man", "woman 1" for unidentified speakers |
| Ellipses / interruptions | Ellipsis for trail-offs and pauses of 2 s or more; double hyphen for abrupt interruptions |

### BBC Subtitle Guidelines

Source: BBC Subtitle Guidelines, version shown on the page as 1.2.5, March 2026. https://www.bbc.co.uk/accessibility/forproducts/guides/subtitles/ (checked 2026-12). **Documented.**

| Rule | Value |
|---|---|
| Reading speed | 160–180 words per minute (0.33–0.375 s per word); may rise to match the programme's pace, since viewers prefer verbatim |
| Minimum timing | About 0.3 s per word (e.g. 1.2 s for four words) |
| Line length, broadcast | 37 characters (Teletext), fewer with colour |
| Line length, online | 68% of width for 16:9; 90% for 4:3, 1:1 and 9:16 |
| Lines | 2 for 16:9, 4:3 and 1:1; 3 for 9:16 |
| Font size (authoring) | Line height 7–8% of active video height for 16:9, 4:3, 1:1; 3.9–4.5% for 9:16 |
| Region | For 9:16, keep the subtitle region within the top 87.5% of the frame |
| Speaker colours | In priority order: white, yellow, cyan, green, on a black background; keep a speaker's colour consistent |
| Shot changes | Match subtitles to shots; avoid straddling a cut; merge speech across very short shots if the subtitle then ends at the second cut |
| Lag | Never more than 2 s behind speech |

### WCAG 2.2 criteria for video

Source: W3C, *How to Meet WCAG 2.2*, https://www.w3.org/WAI/WCAG22/quickref/ and Understanding 2.3.1, https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html (checked 2026-12). **Documented.**

| Criterion | Level | What it requires of the editor |
|---|---|---|
| 1.2.2 Captions (Prerecorded) | A | Captions for all prerecorded audio in synchronised media |
| 1.2.3 Audio Description or Media Alternative (Prerecorded) | A | Audio description or a full text alternative |
| 1.2.4 Captions (Live) | AA | Captions for live audio |
| 1.2.5 Audio Description (Prerecorded) | AA | Audio description for prerecorded video. Leave gaps in narration where description can fit. |
| 1.2.6 Sign Language (Prerecorded) | AAA | Sign-language interpretation |
| 1.2.7 Extended Audio Description | AAA | Pause video where gaps are too short for description |
| 1.4.3 Contrast (Minimum) | AA | Text contrast at least 4.5:1; large text (18 pt, or 14 pt bold) at least 3:1. Applies to titles and burned-in text. |
| 2.3.1 Three Flashes or Below Threshold | A | No more than three general or red flashes in any one-second period, or flashing area below 25% of a 10° field (about 341×256 px at 1024×768) |

Caption quality basics that every guide above shares: accurate (verbatim unless reading speed forces editing), synchronised, complete (meaningful sounds and speaker changes), and placed so they do not cover key picture or on-screen text.

## Colour: order of operations

| Step | Tool | Goal | Source |
|---|---|---|---|
| 1. Technical transform | Input transform, camera LUT or colour-managed pipeline | Get log or RAW into the working space | Consensus |
| 2. Contrast | Lift/gamma/gain or curves; waveform | Set blacks, whites, midtone density | Van Hurkman, contrast chapter |
| 3. Balance | Offset, colour wheels; RGB parade, vectorscope | Remove unwanted casts | Van Hurkman |
| 4. Match | Split screen; compare to hero shot | Scene continuity | Van Hurkman, shot matching |
| 5. Secondaries | Qualifiers (HSL keys), windows/masks | Skin, sky, foliage; direct the eye | Van Hurkman, memory colours |
| 6. Look | Curves, split toning, saturation, film emulation | Meaning and mood | Consensus |
| 7. Finishing | Grain, vignette, sharpening, output transform, legalising | Texture and delivery | Consensus |

## Scopes: what to read

| Scope | Shows | Read it for |
|---|---|---|
| Waveform (luma) | Brightness by horizontal position | Black and white levels, clipping, exposure match between shots |
| RGB parade | Each channel's waveform side by side | Colour casts: neutral areas should line up across R, G, B |
| Vectorscope | Hue (angle) and saturation (distance from centre) | Skin on the skin-tone line, over-saturation, matching hue between shots |
| Histogram | Distribution of tones | Quick exposure check; less useful than waveform for matching |

SDR legal range: 8-bit video 16–235 (luma), 10-bit 64–940. YouTube converts full range to limited, so a full-range file without a correct range tag looks washed out or crushed (**documented** on the YouTube encoding page; code values **consensus**).

## Looks and meaning (examples)

| Story need | Common treatment | Risk |
|---|---|---|
| Two timelines | Different palette or contrast per timeline | Too subtle on phones; test on a small screen |
| Memory or flashback | Lower contrast, warmer or desaturated, added grain | Cliché; use only if the film needs the signpost |
| Oppression, institution | Cool, desaturated, green-cyan mids | Skin turns sickly; protect faces |
| Warmth, nostalgia | Warm highlights, soft roll-off | Orange skin |
| Danger, artifice | Saturated accent colour assigned to a character or object | Only works if the assignment is kept |

All **consensus**; see Bellantoni for colour-emotion associations.

## Titles, lower thirds and on-screen text

| Element | Default | Status |
|---|---|---|
| Typeface | One sans-serif family, two weights; serif only for a period or editorial look | Heuristic |
| Lower third | Name in the heavier weight, role below; same position and animation for every speaker; on screen 4–6 s or long enough to read twice | Heuristic |
| Placement | Inside title safe (90%) on broadcast; inside the platform's UI-safe zone on social | Documented (SMPTE ST 2046-1), platform docs above |
| Contrast | At least 4.5:1 (WCAG 1.4.3); use a shadow, plate or scrim over busy images | Documented |
| Entry and exit | On a cut or a beat; leave before the next important line or cut | Consensus |
| Spelling | Verify names and titles against a written source and get client sign-off | Consensus |
| Burned-in captions on social | Large, high-contrast, 1–2 lines, centred in the safe middle band | Heuristic; see `ve-short-form-vertical` |

## Final QC checklist (file level)

| Check | How |
|---|---|
| Format, resolution, frame rate, codec | `ffprobe -v error -show_streams FILE` |
| Colour tags | `ffprobe` fields `color_space`, `color_primaries`, `color_transfer`, `color_range` |
| Black, flash and frozen frames | ffmpeg `blackdetect` and `freezedetect` filters; scrub every edit |
| Flashing | Watch fast sequences; count flashes per second; broadcasters may require an automated photosensitive-epilepsy test |
| Loudness | `python3 ve-workflow/scripts/cut-analysis.py FILE`; read via `ve-sound-music` |
| Captions | Play the sidecar against the export; spot-check sync at start, middle and end |
| Safe areas | Overlay safe guides or platform templates on the export, not the timeline |
| Device check | Watch on a phone and a TV at least once |

## Bibliography

Primary texts:

- Alexis Van Hurkman, *Color Correction Handbook: Professional Techniques for Video and Cinema* (Peachpit, 2nd ed. 2014). Order of operations, contrast, balance, shot matching, skin and memory colours, scopes.
- Alexis Van Hurkman, *Color Correction Look Book* (Peachpit, 2014). Stylised looks as recipes.
- Patti Bellantoni, *If It's Purple, Someone's Gonna Die: The Power of Color in Visual Storytelling* (Focal Press, 2005).
- Steve Hullfish, *The Art and Technique of Digital Color Correction* (Focal Press, 2nd ed. 2012).

Standards and platform documents (all checked 2026-12):

- YouTube, *Recommended upload encoding settings*. https://support.google.com/youtube/answer/1722171
- YouTube, *Video resolution and aspect ratios*. https://support.google.com/youtube/answer/6375112
- YouTube, *Upload High Dynamic Range (HDR) videos*. https://support.google.com/youtube/answer/7126552
- YouTube, *Understand three-minute YouTube Shorts*. https://support.google.com/youtube/answer/15424877
- Spotify, *Video specs*. https://support.spotify.com/us/podcasters/article/video-specs/
- TikTok, *Auction In-Feed Ads* specifications. https://ads.tiktok.com/help/article/tiktok-auction-in-feed-ads
- Meta, *Reels ads* (Marketing API). https://developers.facebook.com/documentation/ads-commerce/marketing-api/creative/reels-ads
- Netflix, *English (USA) Timed Text Style Guide*; *Timed Text Style Guide: General Requirements*; *Subtitle Timing Guidelines*. URLs in the captions section.
- Netflix, delivery specifications v5.1. https://partnerhelp.netflixstudios.com/hc/en-us/articles/7262346654995
- BBC, *Subtitle Guidelines* (v1.2.5, March 2026). https://www.bbc.co.uk/accessibility/forproducts/guides/subtitles/
- W3C, *WCAG 2.2*. https://www.w3.org/WAI/WCAG22/quickref/
- SMPTE ST 2046-1:2009, *Safe Areas for 16:9 Television Systems*. https://pub.smpte.org/doc/st2046-1/20091123-pub/st2046-1-2009.pdf

## Numbers not verified at source this session

- Netflix picture/HDR details (codec, HDR mastering, Dolby Vision): the v5.1 spec now sits behind Netflix's JavaScript partner portal; only IMF App #2E and UHD/HD resolution were confirmed.
- TikTok organic length and file size; Instagram organic Reel length; YouTube Shorts UI zone sizes.
- ITU-R BT.1848 margins (from a search summary of the PDF).
- Lower-third duration, typeface defaults, the 9:16 middle-band rule, and everything marked **heuristic**.
