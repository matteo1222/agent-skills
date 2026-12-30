# CI speed

[Theo's post](https://x.com/theo/status/2136193768747589704), introduced as "Make your CI way faster (and cheaper)".

## Prompt

```text
I am tired of our CI being so slow. I know we can make it at least 2x faster. Aim for 4x.

Find places to break things up and parallelize. Use the T3 Code repo on Github for inspiration, they've managed to get releases across half a dozen platforms built in under 10 minutes.

If we're still on stock Github Actions or something similarly slow, evaluate faster platforms like Blacksmith and Depot to help speed things up even further.

Open PRs for the wins you find. Label each one "CI Win" at the top of the description, and clearly state the following near the top:

1. The immediate improvement, i.e. "2m31s -> 1m54s (x% reduction)
2. Estimated time and cost savings over 30 days in the codebase (30 days: 852 hours -> 205 hours (~$85 in savings)
3. Risk associated with merging (high, medium or low)

Rank all the PRs you open in your response to me, sorted by size of win and risk (high win low risk at top). If you find enough wins, ask me for permission and I'll let you start to auto merge the low risk ones
```

## Brief

- Measure queue time and run time separately, over a month of green runs.
- With one runner, more parallel jobs make nothing faster. Merge jobs that repeat the same setup, and run their checks side by side inside one job.
- Move a tiny final gate job off the busy runner: it joins the queue last and waits behind everyone.
- A skipped or cancelled check must read as a failure in the gate. Prove it with a planted error.
- Before running test files side by side, look for state they share: tracked files they rewrite, server-wide database roles, ports. Tests with short time limits can fail once they share the processors.
- Evaluate paid platforms on paper. Accounts and installs wait for the user.

**Done** when each PR carries the three figures the prompt asks for, the final message ranks them, and the platform comparison has costs.
