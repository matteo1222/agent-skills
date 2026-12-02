# Sound and music: reference

Companion to [SKILL.md](SKILL.md). Specs, tables and the bibliography. Platform numbers were checked in December 2026; each row gives its URL. Labels: **documented** (the source says it), **consensus** (several top practitioners say it), **heuristic** (common practice, weakly evidenced).

## Loudness targets per platform

Units: LUFS and LKFS are the same scale (ITU-R BS.1770). LU is a difference on that scale. dBTP is true peak.

| Destination | Integrated target | Tolerance | True peak max | Measured how | Status | Source (checked 2026-12) |
|---|---|---|---|---|---|---|
| YouTube | −14 LUFS playback reference; loud uploads are turned down | n/a (normalisation, not QC) | Not published | Full programme | **Heuristic.** YouTube publishes no figure. The number comes from practitioner measurement (Ian Shepherd, Production Advice), who reports YouTube moved to −14 LUFS in 2019. | https://productionadvice.co.uk/youtube-loudness/ ; YouTube's upload spec gives codecs only: https://support.google.com/youtube/answer/1722171 |
| Spotify (music and audio playback) | −14 LUFS normalised at playback ("Normal"). Listener options: Loud −11, Quiet −19 | n/a | −1 dBTP; −2 dBTP if the master is louder than −14 LUFS | ITU-R BS.1770, full programme | **Documented.** Normalisation off on web player and some third-party devices. | https://support.spotify.com/artists/article/loudness-normalization/ |
| Spotify video podcasts | No loudness figure published | n/a | n/a | n/a | **Documented absence.** Spec page gives AAC-LC (or PCM/FLAC) ≥128 kbps stereo; mono is upmixed, 5.1 is downmixed. Use −14 LUFS / −1 dBTP as heuristic. | https://support.spotify.com/us/podcasters/article/video-specs/ |
| Spotify podcast ads | −16 LUFS | ±1.5 LU | −2 dBTP | Integrated | **Documented** (ads only, via search summary of Spotify's ad specs). | https://ads.spotify.com/en-US/guide-to-creating-audio-ads/podcast-ads-minimum-requirements/ |
| Apple Podcasts | −16 LKFS | ±1 dB | −1 dBFS true peak | ITU-R BS.1770-5 | **Documented.** Apply loudness before encoding. | https://podcasters.apple.com/support/893-audio-requirements |
| TikTok | No published target | n/a | n/a | n/a | **Heuristic.** Third-party guides say −14 LUFS / −1 dBTP; others say −10 to −12. TikTok's help centre gives none. Mix to −14 LUFS / −1 dBTP and check the phone speaker. | No official URL found |
| Instagram / Facebook Reels | No published target | n/a | n/a | n/a | **Heuristic.** Same as TikTok. | No official URL found |
| Netflix | −27 LKFS dialogue-gated | ±2 LU | −2 dBTP (Netflix advises limiters at −2.3 or lower on beds and objects) | ITU-R BS.1770-1 with dialogue gating (Dolby Dialogue Intelligence), whole programme. 2.0 downmixes must also meet it. QC flags at ±3. | **Documented** (Sound Mix Specifications & Best Practices v1.5; page now redirects to Netflix's studio partner portal). | https://partnerhelp.netflixstudios.com/hc/en-us/articles/360001794307-Netflix-Sound-Mix-Specifications-Best-Practices-v1-5 |
| EBU R128 (European broadcast) | −23 LUFS | ±0.5 LU; ±1 LU for live | −1 dBTP | Full programme, BS.1770 gating. LRA reported, no maximum set. | **Documented.** Current edition R 128-2023 (v5). Tolerance tightened to ±0.5 LU in 2014 (v3). | https://tech.ebu.ch/docs/r/r128.pdf ; https://en.wikipedia.org/wiki/EBU_R_128 |
| EBU R128 s2 (broadcaster streaming) | Stream programmes at −23 LUFS with loudness metadata; any lift (e.g. −18) is applied downstream | | | | **Documented** (via search summary of the supplement). | https://tech.ebu.ch/publications/r128s2 |
| ATSC A/85 (US broadcast) | −24 LKFS | ±2 dB | −2 dBTP | Anchor element (normally dialogue) for long-form; full programme where the anchor cannot be isolated. | **Documented** for the 2013 edition via the ITU table. ATSC published A/85:2026-07 (8 July 2026); its values were not checked (PDF blocked). | ITU-R BS.2434 (2018) table: https://www.itu.int/dms_pub/itu-r/opb/rep/R-REP-BS.2434-2018-PDF-E.pdf ; https://www.atsc.org/atsc-documents/a85-techniques-for-establishing-and-maintaining-audio-loudness-for-digital-television/ |
| Cinema features | No LUFS target. Mixed on a calibrated stage at the 85 dB SPL reference. | | | Reference monitoring level, not a programme target | **Documented** history; feature loudness is set by the mixer's ear at reference. | https://files.isdcf.com/papers/ISDCF-Doc11-MovieLoudnessMeasurement20160315.pdf |
| Cinema trailers | ≤85 dB Leq(m) (TASA limit, lowered to 85 in 1997) | | | Leq(m), Dolby 737 or equivalent | **Documented** (ISDCF Doc 11, via search summary). Cinema commercials at 82 Leq(m) is **unverified**. | same ISDCF URL |

### Default when no spec is given

| Context | Target | True peak |
|---|---|---|
| Web, social, YouTube, client review files | −14 LUFS | −1 dBTP |
| Podcast (audio or video) | −16 LUFS | −1 dBTP |
| Broadcast, Europe and most of the world | −23 LUFS (R128) | −1 dBTP |
| Broadcast, North America | −24 LKFS (A/85) | −2 dBTP |
| Streaming drama with a spec sheet | Follow the sheet. Netflix: −27 dialogue-gated | −2 dBTP |
| Event playback (venue, funeral, wedding) | −16 to −20 LUFS, then set the room by ear (**heuristic**) | −1 dBTP |

### Fixing loudness with ffmpeg

Two-pass `loudnorm` (EBU R128 method):

```
# pass 1: measure
ffmpeg -i in.mov -af loudnorm=I=-14:TP=-1:LRA=11:print_format=json -f null -
# pass 2: apply, feeding measured_I, measured_TP, measured_LRA, measured_thresh, offset from pass 1
ffmpeg -i in.mov -af loudnorm=I=-14:TP=-1:LRA=11:measured_I=..:measured_TP=..:measured_LRA=..:measured_thresh=..:offset=..:linear=true -c:v copy out.mov
```

Prefer fixing the mix (gain on stems, a gentle limiter) over normalising a finished stereo file. `loudnorm` falls back to dynamic mode if `linear` cannot hit the target without exceeding the peak; that compresses the mix. Re-run `ve-workflow/scripts/cut-analysis.py` afterwards.

## Reading `ve-workflow/scripts/cut-analysis.py` loudness output: worked cases

| Reading | Destination | Diagnosis | Fix |
|---|---|---|---|
| −9.8 LUFS, LRA 3.1, TP +0.4 | YouTube | Over-limited; clipping after encode; will be turned down ~4 LU and sound flat. | Back off the limiter; aim −14 / −1 dBTP; restore dynamics. |
| −21.5 LUFS, LRA 18, TP −6 | Instagram Reels | Too quiet and too wide for a phone. Dialogue will be lost. | Compress dialogue, raise to about −14; narrow LRA to under ~10 (**heuristic**). |
| −23.2 LUFS, LRA 9, TP −1.4 | EBU broadcast | Within ±0.5 LU and under −1 dBTP. Pass. | None. |
| −24.0 LUFS, TP −2.6 | Netflix | Full-programme number is not the spec. Dialogue may be −27 or −30. | Measure dialogue-gated; adjust dialogue, not master gain. |
| −16.3 LUFS, TP −0.6 | Apple Podcasts | Loudness in tolerance; peak over −1. | True-peak limit at −1.5 and re-measure. |
| `None` LUFS | any | No audio stream or silent export. | Check export settings and track routing. |

## Murch's spectrum and layer budget

From *Dense Clarity – Clear Density* (Transom, 2005).

| Spectrum position | Examples | Behaviour |
|---|---|---|
| Encoded (violet) | Dialogue, VO | Needs decoding; two at once compete. |
| Middle (yellow–green) | Footsteps, door slams, Foley, hard effects | Partly encoded (we read cause), partly felt. |
| Embodied (red) | Music, tonal drones, wind | Felt directly; layers well with other embodied sounds if harmonic. |

| Rule | Limit | Use |
|---|---|---|
| Similar sounds | About 2.5 before they fuse into "a group" | Two sets of footsteps read as two people; three read as a crowd. |
| Sounds spread across the spectrum | About 5 layers | Dialogue + Foley + FX + BG + music is the practical ceiling. |
| Over budget | Six or more layers become noise (Murch's *Apocalypse Now* experience) | Alternate layers in time ("shell game"): drop music for a beat while an effect plays. |

## Dialogue editing techniques

| Problem | Technique | Status |
|---|---|---|
| Edit between takes is audible | Cut in a pause or breath, or at a plosive/hard consonant onset; short crossfade; match room tone under the join. | Consensus (Rose) |
| Background changes between angles | Lay one continuous room tone under the scene; fill each take's gaps with it; crossfade BG over picture cuts. | Consensus |
| Missing word | Steal it from another take or another scene by the same actor in the same mic; match EQ and reverb. | Consensus |
| Noise (hum, HVAC, wind) | Spectral repair or noise reduction in moderation; leave some floor, never gate to silence. | Consensus |
| ADR or VO sounds "in a booth" | Match mic, EQ and room reverb to production; worldize if needed. | Consensus (Murch on worldizing) |
| Mixed-level interviewees | Clip-gain each to the same perceived level before compression. | Consensus |
| Overlapping dialogue in a fight scene | Keep both, prioritise the line that turns the scene; lower the other. | Heuristic |

## Music editing techniques

| Task | Technique |
|---|---|
| Shorten a cue | Remove whole bars or phrases (4 or 8 bars). Cut on the downbeat. Crossfade 10–50 ms (**heuristic**). |
| Make the end land on picture | Backtime: align the cue's real ending to the picture end, then find the in-point; edit the middle if needed. |
| Hide an edit | Put it under a transient (drum hit, cymbal), a loud sound effect, or a dialogue line. Match reverb tail: carry the tail of the earlier section under the later one. |
| Start a cue | Enter on a cut, a camera move, or under a sound effect, so the start is motivated. Or pre-lap it under the end of the previous scene. |
| End a cue | End on a cadence, a stinger, or cut to silence on a picture cut. Fade only when the scene dissolves. |
| Change tempo slightly | Time-stretch under 3–4% to stay inaudible on most material (**heuristic**). |
| Picture and beat disagree | Move picture cuts to the beat or deliberately off it; do not slip the music. Hand off to `ve-rhythm-pacing`. |
| Lyrics under speech | Swap to the instrumental or stems; bring vocals back in gaps. |

## Sound transitions

| Device | Effect | When |
|---|---|---|
| Pre-lap (J cut) | Pulls us into the next scene; creates anticipation. | Default between scenes in drama and docs. |
| Tail-over (L cut) | Lets a moment linger; reaction over a line. | After an emotional line. |
| Sound bridge (matching sound) | Links scenes by a shared or similar sound (rotors to ceiling fan). | Time or place jumps, dream to waking. |
| Hard sound cut | Shock, comedy, smash cut. | Scene change should jolt. |
| Drop-out | Everything falls away but one sound. | Subjective moment, revelation. |
| Swell then cut | Music builds, cut to silence. | Trailers, act breaks. |

## Licensing hygiene

| Item | What to do | Status |
|---|---|---|
| Two rights in a commercial recording | Clear the composition (sync licence, from the publisher) and the recording (master use licence, from the label). Covers or re-recordings still need the sync. | Consensus (industry standard practice) |
| Production (library) music | Keep the licence, track ID and licence scope (media, territory, term) with the project. | Consensus |
| Platform audio libraries | Keep the library name and track ID; licences can differ by platform. | Consensus |
| YouTube Shorts over 1 minute | A Short longer than one minute with an active Content ID claim of any type is blocked globally until resolved. Shorts up to 1 minute are not. | **Documented**, https://support.google.com/youtube/answer/15424877 (checked 2026-12) |
| Cue sheet | List cue title, composer, publisher, PRO, usage type (background, featured, theme), and timing in and out. Deliver with the master. | Consensus |
| Temp music | Mark temp cues in the timeline and the edit bible. Never ship a temp. | Consensus |
| Stems | Export DIA / MX / FX / BG stems and an M&E (music and effects, no dialogue) for international versions. | Consensus |

## Chion's vocabulary (quick reference)

| Term | Meaning | Editing use |
|---|---|---|
| Added value | Sound changes what we think we see. | Sell impacts, size, distance. |
| Synchresis | Synchronous sound and image fuse. | Replace weak production sounds with designed ones. |
| Empathetic / anempathetic | Music shares or ignores the scene's feeling. | Choose deliberately per cue. |
| Acousmêtre | A voice heard but not yet seen. | Delay the reveal of a voice's source. |
| On / off / offscreen | Source visible, outside frame, or non-diegetic. | Use offscreen sound to widen the world beyond the frame. |
| Point of audition | Whose ears we hear through. | Subjective sound on story turns. |
| Rendering vs reproduction | Film sound renders the feeling of an event rather than reproducing its real sound. | Do not use "realistic" recordings when they feel weaker. |
| Listening modes | Causal, semantic, reduced. | Decide which mode each key sound targets. |

## Bibliography

Primary texts:

- Michel Chion, *Audio-Vision: Sound on Screen*, trans. Claudia Gorbman (Columbia University Press, 1994; 2nd ed. 2019). Added value, synchresis, empathetic/anempathetic sound, listening modes, point of audition.
- Michel Chion, *The Voice in Cinema* (Columbia University Press, 1999). The acousmêtre.
- Walter Murch, "Womb Tone" and "Dense Clarity – Clear Density", *Transom*, 2005. https://transom.org/2005/walter-murch/ (checked 2026-12). Encoded vs embodied, the Law of Two-and-a-Half, five-layer limit; worldizing in his reader comments.
- Walter Murch, *In the Blink of an Eye* (Silman-James, 2nd ed. 2001). Editing philosophy; see `ve-taste-foundations`.
- Randy Thom, "Designing a Movie for Sound" (1999). http://filmsound.org/articles/designing_for_sound.htm (checked 2026-12).
- David Sonnenschein, *Sound Design: The Expressive Power of Music, Voice, and Sound Effects in Cinema* (Michael Wiese Productions, 2001).
- Jay Rose, *Audio Postproduction for Film and Video* (Focal Press, 2nd ed. 2008).
- Michael Ondaatje, *The Conversations: Walter Murch and the Art of Editing Film* (Knopf, 2002). Murch on sound and picture.

Standards and platform documents (all checked 2026-12):

- EBU R 128-2023 (v5), *Loudness normalisation and permitted maximum level of audio signals*. https://tech.ebu.ch/docs/r/r128.pdf
- EBU R 128 s2, *Loudness in streaming*. https://tech.ebu.ch/publications/r128s2
- ATSC A/85, *Techniques for Establishing and Maintaining Audio Loudness for Digital Television* (current edition A/85:2026-07). https://www.atsc.org/atsc-documents/a85-techniques-for-establishing-and-maintaining-audio-loudness-for-digital-television/
- ITU-R BS.2434 (2018), regional loudness recommendations table. https://www.itu.int/dms_pub/itu-r/opb/rep/R-REP-BS.2434-2018-PDF-E.pdf
- Netflix, *Sound Mix Specifications & Best Practices v1.5*. https://partnerhelp.netflixstudios.com/hc/en-us/articles/360001794307-Netflix-Sound-Mix-Specifications-Best-Practices-v1-5
- Spotify, *Loudness normalization*. https://support.spotify.com/artists/article/loudness-normalization/
- Spotify, *Video specs* (podcasts). https://support.spotify.com/us/podcasters/article/video-specs/
- Apple, *Audio requirements* (Apple Podcasts). https://podcasters.apple.com/support/893-audio-requirements
- YouTube, *Recommended upload encoding settings*. https://support.google.com/youtube/answer/1722171
- YouTube, *Understand three-minute YouTube Shorts*. https://support.google.com/youtube/answer/15424877
- ISDCF Doc 11, *Movie Loudness Measurement* (2016). https://files.isdcf.com/papers/ISDCF-Doc11-MovieLoudnessMeasurement20160315.pdf

Practitioner sources:

- Ian Shepherd, Production Advice, "YouTube loudness". https://productionadvice.co.uk/youtube-loudness/ (checked 2026-12).

## Numbers not verified at source this session

- YouTube's −14 LUFS reference: practitioner measurement only.
- TikTok and Reels loudness: no official figure exists that could be found.
- ATSC A/85:2026-07 values: the 2026 PDF was blocked; −24 LKFS ±2 / −2 dBTP is from the 2013 edition as tabulated by ITU-R BS.2434.
- Cinema commercials at 82 Leq(m).
- EBU R128 s2 and Spotify podcast-ad figures were read from search summaries of the official pages, not the full documents.
- All crossfade lengths, ducking depths, pre-lap lengths, LRA thresholds and time-stretch limits marked **heuristic**.
