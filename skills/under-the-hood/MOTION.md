# Motion

The figures in PlanetScale's "Go vs Rust" are small engineering schematics that run: a CPU package with pins, a RAM strip of cells, a latency trace, threads as lanes. Each one loops quietly next to its paragraph and proves exactly one claim. The tokens and driver below are already in [`template.html`](template.html); this file is the rules for drawing new figures.

## One claim per figure

Write the caption first, as one line: "Python runs five steps for one ADD; native code runs one." If the caption needs "and", it is two figures. The motion shows the caption and nothing else.

## Twin panels, same input

- Two panels side by side (stacked under 640px), each an SVG with `viewBox="0 0 710 390"`.
- Same input on both, printed under the heading (`user.age + 1`), same scale, same clock. The difference must come from the mechanism, never from different timing you chose.
- Panel anatomy, top to bottom: **heading** in caps, bold, top-left (`PYTHON`, `GO & RUST`); the input in secondary text under it; a **readout** top-right (a big number with a small caps unit: `OPS`, `MB`, `ms`); a hairline rule; then the schematic.

## Look

- **Palette is tokens only.** `--paper`, `--ink`, `--secondary`, `--trace`, plus two accents: `--orange` for the costly path (overhead, a pause, a fault) and `--blue` for the lean path (native work, live memory). A panel has one accent, its `--tone`.
- **Schematic, not illustration.** Thin strokes (1–2px), square corners, pins and rails, a faint dotted grid (`circle r=1.1` at 16px) behind work areas. Idle parts are drawn in `--trace`; the part doing work lights up in its tone with a tinted wash (`color-mix` of tone into paper at `--tint`).
- **Hatching means overhead or garbage.** Diagonal hatch fill for anything that costs but does no useful work: interpreter steps, dead heap cells awaiting GC, reserved but unused stack.
- **Monospace everywhere.** `"JetBrains Mono", ui-monospace, monospace`. Labels 18px caps with slight letter spacing; headings 26px bold (viewBox units).
- **Light and dark** through `prefers-color-scheme`, by swapping token values only. Check both.

## Motion grammar

- **A pulse walks the path.** Work is a small dot or highlight moving stage to stage along a rail; the active stage glows in tone. Count of stages is the story.
- **Counters tick.** The readout counts completed work per panel, so the faster side visibly pulls ahead.
- **Fills and drains.** Memory is a strip of cells that fill blue as data lives; hatch as it dies; clear on a sweep.
- **Spikes are events.** A latency trace scrolls left; a pause shows as a sharp orange spike, with a small label (`GC`) at the moment it happens.
- **Collisions flash once.** A fault (two writers on one cell) flashes orange on the cell, then the scene resets.
- **Timing.** Steps 300–600ms with ease-out; a full loop 4–8s, then reset and repeat. Motion stays slow enough to count.

## Behaviour

- Autoplay and loop, driven by `requestAnimationFrame` from one clock; the figure only runs while on screen (IntersectionObserver) so many figures cost nothing off screen.
- `prefers-reduced-motion`: render a single meaningful frame (mid-run, both counters showing the gap) and offer a "Play" button.
- Interactivity earns its place only where the claim is about a knob. If the section says "you can tune GOGC", give a slider that changes the run live; otherwise no controls. A "Replay" button under a figure is always fine, and is required for any figure a **predict** question points at.
- Every figure's panels carry `role="img"` and an `aria-label` that states the caption.

## Checks

- Caption is one line and the motion shows only it.
- Both panels share input, scale, and clock.
- Only token colours; one accent per panel; hatching only for overhead or garbage.
- Loops on its own in view, pauses off screen, still in reduced motion.
- Reads at 390px wide, where a panel renders at about half size: SVG text is 18px or larger in viewBox units so it lands near 9–10px. Enlarge text rather than shrink the viewBox.
