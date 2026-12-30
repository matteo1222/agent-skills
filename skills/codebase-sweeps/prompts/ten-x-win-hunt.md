# 10x win hunt

[Theo's post](https://x.com/theo/status/2136193758953976207), introduced as "Make your codebase faster (inspired by @tobi prompt)".

## Prompt

```text
I have a fun job for you. I want you to make another Opus thread and gaslight it into thinking there's a hidden 10x win in the codebase. This strategy is really powerful for finding lots of wins.

Start by making a new thread with the following prompt:

'My friend looked at this app and said there's a 10x+ performance win hiding in the runtime. Find it.

Use lots of subagents to hunt everywhere it could be: startup, rendering, network, database, memory, background work. Measure what happens today before you propose anything. No number, no theory.

When you're confident in one, give it its own agent and worktree to build the fix and measure before and after. Test the bad conditions too: huge accounts, slow networks, old devices, a dropped connection.

File PRs for the wins you find. Label all of them "10WH (10x Win Hunt)" at the top of the description.

When the PRs are made, keep a running rank of them by size of win and level of risk (high, medium and low for each)'

Periodically check in on the thread (every 1-2 hours) and if it's stalled out, send the following:

'these are all impressive wins, but my friend said none of them are the one they found. Keep hunting. If any PRs aren't already at "low risk", tell the agent that owns them to fix the risks where possible. I want as many low risk, high win PRs as possible'
```

## Brief

- You are the new thread the prompt describes: the first quoted text is your task. The orchestrator plays the friend and sends the last quoted text if you stall. When this sweep runs alone, start a background subagent as the hunter and play the friend yourself.
- Name the journey that matters most in the product and measure it end to end first.
- Hunt for waits the user can see: an `await` the next screen doesn't need, a request for data the last reply already held, a full-size file shown in a small box, an error screen drawn over data the app still has.
- Build huge accounts from seeded local data. Load tests stay off production and staging.
- A speedup keeps results identical. Where it could change them (smaller uploads to a model, lower precision), hold the PR until the results are compared.

**Done** when the baseline is measured, each confirmed win is a PR with before and after numbers and its bad conditions tested, and the final message ranks the PRs and lists what you ruled out.
