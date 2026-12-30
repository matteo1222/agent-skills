# PR and issue cleanup

[Theo's post](https://x.com/theo/status/2136193765660610755), introduced as "Clean up useless PRs and issues".

## Prompt

```text
This repo has too many PRs and open issues right now. Help me close as many as possible without losing anything important. Code is cheap nowadays thanks to agents, operate accordingly.

Review every issue and PR currently open in this repo. Every single one. Use workflows, with about 30 agents at a time so you don't take down this machine. Be conscious of ram and cpu usage.

Make sure each reviewer reads the whole pr/issue, checks it against the current code, recent commits and past closed items. Close it if it's fixed, a duplicate, stale, out of scope or too small to matter. Lean toward closing. We can always reopen.

Anything that was touched by a maintainer in the last 7 days should be left alone.

Before you close anything, show me the totals, 20 examples including the ones you're least sure about, and 3 sample comments.

Once I approve, recheck each one for new activity right before closing it. Leave a short reason, and say it was an automated pass and we'll reopen it if we got it wrong. Try to be efficient with GitHub rate limits (look at T3 Code's repo if you want help being more efficient with them). Finish with the open items I should look at first.
```

## Brief

- Save the list of open items when you start. PRs opened after that belong to the other sweeps, so leave them alone.
- Fetch in bulk with GraphQL and cache the results.
- For a PR you would close, note whether its branch holds work found nowhere else. Branches stay.
- For an issue worth remembering, save the idea where the repo keeps its tickets before closing it.
- For dependency bots, check whether the update already landed and whether it carries a security fix. Closing their PRs frees slots, so expect new ones on their next run.
- Approval is the user's own message in your session, naming the list you showed.

**Done with the first pass** when the user has the totals, 20 examples, 3 sample comments and the full list with reasons. **Done** when every approved item is closed or skipped with a reason, and the user has the items to look at first.
