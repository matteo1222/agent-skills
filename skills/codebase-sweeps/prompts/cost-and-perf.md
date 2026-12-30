# Cost and performance

[Theo's post](https://x.com/theo/status/2136193763924226372), introduced as "Save money and improve app perf".

## Prompt

```text
Dig through this codebase for everything that costs us money or makes users wait: repeated database trips, queries that fetch more than they use, missing caches, huge payloads, noisy logs, jobs that run when nobody needs them. Check the providers and bills where you can, ask me asap if you're unable to find this information.

Before any work starts, have a separate agent try to prove each idea wrong. Only build the ones that survive.

Make one small PR per win. Each gets its own subagent, before and after numbers, and someone watching it until CI is green and review comments are handled.

Merge the easy wins with no downside yourself. Anything that touches billing, auth, migrations or deleting data waits for me.

When you run out of ideas, ask a fresh subagent "how else can we trim database trips?" and go again. Stop when two rounds in a row find nothing worth shipping.
```

## Brief

- Check providers read-only, through CLIs and connectors that are already signed in. Ask for every bill you can't see in one message, early.
- Count database statements per request as well as time: the count is exact, and timings on a shared machine are rough.
- Look for polling that runs while idle, reads whose result is dropped, the same count taken twice, and background work that fills a monitoring quota.
- When a response gets smaller, check what every released client reads from it.
- Merge an easy win yourself only if your kickoff quotes the user's yes. Easy means low risk, CI green on the latest commit, no open review comments, no release build running, and nothing on the repo's high-risk list. Report each merge.

**Done** when each win is a small PR with before and after numbers, and the final message lists what merged, what waits, which ideas were proved wrong and which bills are missing.
