---
name: codebase-sweeps
description: Theo's ten codebase-improvement prompts (agent history, compute, tool calls, runtime speed, evals, slop, cost, PRs and issues, tests, CI), run one at a time or all in parallel under one orchestrator.
argument-hint: "all, or the sweeps to run, plus the repo"
disable-model-invocation: true
---

A **sweep** is one prompt run over one repo by one agent until its done line holds. The prompts are verbatim from [Theo's thread](https://x.com/theo/status/2136193752117252340). Each file adds a **brief**: what the prompt leaves out, learned from running all ten at once on a production app.

| Sweep | Comes back with | Lane: what it may change |
|---|---|---|
| [history-retention](prompts/history-retention.md) | Every coding agent keeping 6+ months of history | Coding-agent configs on the user's machines |
| [compute-wins](prompts/compute-wins.md) | PRs that use less CPU, RAM and disk | Build, bundler and test-runner settings |
| [tool-call-wins](prompts/tool-call-wins.md) | PRs that cut the time agents wait | Scripts, hooks and CLIs that agents run |
| [ten-x-win-hunt](prompts/ten-x-win-hunt.md) | PRs that make the app faster for users | App runtime code |
| [history-evals](prompts/history-evals.md) | An eval of recurring agent failures, then better instructions | Agent instructions, skills, a new eval folder |
| [slop-audit](prompts/slop-audit.md) | A report on junk code and the bugs found on the way | Nothing |
| [cost-and-perf](prompts/cost-and-perf.md) | PRs that cut bills and server time | Server code, queries, payloads, logs, jobs |
| [pr-issue-cleanup](prompts/pr-issue-cleanup.md) | A proposed close list, then the approved closures | GitHub PRs and issues |
| [test-purge](prompts/test-purge.md) | One PR that removes tests that catch nothing | Test files |
| [ci-speed](prompts/ci-speed.md) | PRs that make CI faster | CI workflows and scripts only CI uses |

`all` means all ten. When the user names no sweep, show the table and ask which to run.

## 1. Scout

Read [SHARED-RULES.md](SHARED-RULES.md) and the prompt file of every chosen sweep in full. Then look up the facts those briefs depend on, out of:

- the repo's rules file, PR template and high-risk areas
- how far the local default branch is behind the remote
- CI: where it runs, how many jobs run at once, and queue time apart from run time
- this machine: cores, memory, free disk
- plan usage left, and when it resets
- where agent history for this repo lives, and how far back it goes
- open PRs that already touch a chosen lane

Two sweeps need the user's answer before they start. Ask in one message, and quote the answer in that sweep's kickoff:

- **cost-and-perf:** may it merge its own easy wins, as its prompt says? Without a yes, it merges nothing.
- **history-retention:** which machines may it change? List the ones you found.

Done when each fact is a value or a path you looked up, and those two questions are answered or don't apply.

For one sweep, run it here in a fresh worktree, then go to step 5.

## 2. Cut the lanes

Turn each chosen sweep's lane into real paths in this repo. The lanes of history-retention and pr-issue-cleanup sit outside it. Files that two sweeps want, such as a root config or the test beside a changed file, get one named owner.

A prompt may ask for work outside its lane. That work becomes a hand-off to the lane's owner.

Done when every path a sweep may change has exactly one owner.

## 3. Launch

Give each sweep its own session in its own worktree, or a background subagent where the harness can't start sessions. Launch history-retention first and the rest together. Each kickoff holds, in order:

1. the absolute paths of its prompt file and [SHARED-RULES.md](SHARED-RULES.md), to read in full first
2. the scouted facts its brief relies on
3. its lane as paths, and who owns the neighbouring ones
4. its heavy-job slot, 1 or 2, spread evenly
5. anything this repo adds to the done line

Done when every session has confirmed it started.

## 4. Orchestrate

- **Hand-offs:** send each one to the lane's owner with its numbers.
- **Reports:** a session's report is a lead. Check the commit, the CI run or the diff before you repeat it.
- **Review findings:** compare the commit each finding was made on with the PR's current one, since the fix may already be in. The session that owns the PR judges each finding against the code and fixes the valid ones.
- **Conflicts:** trial-merge all open PRs in the order you would land them, with `git merge-tree --write-tree`. Name each conflicting pair in both PR descriptions.
- **Stalled hunt:** check on ten-x-win-hunt every 1-2 hours, and send it the last quoted text in its prompt when it stalls.
- **Approvals:** when a session waits for the user, link the user to that session, so they can answer it there.

Done when every sweep has met its done line or said why it stopped, and you have checked every claim you are about to repeat.

## 5. Report

Rank the PRs by size of win and risk. Then explain each PR on its own, **bottom-up**, for a reader who has never seen the code:

1. the basic facts it rests on, with each term defined where it first appears
2. what happens today, step by step
3. the exact step where it goes wrong
4. the change, as the smallest diff that shows it
5. what happens now
6. the catch
7. the numbers, each labelled measured, calculated or simulated

Close with the decisions only the user can make, each with your pick.

A sweep without PRs reports what its own done line asks for.

Done when every PR has all seven parts and every other sweep's done line is covered.

## 6. Merge

The user names the PRs to merge. Land CI fixes first, because every other PR waits in that queue, then fixes for flaky tests, then the rest from low risk to high.

- Check whether a release build is running, and which commit it uses.
- Merge one at a time, each pinned to the commit you checked: `gh pr merge <n> --match-head-commit <sha>`, plus the merge method the repo's history uses. Retarget a stacked PR once its base lands. Stop at the first surprise.

Done when the default branch's tree equals your trial merge of the same PRs and CI is green on that commit.
