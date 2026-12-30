# Keep agent history

[Theo's post](https://x.com/theo/status/2136193754206015597), introduced as "This one is light, but it's an easy W that helps the others in the future".

Do this first: compute-wins, tool-call-wins, history-evals and test-purge all mine this history, and deleted history is gone.

## Prompt

```text
Go through all the agent configs on all my machines for the code agents I use, such as Claude Code, Codex, Antigravity etc. Make sure they all preserve history for at least 6 months.
```

## Brief

- Confirm each setting's name and meaning in that tool's current official docs or schema before writing it. A guessed key fails silently.
- Copy each config to a dated backup beside it, change only the retention setting, and check that the file still parses.
- Change only the machines your kickoff lists, in the user's own account. Report any other machine you find that runs a coding agent.
- Look for cron jobs, launchd agents and hooks that delete history too. Report them; the user decides.
- Compare free disk with the likely size of six months of history before raising a limit.

**Done** when a table lists every machine and agent with its old retention, new retention and how you verified it, plus anything the user must do by hand.
