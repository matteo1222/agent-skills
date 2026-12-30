# Compute wins

[Theo's post](https://x.com/theo/status/2136193755938222190), introduced as "Do this one first, it will help your agents do more in parallel".

## Prompt

```text
Audit my history using agents in this codebase and find places where we were bottlenecked by CPU, RAM and compute availability. How can we optimize our codebase and our workflows to use less compute? Open PRs for all the wins you find, and rank them by size of win and level of risk (high, medium and low). Label them all "COMPUTE WINS" at the top of the description.
```

## Brief

- Mine the history with scripts that extract only commands, durations and errors. Whole transcripts will flood your context.
- Look at test-runner workers and caches, build caches shared across worktrees, containers started once per test file, file watchers that crawl other worktrees, and the disk cost of a worktree's dependencies.
- Compare processor time and peak memory rather than elapsed time when other work shares the machine.
- List stale worktrees with their size, branch and any unmerged or uncommitted work. The user decides which go.

**Done** when each win is a small PR with before and after numbers, and your final message ranks them by size of win and risk.
