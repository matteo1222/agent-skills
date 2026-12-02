---
name: ve-master-editors
description: Landmark cuts and master film editors as working methods to steal, not looks to copy. Covers Eisenstein and Soviet montage, Godard and Cécile Decugis's jump cuts in Breathless, Dede Allen, Sam O'Steen, Anne V. Coates, Hitchcock and George Tomasini, Kurosawa, Ozu, Tarkovsky, Walter Murch, Thelma Schoonmaker, Wong Kar-wai and William Chang, Ralph Rosenblum, Margaret Sixel, Paul Machliss, Kirk Baxter and Angus Wall, Joe Walker, Tom Cross, Lee Smith, Eddie Hamilton and others, each with verified credits, the scene to study, and the method behind it. Use when a scene needs a model to beat, the user asks how a famous sequence was cut or wants a style reference, when choosing references at the brief stage, or when an edit problem (pace, structure, performance, action clarity, music sync) needs a proven approach.
---

# Master editors

This skill maps an editing problem to a master who solved it and gives the method in a form the agent can apply. It owns case studies: who cut what, the scene to study, and the transferable method. It does not re-teach the underlying craft; it names the skill that does. Every credit here was checked; where a detail is reported rather than documented, the per-editor case study in [reference.md](reference.md) says so. Full case studies and sources are there.

## Success function

A study works when the agent leaves with a method it can apply to the current cut, not an imitation of surface style. Measure: after applying the method, the scene's problem (named in the brief or a review note) is gone at the next screening (`ve-edit-review`). A reference that only changes the look of the cut has failed.

## Decision procedure

1. **Name the problem in one line.** Use the review note or brief, e.g. "action is unreadable at speed", "dialogue scene is flat", "three storylines won't converge". Default: take the highest-severity open note from `edit-bible.md`.
2. **Pick the master by problem, not fame.** Use the table below. Default: the closest match in genre and scale.
3. **Watch the reference scene in full, at speed, twice.** First for feeling, second for mechanics: count cuts, note what each shot adds, note sound. Run `ve-workflow/scripts/cut-analysis.py` on a legally obtained clip if you need numbers.
4. **Extract the method as a rule.** Write it as an instruction you could apply to any footage ("hold the wide until the decision, then cut close"), plus the condition that made it work.
5. **Check the transfer.** Ask whether your material has the condition the method needs (Fury Road's speed relies on centre framing; Baby Driver's sync relies on music decided before the shoot). If not, choose another method.
6. **Apply, then screen.** Cut one version with the method. Compare with the current cut cold (`ve-edit-review`).
7. **Credit honestly.** When explaining a choice to a user, name the editor and film. Never invent a credit, timestamp or quote; say "reported" when the source is secondhand.

## Problem → master

| Problem | Master and work | Method to steal |
|---|---|---|
| Juxtaposition must create meaning or idea | Eisenstein, *Battleship Potemkin* (1925) | Collide shots by graphic, rhythmic and tonal conflict; montage as argument |
| Need energy from rough or limited coverage | Godard, ed. Cécile Decugis, *Breathless* (1960) | Commit to jump cuts as a style, not a patch |
| Scene needs urgency and overlap | Dede Allen, *Bonnie and Clyde* (1967), *Dog Day Afternoon* (1975) | Pre-lap sound; cut on the energy of the scene, not the line |
| Transition between worlds or time | Sam O'Steen, *The Graduate* (1967); Anne V. Coates, *Lawrence of Arabia* (1962); Ray Lovejoy, *2001* (1968) | The match cut: carry motion, shape or gesture across a jump in space or time |
| Violence or shock with little shown | Hitchcock and George Tomasini, *Psycho* (1960) shower scene | Many short angles imply what is never shown |
| Suspense | Hitchcock, *Hitchcock/Truffaut* | Tell the audience about the bomb; then make them wait |
| Calm, contemplative rhythm | Ozu, ed. Yoshiyasu Hamamura, *Tokyo Story* (1953); Tarkovsky, *Mirror* (1975) | Pillow shots between scenes; rhythm from time-pressure inside the shot, not cut frequency |
| Mood over plot | Wong Kar-wai and William Chang, *In the Mood for Love* (2000) | Repetition with variation: the same walk, music and slow motion recur, changed each time |
| Story not working at all | Ralph Rosenblum, *Annie Hall* (1977); Murch, *The Conversation* (1974) | Find the spine in the footage; restructure around what was shot |
| Sound and picture as one design | Walter Murch | Cut with sound off, then add it; pre-lap and post-lap to reveal or delay |
| Improvised performance, many takes | Thelma Schoonmaker with Scorsese | Choose performance moments across takes; let style escalate with the character's state (*Goodfellas* final day) |
| Fast action must stay readable | Margaret Sixel, *Mad Max: Fury Road* (2015) | Centre the point of interest in every shot, so cuts can be very fast without the eye hunting |
| Cutting must lock to music | Paul Machliss, *Baby Driver* (2017); Tom Cross, *Whiplash* (2014) | Plan picture to the track; cut on the musical event, not near it |
| Dialogue-heavy scene must move | Kirk Baxter and Angus Wall with Fincher | Line-by-line selects across takes; enter late, exit early; compress "shoe leather" |
| The cut not made | Joe Walker, *Hunger* (2008) | A roughly 17-minute unbroken take: hold when the performance is the event |
| Several timelines must peak together | Lee Smith, *Dunkirk* (2017); Jennifer Lame, *Oppenheimer* (2023) | Intercut lines with different time scales; converge them at the climax |
| Big action tentpole under deadline | Eddie Hamilton, *Mission: Impossible* films, *Top Gun: Maverick* | Cut during the shoot; screen early; trim until the audience's note disappears |
| Withhold the threat | Verna Fields, *Jaws* (1975) | Imply the shark through POV, music and reaction; show it late |
| Battle chaos with orientation | Kurosawa, *Seven Samurai* (1954) | Multiple cameras, cut on movement, wipes as punctuation |

## Principles

1. **Steal methods, not looks.** A copied surface (speed ramps, jump cuts, colour) without the condition that justified it reads as pastiche. **Consensus** (Hullfish, *Art of the Cut*, across interviews). Break: deliberate homage, labelled as such to the client.
2. **Every famous style had a reason in the material.** *Breathless*'s jump cuts answered a film that was too long; *Fury Road*'s pace depends on centre-framed photography (Miller and John Seale); *Hunger*'s held take depends on two actors sustaining a scene (Walker). **Documented** per case in reference. Break: none; find your reason first.
3. **Masters cut for performance.** Schoonmaker builds from Scorsese's improvisation; Baxter compares every reading of a line (Art of the Cut). **Documented.** Break: when performance confuses story logic.
4. **Sound is half the cut.** Allen's pre-laps, Murch's sound montage, Machliss's on-set sync all decide picture through sound. **Documented.** Break: silent-viewing platforms; then text carries the job (`ve-short-form-vertical`).
5. **Restructure before you polish.** Rosenblum, Murch and the *Star Wars* re-edit saved films by reordering, not trimming. **Documented** (`ve-story-in-the-edit`). Break: when structure is locked by contract.
6. **Rhythm is felt, not counted.** Tarkovsky: rhythm comes from the time-pressure inside shots (*Sculpting in Time*). Eisenstein: shot length is one of several montage methods (*Film Form*, "Methods of Montage"). **Documented.** Break: music video and trailers, where the count is the form (`ve-rhythm-pacing`).
7. **Screen and listen.** Murch and Hamilton treat audience screenings as diagnostic instruments (`ve-edit-review`). **Documented.** Break: personal and memorial work, where the family, not a test audience, judges.

## Taste: top tier vs competent

| Competent | Top tier |
|---|---|
| Names a famous film as a reference | Names the scene, the editor, and the method, and says why it fits this footage |
| Copies the rhythm of a reference | Copies the reasoning: what the cut withholds, reveals or matches |
| Studies only recent hits | Draws on silent montage, classical Hollywood, world cinema and current tentpoles |
| Uses a master as authority to win an argument | Uses a master as a test: cuts a version and screens it |

**Amateur tells**

- "Make it like *Fury Road*" applied to footage shot off-centre; the cut becomes unreadable.
- Jump cuts everywhere because *Breathless* used them, without a committed rhythm.
- Match cuts that match shape but not meaning.
- Long takes kept because they were hard to shoot, not because the performance holds.
- Citing a film or editor credit from memory that turns out wrong.

## Diagnostic checklist

1. Is the problem named in one line before choosing a reference?
2. Is the reference scene specific (film, editor, scene)?
3. Was the credit checked against a source in reference.md or a primary source?
4. Was the scene watched in full, at speed, twice?
5. Is the method written as a rule with its condition?
6. Does the current footage meet that condition?
7. Was a version cut with the method and screened against the current cut?
8. Does the result solve the named problem rather than only change the look?
9. If explained to a user, are credits accurate and any secondhand detail marked "reported"?
10. Is any copied effect justified by this piece's story or platform?

## Study list

| Film (editor) | Watch for |
|---|---|
| *Battleship Potemkin* (1925, Eisenstein) | Odessa Steps: rhythm and graphic collision; time expanded by overlapping action |
| *Breathless* (1960, Cécile Decugis) | Car scene: jump cuts on Patricia while Michel talks about her |
| *Psycho* (1960, George Tomasini) | Shower scene: 78 setups and 52 cuts implying violence (BFI) |
| *Lawrence of Arabia* (1962, Anne V. Coates) | The match blown out, cut to desert sunrise |
| *The Graduate* (1967, Sam O'Steen) | Benjamin leaps onto the pool raft and lands in bed with Mrs Robinson |
| *Bonnie and Clyde* (1967, Dede Allen) | The final ambush |
| *2001: A Space Odyssey* (1968, Ray Lovejoy) | Bone to orbiting satellite |
| *Tokyo Story* (1953, Yoshiyasu Hamamura) | Pillow shots; 360° staging of conversations |
| *The Conversation* (1974, Murch supervising, Richard Chew) | The replayed tape changing meaning |
| *Goodfellas* (1990, Thelma Schoonmaker) | Henry's last day before arrest: jump cuts quickening with paranoia |
| *In the Mood for Love* (2000, William Chang) | Repeated slow-motion passages on the same music |
| *Mad Max: Fury Road* (2015, Margaret Sixel) | Any chase: count cuts, watch where the eye lands |
| *Whiplash* (2014, Tom Cross) | Final "Caravan" performance |
| *Dunkirk* (2017, Lee Smith) | The convergence of mole, sea and air |
| *Baby Driver* (2017, Paul Machliss, Jonathan Amos) | The opening chase locked to the song |

## Hand-offs

- `ve-taste-foundations`: Rule of Six, Kuleshov, invisible versus expressive cutting.
- `ve-cutting-grammar`: match cuts, jump cuts, cross-cutting, Soviet montage mechanics.
- `ve-rhythm-pacing`: measuring and building the rhythm a master scene suggests.
- `ve-story-in-the-edit`: restructuring methods from Rosenblum, Murch and others.
- `ve-sound-music`: pre-laps, sound montage, cutting to music.
- `ve-edit-review`: screening the version cut with a master's method.
- Genre skills for genre-specific references: `ve-narrative-scripted`, `ve-documentary-nonfiction`, `ve-trailers-promos`, `ve-music-video`, `ve-highlights-montage`.
- `ve-workflow`: record chosen references in the brief.
