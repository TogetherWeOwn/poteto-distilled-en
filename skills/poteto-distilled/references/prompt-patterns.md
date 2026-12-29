# Poteto's prompting techniques and quick reference (Mode A)

## 1. Twelve reusable prompt templates (Chinese variants translated)

### 1. Align intent by restating the goal (`/in-your-own-words`)
- **Use it** before a complex task, after dictating for 5 to 10 minutes or after sharing a long Slack or WeChat discussion.
- **EN**: `restate in your own words what you think my goals are and what the problem i'm trying to solve is. don't change any code yet.`
- **From Chinese**: `Hold off. In your own words, tell me plainly what you think my real goal is and what problem I'm trying to solve. Wait for my confirmation before you start.`

### 2. Reverse interview for vague requirements
- **Use it** when you know the general direction but haven't worked out the goal or unwritten rules.
- **EN (goal)**: `I'd like you to be responsible for a goal, but I'm not sure how to best describe it. Ask me questions one at a time until we land on a goal I'm happy with.`
- **EN (process)**: `Help me figure out what I haven't told you about this process yet. Ask me about how I make decisions, where I get information, how I check the work, and when you should ask for help. Ask one question at a time, then walk me through a few examples for feedback before we automate.`
- **From Chinese**: `I want to hand this goal over to you, but I haven't found the right words. Ask one question at a time about my decision criteria, information sources, acceptance checks and which decisions need me. Walk me through two or three examples and wait for confirmation before proceeding.`

### 3. Expand vocabulary and reframe the concept (`/reframe`)
- **Use it** when you know the feel or behavior you want but can't describe it well enough for the AI to deliver.
- **Prompt structure**
  1. If my description fits several problems, name two or three, explain how to tell them apart and pick the likeliest.
  2. Rank **8 to 12 expert terms** by impact on the result. For each, give the term, a one-sentence plain definition, the part of my request it describes, a verified project or paper and how I can ask the AI for it.
  3. Borrow analogous solutions from **two or three neighboring fields**. Explain where each analogy holds and breaks down.
  4. Name what I missed that should matter to me. Then rewrite my request with the new terms.

### 4. Deepen the task without expanding it (four questions for `/sharpen`)
- **Use it** to refine a shallow or generic prompt before sending it.
- **EN**:
  ```text
  I want a deeper version of this task, not a bigger one. Before rewriting it, do four things:
  1. Say what a top professional in this field would do here that I'm not asking for.
  2. Name the rawest material they would start from instead of what has already been digested for me.
  3. Name the specific methods and tools they would use.
  4. Say what, other than you or me, would show the result is right.
  Then rewrite my prompt to ask for exactly that. Ask the agent to prototype any choice an experiment can settle and leave product/preference choices to me.
  ```
- **From Chinese**:
  ```text
  I want more depth without adding scope. Before rewriting my prompt, do four things.
  1. Say what a leading expert would do here that I haven't asked for.
  2. Identify the raw primary material they'd start with before anyone summarized it.
  3. List the specific methods and professional tools they'd use.
  4. Describe the external evidence that would prove the result correct independently of our impressions.
  Rewrite the prompt around those answers. Have the agent run experiments or prototypes where they can settle a choice and recommend a direction. Leave taste and product tradeoffs to me. Don't do the task yet.
  ```

### 5. Delusional goals, 100x prompts and rageprompting
- **Four classics (2026-11-28)**
  - `make this 100x faster`
  - `delete half the codebase without breaking anything`
  - `turn every bug we've ever fixed into a property test`
  - `find all implicit invariants, formally prove them or find counterexamples`
- **Super Overlord pressure testing (2026-12-12)**
  - Build five different versions in parallel. Keep the best and discard the other four.
  - Run large batches of automated tests or headless bots to find edge-case crashes, deadlocks, farming exploits and degenerate gameplay. Save each failure as a reproducible case and work until all pass.
  - Raise the intensity and ambition with `we need to go way faster. way, way, way faster. impress me.`
- **Require all three safeguards against fabricated success.**
  1. **Submit baseline measurements first.** No baseline means no improvement claim.
  2. **Keep existing tests read-only.** No edits or deletions to make "nothing broke" come true.
  3. **Allow an honest report of physical or architectural limits.** Remove the incentive to invent numbers to reach 100x.

### 6. Maximum-entropy speedpainting (Embrace the Slop, 2026-12-16)
- **Use it** to escape generic defaults in UI, product planning, content and architecture.
- **EN**: `list the 10 most common ways people design [X] and ignore all of them. Build 5 rough throwaway prototypes as far from those defaults and from each other as possible, behind one switcher, so I can mine the weird ones and refine what works.`
- **From Chinese**: `List the 10 most common ways to design [X], then throw all 10 out. Make 5 rough disposable prototypes as different as possible from those defaults and each other. Put them behind a single switcher so I can spot promising ideas in the weird ones and polish them.`

### 7. Empirical proof and seven benchmark questions
- **Shortest addition.** Append `be empirical` or `prove empirically` to any prompt. For unsupported claims of a fix, reply `apply prove it works. show me the real output, not the build log.`
- **Ask all seven for performance, speedups and evaluation numbers.**
  1. **Why not double?** What's limiting it? Did you profile it?
  2. **Was it tuned?** Did both sides use actual production settings?
  3. **Did it break limits?** Calculate theoretical and hardware limits. Rule out cached results and empty work.
  4. **Did it error?** Check error rates and output correctness.
  5. **Does it reproduce?** Run at least five alternating A/B/A/B rounds. Report the median and range.
  6. **Does it matter?** How much of the real end-to-end user journey does it account for?
  7. **Did it even happen?** Verify the code finished within the timed window. Rule out lazy evaluation and timeouts that skipped work.

### 8. Four steps to trim unstructured text (`/no-prose`, 2026-12-03)
1. Inventory all `AGENTS.md` files, rules, skills and architecture Markdown files by byte count. Classify each instruction as **repeating code** (delete), **mechanically enforceable** (replace with types, lint or tests) or **irreducible judgment** (shorten and evaluate).
2. Convert enforceable rules into checks first. Demonstrate they fail on violations, then remove the prose.
3. Run a blind three-way ablation. A gets full text, B only domain rules and C minimal root instructions. Use three independent repetitions, inspect transcripts for peeking and have a different model family judge blind.
4. Delete anything below the preset threshold. Encode recurring errors in tests or lint. Don't add more prose.

### 9. Move corrections into the environment (`/correct` or `"shift left"`)
- **Two words (2026-12-20).** `whenever you find yourself correcting your agent, tell it to "shift left"` Move checks, errors and constraints earlier into architecture, types, lint or tests to avoid manual rework at the end.
- After **two or more** occurrences of the same error in chat or review, stop repeating reminders. Use these four options in priority order.
  1. Change architecture or data structures to make the error impossible. 2. Use types or lint/CI errors that name the alternative. 3. Add behavior tests. 4. Write a minimal rule as a last resort.
- Prove each new check by making it fail on a **real past mistake**.

### 10. Functional pseudocode for prompts (PromptScripting)
- Write deterministic multi-step text processing in pseudocode to remove ambiguity about what each step acts on.
  ```text
  summary = summarizeArticle(source, { tone: 'direct', wordLimit: 120 })
  critique = findWeakAssumptions(summary, { maxItems: 3 })
  rewrite(summary, { fix: critique, language: 'zh-CN' })
  ```

### 11. Overnight or unattended work contract
- Six-part template
  ```text
  I'm stepping away or going to bed. Don't stop to ask about reversible actions.
  Complete <goal> in a separate worktree or branch based on <base>.
  Done means <a runnable pass/fail check, never "work for four hours">.
  Permissions: local commits are allowed. No force pushes, outside messages or data deletion.
  Record key decisions, reasons, evidence pointers and results in decisions.tsv for my return.
  If several consecutive attempts leave you genuinely stuck, stop and document the obstacle and hypotheses you've ruled out.
  ```

### 12. Steer with one sentence
- Prevent repeat mistakes with `shift left.` Move the check into types, lint, tests or architecture instead of patching one instance (2026-12-20).
- Restore scope with `i said the goal is to repro. i did not ask for a fix yet.`
- Switch topics with `new task.` Keep earlier context out of the new task.
- Ask for plain language with `/bro`. Restate the previous message briefly and clearly without jargon.
- Catch up after time away with `/ketchup`. Summarize changes in read-only mode. List pending decisions with recommendations, evidence and risks.

---

## 2. Call out any of 24 engineering principles by name

- **Core design.** `Laziness Protocol` (small changes, prefer deletion) · `Foundational Thinking` (data structures first) · `Redesign from First Principles` (as if the requirement existed on day one) · `Attack the Premise` (after two failures, test the shared assumption) · `Subtract Before You Add` (remove dead weight first) · `Minimize Reader Load` (reduce layers and hidden state) · `Outcome-Oriented Execution` (reach the end state without temporary layers) · `Experience First` (prioritize users over implementation convenience) · `Exhaust the Design Space` (compare two or three prototypes when there's no precedent) · `Build the Lever` (make tools for recurring work).
- **Architecture.** `Model the Domain` (replace scattered branches with state machines or types) · `Boundary Discipline` (validate at entry, keep internals pure) · `Type System Discipline` (make invalid states impossible) · `Make Operations Idempotent` (retries converge) · `Migrate Callers Then Delete Legacy APIs` (finish both in one pass) · `Separate Before Serializing Shared State` (isolate before locking).
- **Verification.** `Prove It Works` (check the real artifact) · `Fix Root Causes` (fix the first divergence) · `Sequence Work into Verifiable Units` (small checkable commits) · `Test Behavior, Not Implementation` (observe external behavior) · `Explain the Number` (identify limits before trusting numbers).
- **Delegation and meta-principles.** `Guard the Context Window` (delegate bulk work) · `Never Block on the Human` (proceed with reversible work and allow corrections) · `Encode Lessons in Structure` (turn repeated reminders into structural checks).

---

## 3. Professional vocabulary for more precise requests

- **Engineering corrections and verification (added 2026-12-20)**
  - `shift left` means catching defects and enforcing rules earlier and more cheaply in architecture, types, lint and tests, ahead of human review or runtime. Say these two words when correcting an agent.
- **General UX and systems (12 terms, 2026-12-02)**
  - Interaction feel includes `coyote time` (a grace period after leaving the ground), `hitstop` (a pause on contact) and `impact frame` (high contrast on impact).
  - Interface and perception include `perceived latency`, `optimistic UI` (update immediately and roll back on failure), `graceful degradation`, `progressive disclosure` and `information scent` (how well navigation cues predict destinations).
  - Concurrency and logic include `liveness` (something good eventually happens), `deadlock freedom`, `linearizability` and `vacuously true` (a misleading green test because its premise never holds).
- **Games and polished product design (28 terms, 2026-12-12)**
  - `diegetic UI` (inside the story world), `input buffering`, `silhouette readability`, `sightlines`, `visual weenies` (landmarks), `the 40 second rule` (a new stimulus every 40 seconds), `invisible tutorial`, `audio ducking`, `sound occlusion`, `audio prioritization`, `favor the shooter`, `bullet magnetism`, `hit confirmation`, `air strafing`, `momentum preservation`, `weight transfer`, `drift forgiveness`, `active ragdolls`, `systemic interactions`, `loot gradient`, `variable ratio rewards`, `pity timer` (guaranteed reward after enough misses), `economy sink` (removes resources), `encumbrance`, `rubber banding`, `oneshot protection`, `AI director`, `coyote time`.

---

## 4. Fourteen common mistakes to check for

1. Specifying a long sequence of skills or steps that disrupts a better workflow.
2. Giving a vague finish condition such as "optimize it" or "run for four hours".
3. Biasing the investigation with a guess about the cause at the outset.
4. Accepting the first design without comparing prototypes.
5. Running adversarial review on abstract documents before code exists and inventing risks.
6. Putting several agents in the same workspace or branch where they overwrite one another.
7. Starting parallel work or loops before one agent can verify its results.
8. Trusting speedup claims without the seven benchmark checks.
9. Repeating the same correction in chat without changing the environment.
10. Confusing competing solutions to one task (`/arena`) with parallel slices of work (`/swarm`).
11. Accepting every review suggestion without trying it.
12. Treating successful compilation as proof of a fix.
13. Switching subjects in a long conversation without saying `new task`.
14. Editing a skill mid-task so the result becomes hard to evaluate or trace.
