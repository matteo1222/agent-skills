# History into evals

[Theo's post](https://x.com/theo/status/2136193760891724100), introduced as "Turn your history into evals".

## Prompt

```text
I want you to go through my entire history across the fleet, take all the failure cases you see popping up regularly, and help me turn them into an eval we can use to improve the quality of the tooling inside of this project. Ideally, we should be able to recreate the specific failure points our agents ran into with everything from the skills to the tools to the system prompt to the Claude and agentmd all included in a simple to edit and modify test environment.

Once you have stripped these use cases out and turned them into an eval, confirm that they still fail the way they did in my real-world usage. Once you have succeeded in this, I want to make them better. We should start iterating on those system prompts, on the skills, on the tools, in order to take a bad score in our own eval up to be as high as possible.

Make sure you actually use Claude Code directly in this eval because I want to take advantage of my subsidized tokens through my subscription. It resets in 4 hours, so do as much of this as you can until then and parallelize heavily.
```

## Brief

- "It resets in 4 hours" is Theo's own deadline. Go by the user's real usage and reset time.
- Look for failures that recur: user corrections, repeated retries, blocked commands, wrong assumptions about the repo, false claims of success.
- Rewrite each case as a small synthetic scenario, so no transcript text enters the repo.
- Run cases through headless Claude Code (`claude -p`) in disposable directories with no access to production or to GitHub writes. If `ANTHROPIC_API_KEY` is set in that shell, it bills the API account instead of the subscription, so unset it for the run.
- Run every case several times. One pass or fail proves little.
- A case that never fails is testing an old habit. Rebuild it from recent failures before you tune anything.
- Hold some cases back from tuning, and report their score beside the tuned one. A gain only on tuned cases is a fit to the eval.

**Done** when one PR holds the eval, a one-command run and the baseline, and a second holds the improvements with before and after scores for tuned and held-back cases.
