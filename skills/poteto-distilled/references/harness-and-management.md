# Agent tools, skill design and management (Mode C)

## 1. Seven layers of deterministic engineering, highest priority first

**Move as many decisions as possible into structures that give repeatable results.** The higher layers are more reliable, use fewer tokens and scale better.

1. **Codebase shape.** Agents read far more code than rules. Code is rules. Make illegal states impossible with strong types. Build deep modules with clear boundaries. Use syntax-tree transformations to apply changes consistently and remove dead code and obsolete APIs. Make correct code the easiest to write. Once verification works and you can deliver quality at volume, ambitious rewrites and large refactors can pay off (2026-12-17).
2. **Static analysis.** Check types, add custom lint rules whose errors name the correct replacement, enforce import boundaries and detect unused exports.
3. **Testing.** Prefer integration and end-to-end checks over brittle unit tests. Add snapshots, expectations, property tests, fuzzing, differential tests, contracts and mutation tests.
4. **Formal methods.** Consider TLA+, Lean 4 or Z3 for critical concurrency, state machines and invariants. A proof establishes compliance with a specification. It cannot establish that the specification captures what people want.
5. **Runtime verification.** Give the agent a predictable CLI and a **feature map**. Describe subfeatures from the user's perspective, how to reach and drive them and common pitfalls. Let the agent run the real program and capture screenshots, videos and traces.
6. **Feedback loop.** Use CI gates, hermetic reproducible builds, isolated sandboxes or cloud VMs, fast test cycles and skill evaluations.
7. **Agent judgment.** Keep rules, skills, prompts and human review for decisions the other six layers can't automate. Trim and evaluate these regularly.

---

## 2. Five levels of trust, in order

1. **L1, one agent.** `Start with nothing`. Establish one trustworthy way for the agent to run the work and supply proof before adding plugins and `AGENTS.md`.
2. **L2, one to three agents.** Address unclear intent. Restate (`/in-your-own-words`), expand vocabulary (`/reframe`) and deepen requirements (`/sharpen`).
3. **L3, ongoing weeding.** After two corrections of the same kind, use `/correct` to enforce the lesson in code, types or lint. Remove 99% of comments that excuse workarounds (`/no-comments`) and trim bloated docs (`/no-prose`).
4. **L4, parallel and overnight work.** Use isolated sandboxes or cloud machines to avoid local worktree collisions. Use `/arena` to race solutions to one problem, judge with a different model family and combine strengths. Use `/swarm` to divide work and combine results. Agree on an overnight contract and audit `decisions.tsv`.
5. **L5, teams of persistent bots.** Bots monitor chat, tickets and alerts, handle initial triage and deliver the result. People sample logs and decide direction.

---

## 3. Apply Andy Grove's High Output Management to agents

- **Find the three-minute egg.** Writing code is as cheap as pouring coffee. **Reproduction and verification** usually limit output. Improve verification before adding parallelism.
- **Catch problems at the cheapest stage** (`shift left`, 2026-12-20). When correcting an agent, tell it to `"shift left"`. Move checks ahead of final PR review. Start with a ten-second restatement before coding, then architecture, types, lint and automated tests.
- **Use PR counts carefully** (2026-12-17). Pair PR and commit counts with rollback rates, failures and evidence. Treat counts as clues. Find people who deliver unusually high volume and quality, ask why and share what works. When you trust that capacity, you can schedule projects you once ruled out, such as one person rewriting an entire app in a new language.
- **Management leverage.** A chat correction helps once. A skill, CLI or lint check can pay for itself hundreds of times.
- **Adjust spot checks.** `Delegation without follow-through is abdication.` Use automated gates, decision logs and in-depth reviews of random transcripts in place of line-by-line approvals.
- **Adjust supervision to task-relevant maturity (TRM).**
  - **Low TRM** in unfamiliar repositories, high-risk work or untested code. Investigate read-only with `/how` and `/why`. Take small steps with close human verification.
  - **Medium TRM** with basic tests and boundaries still taking shape. Align on intent, compare prototypes and use `/correct` when problems arise.
  - **High TRM** with reliable verification and safeguards. Set the goal and overnight contract. Audit a sample the next morning.

---

## 4. Manage a team of bots

- **Keep the team small.** A few good bots beat dozens out of control. Before adding one, ask whether an existing bot could use a new skill or routine.
- **Have the bot write skills as you teach it.** Save stable behavior as separate skills in a private Git repository to prevent drift in long conversations.
- **Use scripts to save tokens.** Ask which repetitive steps deterministic scripts can handle more cheaply and reliably.
- **Prefer events to frequent polling.** Filter events before they reach the bot. Aim to run scheduled routines at most hourly.
- **Onboard like an intern.** Introduce yourself and your work. List the steps you copy and paste daily. Ask which ones the bot could take over.

---

## 5. Write, update and evaluate skills

### Writing rules from `authoring-a-skill` and `pstack`
- **When in doubt, cut.** Keep only text that changes decisions. State what to do. Explain why only to prevent misunderstanding.
- **Consider complexity.** Discuss `O(steps)` for work and `O(context)` for context cost.
- **Reveal detail as needed.** Keep `SKILL.md` short and load details from `references/` on demand. Too many skills can interfere even when unused ("ghost action"). Consider explicit invocation for optional skills.
- **Update across conversations with `brainmaxxing`.** Use `/reflect` to extract lessons that will matter in six months, `/ruminate` to find recurring mistakes in past conversations and `/meditate` to prune old notes, combine principles and check skills for conflicts.

### Blind comparisons without observer effects, from the `eval` playbook
- **Keep the evaluation hidden.** Exclude `eval / test / judge / candidate / rubric / compare / benchmark` from directory names, filenames and prompts. Write realistic requests.
- **Limit self-preference.** Use a judge from a different vendor's model family. Compare pairs twice with A and B swapped to counter order bias. Watch for preference for longer answers.
- **Inspect the original transcript.** Check whether the agent opened the skill and whether it peeked at other branches. Judge the actual output alongside the transcript.
- **Avoid overfitting.** Treat a one-off anomaly as an isolated case. Require recurrence across at least two tasks before adding a rule or broader principle.
