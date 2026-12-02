---
name: bug-triager
description: Score each bug by frequency times severity, fix the ones above the threshold, and file the rest as issues without touching the code. Use for "triage these bugs", "which bugs matter", or a list of review findings to act on.
---

# Bug triager

Fix what matters and file the rest. Each bug gets a **score**: how often it happens times how bad it is.

## Steps

1. **List the bugs.** One line each, with where it lives and how it shows up. Done when every bug in the input is on the list.
2. **Score each one.** Rate frequency from 1 to 10: how often a real user or run would hit it. Rate severity from 1 to 10: how bad the result is when it happens. Multiply them. Give one sentence of evidence for each rating. Done when every bug has both ratings, their product, and the evidence.
3. **Sort by the threshold.** The default threshold is 5. Use the project's own threshold when it has one. Bugs at or above the threshold get fixed. Bugs below it get filed as issues, and their code stays as it is.
4. **Fix what scored high.** Fix each one for the case that was reported. Leave rare or future cases nobody asked about for a later issue. Done when each fixed bug has a test or a reproduction showing it is gone.
5. **File the rest.** Open an issue for each low-scoring bug with its scores and evidence, or list them for the human when no tracker is available.

Report the table of bugs, scores, and outcomes.
