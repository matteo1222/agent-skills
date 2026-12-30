# Tool call wins

[Theo's post](https://x.com/theo/status/2136193757372686745), introduced as "Improve tooling for your agents".

## Prompt

```text
Audit my history using agents in this codebase and find places where tool calls were slow. How much time is spent waiting on things? What things can we speed up by 10x? Open PRs for all the wins you find, and rank them by size of win and level of risk (high, medium and low). Label them all "TOOL CALL WINS" at the top of the description.
```

## Brief

- Pair each tool call with its result by timestamp. Separate the time a command ran from the time it waited for a permission answer.
- Rank commands by total time waited as well as by slowest single call: a 40-second hook on every commit beats one 10-minute build.
- Look for the same check run twice, a cache that misses because of an environment variable, and a typo that is only noticed after minutes of setup.
- A faster command still checks everything it checked before. Show that in the PR.

**Done** when a table shows where the waiting time goes, each win is a small PR with before and after timings, and your final message ranks them.
