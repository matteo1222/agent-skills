---
name: ci-auditor
description: Audit a repository's CI time from its last 150 runs, splitting each job into queue wait, setup, and work, and report the five slowest jobs without changing anything. Use for "why is CI slow", "audit CI", or "CI timing".
---

# CI auditor

Measure before you change. Each job's time splits into three parts: **queue** (waiting for a machine), **setup** (checkout, installing dependencies, restoring caches), and **work** (the task itself).

## Steps

1. **Pull the runs.** Use `gh run list --limit 150 --json` and the GitHub API for each run's jobs and steps (`gh api repos/{owner}/{repo}/actions/runs/{id}/jobs`). Save the raw JSON. Done when you have job and step timings for up to 150 runs, and you report how many you got.
2. **Split each job.** Queue is the gap between the job's creation and its start. Setup is the steps that check out code, install dependencies, or restore caches. Work is every other step. Write down which step names you counted as setup. Done when every job run has all three numbers.
3. **Rank.** Group by job name. Take the median of each part across runs. Done when you have the five jobs with the longest median total.
4. **Report.** A table of the five slowest jobs with median queue, setup, and work seconds, and the number of runs behind each. Add one line per job on where its time goes. Done when the human has the report.

This skill reports only. Change workflows only after the human reads the report and asks.
