# Voice

The voice of PlanetScale's "Go vs Rust: What happens under the hood" (Ahmed Darwich, 2026): a senior engineer explaining at a whiteboard to a smart colleague who missed the meeting. Plain words, short sentences, one idea per sentence, and a steady walk from what you typed down to what the machine does. Examples below are new, on other topics, so the moves transfer.

## Shape of the page

- **Hook with a shift, then numbers.** Open on how the world used to think ("we traded machine time for developer time"), say what changed, then drop one or two real measurements with their source. End the intro with an invitation: "Let's dig in."
- **Shared baseline before differences.** First explain what the two sides have in common and how much of the win that explains. Only then split. The reader trusts the differences more once the shared part is out of the way.
- **Closer is "When to pick which".** No winner. One short paragraph per side, each a concrete list of workloads, each ending on the cost worth living with. Then one line from your own practice if you have it.

## Shape of a section

1. **Refresher.** "Before we look at X, let's go over the basics of Y." Two to four sentences, no more.
2. **The running example in code.** Same example as last section, extended by one step. Show the real code in both languages or systems, side by side or one after the other.
3. **Under the hood, in order.** Narrate the machine's steps as a sequence of short sentences, each one a verb: looks up, checks, unwraps, adds, wraps. The reader should be able to count the steps.
4. **Name it after showing it.** Describe the behaviour first, then label it: "This is called write-ahead logging." Never the label first.
5. **The real consequence.** A real incident, benchmark, or post-mortem where this mechanism bit someone, with the number and the source.
6. **Through-line.** One sentence restating the page's trade in this section's terms.

## Sentence-level moves

- **Second person and "we".** "You might expect…", "Let's go back to…". Say "you" to the reader, "we" for walking together.
- **Ask the reader's objection for them.** "You might be thinking: wait, I just want another function to read this." Then answer it in the next sentence.
- **Question, then "Because".** "Why? Because SQLite never leaves your process." Use this when a fact sounds surprising.
- **Show the real output.** Paste the actual compiler error, query plan, or log line in a code block. Real output is the proof.
- **Numbers with units, always.** "2 KB per goroutine", "about 2x live heap", "1m 4s vs 3m 1s". Rough is fine when marked: "about", "~".
- **One dry joke per section, at most.** A pun on a name, an understatement, a "story for another day". Humour lands after the mechanism, never in place of it.
- **Short notes for the curious.** A `Note` aside gives one command the reader can run to see it themselves ("run `EXPLAIN ANALYZE` and look for Seq Scan"), or one link to go deeper.
- **Plain verbs over jargon.** "frees", "copies", "waits", "checks". Jargon appears only right after the thing it names has been shown.

## Calibration

A paragraph is two to five sentences. A section is 250 to 600 words. If a sentence carries two ideas, split it. If a paragraph has no concrete noun (a number, a command, a type, a named system), rewrite it with one.
