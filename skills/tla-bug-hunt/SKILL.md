---
name: tla-bug-hunt
description: Find bugs by modeling a codebase's implicit state machines in TLA+, model checking them, and replaying each counterexample against the real code. Use for "TLA+ model", "model check my state machines", or a formal verification bug hunt.
---

# TLA+ bug hunt

The hunt turns hidden state machines into specs a model checker can search, then keeps only the
bugs the real code reproduces. A **counterexample** is the shortest path of steps that breaks a
rule. A counterexample is a bug candidate until a **replay** shows it in the code.

The checker proves the code's model follows the rules. It never proves the rules are right. The
human owns the rules.

## Steps

1. **Hunt.** Run the `implicit-state-machines` skill through its Rank step. Done when you hold a
   ranked list of machines with states, transitions, and `file:line` evidence.
2. **Pick.** Take the machines where a wrong state costs most: money, data loss, security, or a
   stuck user. Model at most three per pass. Done when each pick names the harm a wrong state
   causes.
3. **Write the rules.** For each pick, write the rules the system must always keep, in plain words.
   Examples: "a paid order is never charged twice", "a lock is released on every exit path". Show
   the rules to the human and wait for approval. Done when the human has approved every rule.
4. **Model.** Write one TLA+ spec per machine. Make each step of `Next` match one code path, and
   note its `file:line` beside it. Model concurrency, retries, timeouts, and failures the code can
   meet. Write each approved rule as an INVARIANT, adding a variable when the rule needs one. Keep
   every rule at full strength. Done when every transition from step 1 has a matching action.
5. **Check.** Run the model checker. Use the `pstack:statechart` skill when it is available, since
   it also draws the machine. Otherwise use TLC or `tla-ts`. Done when the checker finishes, or
   you report the bound it reached on a state space too large to finish.
6. **Replay.** For each counterexample, drive the real code down the same path with a failing test
   or a script. Two outcomes:
   - The code breaks the rule. It is a bug. Keep the reproduction.
   - The code keeps the rule. The model is wrong. Fix the model, then check again.

   Done when every counterexample is a reproduced bug or a fixed model.
7. **Report.** For each bug, give the rule it breaks, the path in the human's words, the
   `file:line` where the path goes wrong, and the reproduction. List the model fixes from step 6
   and any rule the checker could not cover. Stop here unless the human asks for fixes.
8. **Fix, when asked.** Fix one bug at a time. Its reproduction turns from failing to passing, the
   existing tests still pass, and the checker passes on a model updated to match the new code.
