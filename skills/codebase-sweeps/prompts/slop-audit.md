# Slop audit

[Theo's post](https://x.com/theo/status/2136193762397438207), introduced as "Kill slop in your codebase".

## Prompt

```text
I'm sending you deep on a SLOP AUDIT. Use a workflow with tons of subagents. Leave no stone unturned.

1. Search the web for real examples of the junk LLMs add to codebases and turn them into a catalog: tests that can't fail, wrappers that do nothing, comments that repeat the code, "legacy" support nobody needs, handling for cases that can't happen, the same logic written three times.
2. Read every source and test file in full against that catalog. No sampling.
3. Give every finding to a second agent whose job is to prove the code is needed. Imports aren't the only callers. Check config, entry points, build scripts, dynamic loading and anything other people install or fork.
4. Merge duplicates so each line is only counted once.

Don't change any code yet. Come back with the types of slop, where they are, how many lines can go, how risky each group is and any real bugs you found along the way.
```

## Brief

- Count the tracked source and test files first, list what you skip (generated files, lockfiles, fixtures, assets), and track coverage per file. If usage runs short, name the unread files.
- Use a cheap model for reading and a stronger one for the agent that defends the code.
- Run the repo's own dead-code and pattern tools for leads.
- Code that supports shipped clients, saved data or recorded migrations counts as needed until shown otherwise.
- Put test findings in their own section, so test-purge can take them over.

**Done** when the report gives types, places, line counts, risk per group, real bugs and coverage, with no code changed.
