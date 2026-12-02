---
name: ve-sound-music
description: Sound as half the edit. Covers Michel Chion's audio-vision (added value, synchresis, empathetic and anempathetic sound, the acousmêtre), Walter Murch's encoded vs embodied sound, the Law of Two-and-a-Half, worldizing, Randy Thom's designing a movie for sound, dialogue editing, room tone, ADR and VO matching, J/L cuts as sound bridges, silence, sound design layers, music spotting, cutting music and cutting to music, ducking, stems, music licensing hygiene (sync and master rights, Content ID, cue sheets), and mix and loudness targets per platform (YouTube, Spotify, Apple Podcasts, TikTok, Reels, Netflix, EBU R128, ATSC A/85, cinema). Use when editing dialogue, laying room tone, choosing or cutting music, building a soundscape, fixing a bad music edit, deciding where silence goes, mixing for delivery, reading the loudness line of ve-workflow/scripts/cut-analysis.py, or checking LUFS and true peak against a platform spec.
---

# Sound and music

This skill decides what the audience hears and how loud it is: which dialogue survives, how sound carries the cut, where music enters and leaves, how dense the track gets, and what loudness the mix is delivered at. It hands picture rhythm to `ve-rhythm-pacing`, the J/L cut as a picture-grammar device to `ve-cutting-grammar`, and colour, captions and video export to `ve-color-graphics-finish`. Specs, worked tables, the full loudness table and the bibliography live in [reference.md](reference.md).

## Success function

The track works when:

- A first-time viewer understands every line that matters without rewinding or reaching for captions. Test it at a screening: ask people to repeat a key line.
- Nobody notices a sound edit. Ambience does not jump at cuts, music edits are inaudible, VO sits in the same space as the picture.
- The emotional turn of each scene lands where the sound says it does. Music and silence are placed, not wallpapered.
- The file meets the delivery spec: integrated loudness and true peak inside the target's tolerance (Netflix QC, broadcaster QC, or the platform's normalisation), measured, not guessed.
- Nothing gets muted, blocked or claimed for rights. Every cue has a licence record.

## Decision procedure

1. **Fix the delivery target before you mix.** Pick the target from the loudness table in [reference.md](reference.md#loudness-targets-per-platform). Default for web video with no spec: −14 LUFS integrated, −1 dBTP. Default for broadcast: the territory's standard (EBU R128 −23 LUFS; ATSC A/85 −24 LKFS). For Netflix: −27 LKFS dialogue-gated. If several platforms, mix once to the quietest spec with real dynamics, then make loudness-matched versions.
2. **Lay out tracks by job.** Default: DIA (production dialogue, one track per mic or character), VO, PFX (production effects worth keeping), FX (hard effects, Foley), BG (ambience, room tone), MX (score, source music). Keep each type on its own tracks so stems can be exported. Never mix VO and sync dialogue on one track.
3. **Cut dialogue for meaning first, then for sound.** Choose the take for performance (hand-off `ve-narrative-scripted`, `ve-documentary-nonfiction`), then make it clean. Edit inside pauses, breaths, or at the start of a hard consonant where the waveform gives a clean attack. Default crossfade: a few milliseconds to two frames on dialogue edits; never a hard edit mid-vowel. **Consensus** (Rose, *Audio Postproduction for Film and Video*; standard dialogue-editing practice).
4. **Lay continuous room tone under every dialogue edit.** Fill every gap, every removed word, every cut between takes with that location's tone so the floor never drops to digital silence. If no tone was recorded, build loops from the cleanest pauses. Default: one BG track running wall to wall under each scene.
5. **Decide how sound crosses each cut.** Default inside a scene: let dialogue or ambience run across picture cuts (split edits). Default between scenes: bring the next scene's sound in early, 6–24 frames ahead of picture (**heuristic**), unless the scene change should shock; then hard-cut sound and picture together, loud to quiet or quiet to loud.
6. **Choose the point of audition per scene.** Objective (we hear the room) or subjective (we hear what the character hears: muffled, ringing, one sound isolated). Shift to subjective only on story turns. (Thom, *Designing a Movie for Sound*; Chion, *Audio-Vision*.)
7. **Place silence on purpose.** Find the one or two moments per piece where removing music, or almost all sound, makes the image land. Silence works only after density; build up, then drop out. Never leave true digital silence on a sync scene: keep room tone.
8. **Spot music by function.** For each cue, write one line: what it does (sets pace, tells us how to feel, counterpoints, covers a time jump, carries a montage), where it starts, where it ends. Default: no cue under a scene that already plays. Choose empathetic music (matches the feeling) by default; choose anempathetic (indifferent to the feeling) to make horror or irony colder (Chion).
9. **Edit music on its structure.** Cut on downbeats and at phrase boundaries (usually 4 or 8 bars), hide edits under a transient or a louder sound effect, and keep key and tempo continuous. Backtime the cue so its real ending lands on the picture ending; do not fade a song out unless the genre expects it. See the music-edit table in [reference.md](reference.md#music-editing-techniques).
10. **Check density.** For each moment, count simultaneous layers. More than two or three similar sounds (three conversations, three footstep tracks) blur into one; across different kinds of sound, about five layers stay readable (Murch, *Dense Clarity – Clear Density*). Above that, remove or alternate layers.
11. **Balance around dialogue.** Dialogue is the anchor. Duck music and BG under speech (default 6–12 dB ducking, **heuristic**), let them swell in the gaps. If the music fights the voice in the 1–4 kHz presence range, EQ a notch in the music, not a boost in the voice.
12. **Measure and normalise.** Run `python3 ve-workflow/scripts/cut-analysis.py FILE` and read the loudness line (see below). Correct gain to the target; limit true peaks; re-measure. Do not chase the number with a brick-wall limiter on the whole mix.
13. **Deliver stems and paperwork.** Export the mix plus stems (DIA, MX, FX, and an M&E if foreign versions are possible), and a cue sheet listing every music cue with title, composer, publisher, timing and licence.

### Reading the loudness line of `ve-workflow/scripts/cut-analysis.py`

The tool prints: `loudness: -16.2 LUFS integrated, LRA 7.4 LU, true peak -1.3 dBTP`. It runs ffmpeg's `ebur128` filter with true-peak metering over the whole file.

| Field | What it is | Read it as |
|---|---|---|
| Integrated (LUFS) | Gated average loudness of the whole programme (ITU-R BS.1770 / EBU R128 method). | Compare to the target. Within ±1 LU of a web target is fine. Broadcast tolerance is tighter (R128: ±0.5 LU). |
| LRA (LU) | Loudness range: spread between quiet and loud passages (statistics of short-term loudness). | High LRA (above ~15 LU) on phone or web content means quiet dialogue will vanish in noisy rooms. Low LRA (below ~4 LU) on drama means it is over-compressed. Both thresholds are **heuristic**. |
| True peak (dBTP) | Highest inter-sample peak. | Must sit at or below the target's ceiling (−1 dBTP for R128, Spotify and Apple Podcasts; −2 dBTP for Netflix and A/85). Above 0 means clipping after encoding. |
| `None` | ffmpeg returned `-inf` or no audio stream. | The file has no audio, or it is silent. Check the export. |

Two traps. First, the tool measures the **full programme**; Netflix and A/85 measure **dialogue-gated** or the anchor element. A drama with loud music can read −24 LUFS full-programme and still have dialogue sitting near −27. Use a dialogue-gated meter for those deliveries. Second, platforms that normalise (YouTube, Spotify) turn loud masters down; a mix at −9 LUFS will play at the same level as one at −14 but with less dynamics. Louder is not better on a normalising platform.

## Principles

1. **Sound adds value the audience credits to the image** (Chion, *Audio-Vision*, ch. 1). Viewers believe the picture "shows" what the sound tells them. Use sound to sell an impact, a distance, a size the picture cannot show. Break it when you want the audience to notice the mismatch.
2. **Synchresis: any sound in sync with an action fuses with it** (Chion, *Audio-Vision*). You can replace a real sound with a stranger one if the sync is exact. Break sync deliberately only to signal subjectivity or memory.
3. **Empathetic vs anempathetic** (Chion, *Audio-Vision*). Music that shares the scene's emotion amplifies it. Music that carries on indifferently (a radio playing a pop song during violence) makes the horror colder. Choose anempathetic when the scene is already strong and sentiment would cheapen it.
4. **The acousmêtre: a voice whose source we do not see gains power** (Chion, *The Voice in Cinema*). Hold off showing the speaker when the voice should feel omniscient or threatening. Reveal the source to deflate it.
5. **Dialogue is encoded, music is embodied; effects sit between** (Murch, *Dense Clarity – Clear Density*). Two encoded sounds compete for the same mental channel; dialogue over lyrics is the classic clash. Use instrumental music under speech; let lyrics play only in gaps.
6. **The Law of Two-and-a-Half** (Murch, same essay). The ear tracks about two similar sounds at once; a third merges them into a group. Spread layers across the encoded–embodied spectrum to reach about five readable layers. Break it when you want chaos to read as chaos, but only briefly.
7. **Worldize music and effects that live in the scene** (Murch, in his *Transom* reader comments, 2005; practice on *American Graffiti* is widely documented). Play a clean recording through a speaker in a real space and re-record it so it carries the scene's acoustics. Use it for source music, PA, radio, phone. Skip it for score.
8. **Design the film for sound before the mix** (Thom, *Designing a Movie for Sound*). Leave space: pauses, characters who listen, shots that invite subjective sound. If an editor fills every gap with dialogue and music, the sound team has nowhere to work. Cut picture with sound in mind.
9. **Let characters listen** (Thom). A shot of someone hearing something gives the audience a reason to listen. Add the reaction shot; then the sound carries meaning.
10. **Listening modes** (Chion, *Audio-Vision*; Sonnenschein, *Sound Design*). Causal (what made it), semantic (what it means), reduced (its texture). Design key sounds so the causal read is clear first; save ambiguous sounds for mystery and horror.
11. **Silence is a sound** (Sonnenschein, *Sound Design*; consensus). Silence only reads after sound. Build density, then drop it at the turn. Overuse kills it.
12. **Room tone is continuity** (Rose, *Audio Postproduction for Film and Video*; consensus). Viewers forgive a jump in picture before a jump in ambience. Every dropout or tone change reads as an edit.
13. **Music edits obey music, not picture** (consensus among music editors). Cut on the beat and the phrase. If the picture cut and the music cut disagree, move the picture cut (hand-off `ve-rhythm-pacing`).
14. **Mix to a measured target, not a feeling** (EBU R128; ATSC A/85; Netflix sound mix spec). Normalising platforms penalise loud masters by turning them down; broadcasters reject out-of-tolerance files.

## Taste: top tier vs competent

Top-tier editors and mixers:

- Cut sound first in emotional scenes. They find the sound that carries the turn (a breath, a door, the absence of the score) and cut picture to it.
- Pre-lap the next scene's sound to pull the audience forward, and leave the previous scene's tail a beat longer when the moment needs to sink in.
- Use fewer music cues, placed late and dropped early. They let a scene play dry so the cue that follows means something.
- Pick one signature sound per film or section and vary it, rather than many unrelated effects.
- Treat the dialogue track as a performance: they remove stammers and breaths only when they hurt, and they keep breaths that carry emotion.
- Deliver within spec without crushing dynamics. Quiet scenes stay quiet; loud ones are loud by contrast, not by limiting.

Competent editors get clean dialogue, sensible music, and a legal mix. They miss the counterpoint: sound that tells you something the picture does not.

**Amateur tells**

- Music wall to wall, starting in the first second and never stopping.
- Ambience drops or changes at every picture cut. Digital silence between lines.
- Music edit mid-phrase or off the beat, audible as a hiccup; or a song faded out under the end card instead of ending.
- Lyrics under talking. Score louder than the voice.
- Stock whooshes and risers on every cut and title.
- VO recorded in a different room from sync dialogue, with no tone or reverb matched.
- Peaks clipping; interview subjects at different levels; a music bed that leaps in level when the voice stops.
- Mix mastered as loud as possible for a platform that normalises, so it sounds flat and small next to others.

## Diagnostic checklist

1. Can a first-time viewer repeat each key line?
2. Does room tone run continuously under every dialogue scene, with no dropouts at edits?
3. Does every music cue have a written function, start and end?
4. Is there any stretch where music runs under dialogue with sung lyrics?
5. Are all music edits on beat and on phrase, with no audible jump in key, tempo or reverb tail?
6. Does each cue end on a musical ending, not a fade, unless the fade is a choice?
7. At the densest moment, are there more than about five distinct layers, or more than two similar ones?
8. Does sound cross scene cuts deliberately (pre-lap, tail, or a hard cut chosen for shock)?
9. Is there at least one placed silence or drop-out, and does it come after density?
10. Do VO and sync dialogue sound like they belong to the same film?
11. Does integrated loudness sit within the target's tolerance, measured by the right method (full programme or dialogue-gated)?
12. Is true peak at or below the target ceiling?
13. Is LRA suited to where it will be watched (phone, TV, cinema)?
14. Is there a licence record and cue sheet entry for every cue, and does any cue risk a Content ID block?
15. Are stems exported and labelled so a later version or foreign dub is possible?

## Study list

- *The Conversation* (Coppola, 1974; sound and picture editing by Walter Murch). The opening surveillance recording in Union Square, and how one replayed line changes meaning through emphasis.
- *Apocalypse Now* (Coppola, 1979; Murch). The opening: helicopter rotors become a ceiling fan; sound carries a dissolve between worlds.
- *M* (Lang, 1931). The whistled tune that identifies the killer before we see him: sound as character, an early acousmêtre.
- *Reservoir Dogs* (Tarantino, 1992). The ear scene: a cheerful radio song plays through violence. Textbook anempathetic sound.
- *Saving Private Ryan* (Spielberg, 1998; sound design Gary Rydstrom). Omaha Beach: the shift into muffled, subjective hearing after a blast.
- *No Country for Old Men* (Coen brothers, 2007). Near-absence of score; tension carried by wind, footsteps, and room tone.
- *Sound of Metal* (Marder, 2019; sound by Nicolas Becker and others). Point of audition switching between the world and Ruben's hearing.
- *A Quiet Place* (Krasinski, 2018). Silence as the premise; the deaf daughter's subjective sound.
- *The Zone of Interest* (Glazer, 2023; sound by Johnnie Burn). Off-screen sound carrying the horror the picture withholds.
- *Baby Driver* (Wright, 2017; editors Paul Machliss and Jonathan Amos). Action and cutting locked to the songs.
- *Jaws* (Spielberg, 1975; John Williams). A two-note motif standing in for an unseen threat.

## Hand-offs

- `ve-rhythm-pacing` for cutting picture to music, beat grids, and pacing curves; also the rest of `ve-workflow/scripts/cut-analysis.py`.
- `ve-cutting-grammar` for J and L cuts, smash cuts and cross-cutting as picture grammar.
- `ve-story-in-the-edit` for the radio edit (building the story from audio first).
- `ve-color-graphics-finish` for captions, subtitles, picture export and the final delivery package.
- `ve-edit-review` to turn sound problems into timecoded notes.
- Genre-specific music practice: `ve-music-video`, `ve-trailers-promos`, `ve-youtube-longform`, `ve-short-form-vertical`, `ve-wedding-event`, `ve-memorial-tribute`.
- `ve-workflow` for where sound sits in the stage map.
