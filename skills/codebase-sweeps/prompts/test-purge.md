# Test purge

[Theo's post](https://x.com/theo/status/2136193767246094538), introduced as "Kill useless unit tests".

## Prompt

```text
The tests in this repo are slow, flaky and full of junk. I want a purge. I bet half of them could go and nobody would notice.

Get a baseline first: total test time, CI wall time and how often CI fails for no good reason. Run the full suite 10 times to catch the flakes.

After that, I want you to hunt through all the CI failures we've had in real PRs and my own agent use locally over the last 30 days. Find tests that actually caught mistakes or prevented regressions. Flag those as "good tests"

Then use a workflow with a swarm of small, cheap agents to mark remaining tests as keep, trim or delete. Delete tests that can't fail, repeat what the types already prove, test the framework instead of our code or check that a removed feature is still gone (yes those really exist).

Don't come back until you have one PR with before and after numbers. If CI wall time didn't drop, find out what's holding it up and fix that too.
```

## Brief

- The burden of proof is on deleting. For a sample of deletions, break the code on purpose and confirm that a remaining test fails.
- Tests on the repo's high-risk areas (sign-in, payments, migrations, privacy, data deletion) stay unless another test is shown to catch the same break.
- Report run time and queue time separately. If CI is mostly queue, deleting tests won't shorten it, so hand that finding to ci-speed.
- A flaky test is a lead: find out whether the test or the code is racing before you delete it.

**Done** when one PR shows test count, time, flake rate and CI time before and after, with the keep, trim and delete list and the good tests.
