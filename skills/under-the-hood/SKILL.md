---
name: under-the-hood
description: Build an interactive explainer page (animated SVG figures plus an open-answer quiz) that teaches how something works under the hood. Use when asked for an interactive or visual explainer, a teaching artifact with a quiz, or to compare two technologies, designs, or approaches by mechanism.
---

Teach one topic as a single self-contained HTML page in the style of PlanetScale's "Go vs Rust: What happens under the hood": a plain-spoken article that walks one **running example** down through the machinery, with an animated **twin-panel** figure beside each claim, closed by a quiz the reader answers in their own words. The page is the lesson; the quiz is the proof.

Three files carry the reference. Read each in full at the step that names it:

- [`VOICE.md`](VOICE.md): how the prose is written.
- [`MOTION.md`](MOTION.md): how the figures look and move.
- [`QUIZ.md`](QUIZ.md): how questions are written and graded.

[`template.html`](template.html) is the working starter: tokens, layout, figure driver, quiz component. Copy it and replace the content.

If a sibling file is missing (the skill was installed as a lone SKILL.md), fetch it from `https://raw.githubusercontent.com/matteo1222/agent-skills/main/skills/under-the-hood/<file>`.

## 1. Find the spine

Write down, before any prose:

- **The question** the reader is really asking, as they would ask it ("why is the Rust rewrite so much faster?").
- **The contrast**: two things compared on the same input (two languages, two databases, two algorithms, before vs after). A single topic still gets a contrast: the naive way vs the real way.
- **The running example**: one tiny concrete input every section reuses (`user.age + 1`, one `User` struct). Small enough to fit on one line of code.
- **The through-line**: one sentence the whole page proves, shaped as a trade ("A pays up front, B pays later"). Every section ends by restating it in that section's terms.
- **The section list**: shared baseline first, then each axis where the two diverge, then "when to pick which".
- **The hook numbers**: one or two real, sourced measurements that make the reader care. Look them up; cite them. No number beats an invented one.

Done when all six are written and every section on the list can name the figure that will prove it.

## 2. Write the article

Read [`VOICE.md`](VOICE.md) in full, then write every section in that voice. Each section runs: basics refresher, the running example in code, what the machine does step by step, a real-world consequence, then the through-line restated.

Done when every section has the running example, at least one concrete mechanism named at first use, and the through-line sentence, and the closer gives each side a concrete "use it when".

## 3. Build the figures

Read [`MOTION.md`](MOTION.md) in full. Give each section one figure that proves its single claim: same input on both panels, the difference visible as motion (a counter, a fill, a queue, a spike).

Done when every section has its figure, each figure's claim fits in one line of its caption, and every figure passes the MOTION.md checks.

## 4. Write the quiz

Read [`QUIZ.md`](QUIZ.md) in full. Every answer is open text in the reader's own words. Every question that asks the reader to decide between options requires a written _why_ before it can be submitted.

Done when the quiz covers every section, at least half the questions are decide questions transferred to a new scenario, and each question carries its key points for the reveal.

## 5. Ship and check

Build from [`template.html`](template.html) as one file: inline CSS and JS, no network fetches, fonts falling back to `ui-monospace`. Where the host can publish an artifact, publish it; otherwise save the `.html` and give its path. Open it in a real browser (Playwright is fine) in light and dark, at 1200px and 390px wide.

Done when the page renders with no console errors in both schemes and widths, each figure loops on its own once scrolled into view, a decide question refuses to submit with an empty _why_, and "Copy answers" puts every question and answer on the clipboard.

When the reader pastes their answers back, grade them with the rubric in [`QUIZ.md`](QUIZ.md).
