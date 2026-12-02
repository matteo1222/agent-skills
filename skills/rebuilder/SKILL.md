---
name: rebuilder
description: Ask what you would still need to keep if you rebuilt this today with the same goal.
disable-model-invocation: true
---

# Rebuilder

Imagine starting over today with the same goal and everything learned so far. Sort what exists by whether the rebuild would need it.

## Steps

1. **State the goal.** Write what this code, project, or document is for, in one or two sentences. Done when the human would agree with it.
2. **Inventory.** List the parts that exist: modules, features, files, dependencies, processes, and rules. Done when nothing significant is missing from the list.
3. **Sort each part.** Mark each one **keep** (the goal needs it, and you would build it the same way), **redo** (the goal needs it, but you would build it differently), or **drop** (the goal no longer needs it). Give one line of reason per part. Done when every part has a mark and a reason.
4. **Report.** Lead with what you would keep. Then the redo list with the better design for each, and the drop list. Change nothing until the human chooses.
