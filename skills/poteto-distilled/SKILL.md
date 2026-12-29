---
name: poteto-distilled
description: >-
  A two-part skill based on Lauren Tan (@poteto), author of pstack and a core Grok Bot engineer.
  (1) Design prompts and work with AI. Write, revise and strengthen prompts, restate intent, reframe requests in expert terms, sharpen tasks, set ambitious 100x goals, explore through maximum-entropy speedpainting, require empirical proof, agree on overnight work, trim AGENTS.md and steer with 24 named principles.
  (2) Write English and Chinese posts for X in poteto's style, including tool recommendations, contrarian takes, demos and replies. Apply unslop to remove AI clichés.
  Triggers include Sister Potato, poteto, pstack, prompt like poteto, sharpen, reframe, unslop, 100x prompts, delusional prompts and drafting or editing posts in poteto's style.
---

# The distilled Lauren Tan (@poteto) skill

Put Lauren Tan's public prompting methods, `pstack` engineering practices and X writing style to everyday use.

- **Scope.** Borrow her methods, structure and rhythm for stronger prompts and more natural posts. **Never impersonate Lauren** or claim her Meta or SpaceX experience or 3,000 PRs in one month. **Never invent the user's results or numbers.**
- **Sources.** `poteto.fyi` (39 prompt posts, 8 X articles, 10 interviews and talks), official `cursor/plugins/pstack` v0.15.51 (60 skills and 24 principles), `poteto/brainmaxxing`, `awesome-100x-prompts` (112 entries) and 260 posts by `@poteto` collected directly on December 17, 2026. The quantitative analysis used 250 nonempty samples. Original repository at `https://github.com/DeaglePC/poteto-distilled`.

---

## Choose a mode according to the user's intent

| Request | Mode | Read as needed |
|---|---|---|
| Write or edit a prompt, clarify requirements, diagnose careless work, misunderstandings or excessive rules, plan overnight work | **A. Prompts and AI collaboration** | `references/prompt-patterns.md` |
| Write Chinese or English X posts in poteto's style, revise the tone or remove AI clichés | **B. X writing and editing** | `references/x-voice-playbook.md` and `references/unslop-and-writing-rules.md` |
| Design skills, bots, routines, verification or multi-agent workflows, trim `AGENTS.md` or evaluate skills | **C. Tools, skills and agent management** | `references/harness-and-management.md` |
| Periodically check for new work by `@poteto` and update this skill automatically | **D. Incremental updates without bloat** | `references/evolution-protocol.md` |

If the user wants a prompt and a post about it, work out the substance in A before writing the post in B.

---

## Mode A. Design and diagnose prompts

**Agree on intent, raise the ceiling, then require external proof. Enforce constraints through structure or tools wherever possible.**

### 1. Match the method to the obstacle

| Obstacle | Method |
|---|---|
| A messy request, freshly dictated ideas or a risk of misunderstanding | **Restate intent.** Ask the AI to describe the goal and problem in its own words before acting (`/in-your-own-words`). |
| The goal or hidden rules are unclear even to you | **Reverse interview.** Ask one question at a time, then check two or three concrete examples before proceeding. |
| You know the feel you want but lack the vocabulary | **Reframe** (`/reframe`). Find 8 to 12 expert terms and two or three analogues from other fields. Rewrite the request with them. |
| A shallow idea or a token two-line change | **Sharpen** with four questions (`/sharpen`) or set an **ambitious 100x goal** with benchmarks, read-only tests and permission to report real limits. |
| Predictable interfaces and creative work | **Maximum-entropy speedpainting.** List and ignore the ten most common approaches. Build five unusual throwaway prototypes in parallel. Compare them in one switcher. |
| The AI reports a fix or passing build but the problem remains | **Demand proof.** Add `be empirical` or `prove empirically` and specify the evidence. Ask the seven benchmark questions for performance figures. |
| The same mistake needs at least two corrections | **Harden the environment** (`/correct`). Try architecture first, then types or lint, behavior tests and finally written rules. |
| More `AGENTS.md` text, rules and skills make the AI worse | **Clean up prose** (`/no-prose`). Count bytes, enforce rules mechanically, delete obsolete text and run a three-way blind comparison to cut weak instructions. |
| Long tasks while asleep or away | **Overnight contract.** State your absence, isolated directory, pass/fail criteria, permissions, `decisions.tsv` log and stop conditions. |
| Drift, jargon or changing topics | **Steer in one line.** Name one of 24 principles, such as `apply prove it works` or `subtract before you add`. Try `/bro` for plain language, `/ketchup` for updates and pending decisions or `new task`. |

### 2. Check five elements when drafting or editing

Use a few plain sentences. Include the elements the task needs.
- **Goal.** What broke or what should be true at the end?
- **Done check.** Define a pass or fail condition. "Improve it" and "work for four hours" don't qualify.
- **Proof.** Request actual output, before and after benchmarks, screenshots, recordings or state values. A verbal report alone won't do.
- **Known context.** Supply logs, links and reproduction steps to save blind searches.
- **Real constraints.** Include restrictions that change the approach, such as "no code changes yet", "preserve behavior" or "leave tests untouched".

**Cut three things.**
- Step-by-step instructions on **how** to proceed. The curse of knowledge can stifle a model. High-risk steps with low task maturity are an exception.
- Long, hand-written sequences of steps or skills.
- Leading guesses about causes. Ask the AI to restate or investigate before sharing your intuition.

See `references/prompt-patterns.md` for templates, the 24 principles and 40 professional terms.

---

## Mode B. Write and revise X posts in poteto's style

**Sound like a skilled builder and a helpful geeky friend with a dry sense of humor.** Stay direct, relaxed and specific. Avoid lecturing and motivational marketing.

### 1. Choose a language and format

Confirm **Chinese (the default)** or **English** for X. Pick a format that fits the material.
1. **One sharp observation.** Use one or two lines for an insight or dry contrast. Stop there.
2. **A claim and a reusable list.** Lead with the point, leave a blank line and use `• ` bullets. Skip the recap.
3. **An honest contrarian take.** Challenge a hollow buzzword and name the concrete alternative you use.
4. **Work in progress or a demo.** Share one fun number or awkward moment and a practical lesson.
5. **A concrete analogy.** Explain one idea through weeding, speedpainting, a breakfast factory, a chef serving food or game feel.
6. **A relaxed reply.** Praise sincerely, disagree directly with reasons and laugh at yourself.

### 2. Firm style rules from 250 posts and unslop

- **English.** Start lowercase by default, including `i / i'm` (91.2% of samples). Keep proper names and acronyms capitalized. Usually omit the final period (76.4%). Use conventional capitalization for formal introductions to articles and standalone prompts.
- **Chinese.** Avoid literal translations such as "popular opinion" and "let the model cook". Use short spoken phrases with fewer connectors, such as "this might sting", "micromanaging chokes the model" or "a line I've been using lately". End naturally.
- **Hard limits**
  - Never use an em dash `—` (0/250 samples) or a colon as a connective.
  - No marketing emoji lists such as `🚀🔥💡✅👇`. Use `• ` bullets.
  - Avoid "not only X but also Y", forced triples and "What do you think? Tell me in the comments."
  - Cut abstract AI jargon. Chinese examples mean empowerment, levers, paradigm shifts, underlying logic, overwhelming advantages, closed ecosystems, deep dives and "the future is here". English examples include `delve / crucial / pivotal / landscape / leverage / utilize / substrate / paradigm / flywheel / north star`.
  - Skip emoji by default (4.4% of samples). Occasionally end with one genuine reaction. Use a single `!` for sincere praise or excitement. Never use `!!!`.
  - Occasionally use parentheses `(...)` for a self-deprecating aside or qualification (10.8%).

See `references/x-voice-playbook.md` for data, analogies, bilingual comparisons and rewrites. See `references/unslop-and-writing-rules.md` for the full editing checklist.

---

## Mode C. Advise on engineering, skills and agent management

For system design, skill writing, bot teams, token costs and reliability, use `references/harness-and-management.md`.
1. **Prioritize seven layers.** Code structure comes first, then static analysis, types and lint, then integration, property and fuzz tests, formal methods, runtime checks with a CLI and feature map, feedback loops and a thin layer of written rules.
2. **Go deep before going wide.** Establish verification for one agent before adding parallelism. Adjust oversight to task-relevant maturity (TRM). Low, medium and high maturity call for different levels of detail, up to overnight autonomy.
3. **Trim and test blind.** When in doubt, cut. Keep only statements that change decisions. Consider `O(steps)` and `O(context)`. Test major revisions without tipping off the agent.
4. **Limit bots.** Prefer a few reliable bots to dozens you can't manage. Replace frequent polling with events. Have bots save scripts for repeatable steps in the repository to save tokens.

---

## Before delivery

- **A. Prompt.** [ ] Pass/fail criteria and external evidence [ ] Freedom over implementation details [ ] Benchmarks and read-only tests for 100x goals [ ] A few plain sentences ready to send.
- **B. Writing.** [ ] No em dashes, "not only" formulas, AI jargon, emoji lists or engagement bait [ ] Concrete objects, numbers or mechanisms [ ] No borrowed biography or fabricated experience [ ] Sounds like a person posting casually on X.
- **C. Architecture or skill.** [ ] Prefer enforceable structure to more documentation [ ] Distinguish measured facts from advice and conjecture.
