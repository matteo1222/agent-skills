---
name: implicit-state-machines
description: Find the implicit state machines in an app, such as flags, status strings, and nullable fields that together encode states and transitions, and map each as an explicit machine. Use for "find implicit state machines", "boolean soup", or "impossible states".
---

# Implicit state machines

An implicit state machine is state the code tracks without naming it. Two booleans that must never both be true, a status string compared in six files, a nullable field whose presence means a step is done, a timer that moves a flow along. Each one hides **impossible states**: combinations the variables allow that the product never should.

## Steps

1. **Hunt.** Search the whole app. Look for:
   - flag clusters that combine, such as `isLoading`, `isError`, and `data`
   - status or phase values compared in conditionals across files
   - nullable or optional fields whose presence marks progress
   - multi-step flows: onboarding, checkout, forms, wizards, uploads
   - request lifecycles, retries, connection state, polling, and timers
   - database columns that act as a status
   Write down the search patterns you used. Done when every module that holds state has been searched, and the pattern list shows how.
2. **Map each one.** For every candidate, write its states, the events that move it, the transitions, any guards, and the `file:line` where each piece lives. List the impossible states its variables allow, and say whether any can actually be reached. Done when every transition you list points at the code that performs it.
3. **Rank.** Rate each machine by risk and payoff. Risk is how likely an impossible state is to reach a user, and any bug it already explains. Payoff is how much simpler the code gets once the machine is explicit.
4. **Report.** List the machines, highest rank first. For the top ones, propose an explicit model in the app's own idiom, such as a discriminated union, a reducer, or a statechart, plus a small diagram. Done when each proposal names the states that become unrepresentable. Stop here unless the human asks you to improve the code.
5. **Improve, when asked.** For each machine you change, choose the model that makes all three better at once: the user experience (UX), the developer experience (DX), and the agent experience (AX), meaning how easily an agent can read and safely change it. Keep behaviour intact. Run the existing tests before and after, and add a test that the old impossible states can no longer be built. Done when the tests pass and each change names what it improved for UX, DX, and AX.

To find bugs by model checking these machines in TLA+, use the `tla-bug-hunt` skill.
