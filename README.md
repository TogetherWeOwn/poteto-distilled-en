> **[English edition](.github/EDITION.md)** of [DeaglePC/poteto-distilled](https://github.com/DeaglePC/poteto-distilled). [Latest check](https://github.com/TogetherWeOwn/poteto-distilled-en/actions/workflows/english.yml) · [Read the skill](skills/poteto-distilled/SKILL.md) · [Browse the prompts](skills/poteto-distilled/references/prompt-patterns.md)

# poteto-distilled · Lauren Tan (@poteto), a skill and a self-updating Orca Bot

> This ready-to-use skill distills the methods of **Lauren Tan (`@poteto`)**, known as "Sister Potato" in Chinese AI circles. An optional daily routine incorporates new material.
> Use it to write **sharper prompts**, draft **natural X posts in poteto's style**, and **manage agents with repeatable engineering checks**.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)

---

## What this is

**Lauren Tan (`@poteto`)** is a core engineer on SpaceX SI's Grok `@Bot`, author of [`cursor/plugins/pstack`](https://github.com/cursor/plugins/tree/main/pstack) and a core React Compiler team member. She previously worked at Meta, Netflix and Cursor. Her Chinese nickname is "Sister Potato."

The author drew on primary and community sources and analyzed **260 original X posts and replies**. The style analysis used **250 nonempty samples**, including material from December 6 to 16, 2026.

- Official open-source projects include `cursor/plugins/pstack` v0.15.51 (60 skills, 24 engineering principles and 22 playbooks), `poteto/brainmaxxing`, `poteto/how`, `poteto/verification-skill-example` and `poteto/noodle`.
- Community collections include [`poteto.fyi`](https://poteto.fyi) (39 X posts on prompting, 8 X articles and notes on 10 interviews and talks) and [`awesome-100x-prompts`](https://github.com/songth1ef/awesome-100x-prompts) (112 indexed prompts).
- Full posts collected directly from `x.com/poteto` cover maximum-entropy speedpainting, the Super Overlord prompts and 28 game and interaction terms, how the curse of knowledge can stifle a model, and a seven-layer engineering checklist.

> **Attribution.** This unofficial community project has no affiliation with Lauren Tan, SpaceX SI, xAI or Cursor. Credit for the core ideas, original prompts and pstack principles belongs to Lauren Tan. Learn from her methods and rhythm. Never impersonate her or invent firsthand experience.

---

## Four modes

The 113-line [main skill](./skills/poteto-distilled/SKILL.md) loads five references only as needed to save context.

| Mode | When to use it | Reference |
|---|---|---|
| **A. Design and diagnose prompts** | Ambiguous requests, misunderstandings, timid changes, generic ideas, unverified fixes or speedups, growing rule files and overnight work | [Prompt patterns](./skills/poteto-distilled/references/prompt-patterns.md) covers 12 bilingual templates, 24 principles, 40 terms and 14 pitfalls. |
| **B. Write for X and remove AI clichés** | Chinese or English posts, tools, contrarian takes, demos and replies in poteto's style | [Voice guide](./skills/poteto-distilled/references/x-voice-playbook.md) and [writing rules](./skills/poteto-distilled/references/unslop-and-writing-rules.md) cover 250 samples, six formats, Chinese and English phrasing and 33 editing rules. |
| **C. Manage agents and their tools** | Design a CLI and feature map for verification, trim `AGENTS.md`, adjust supervision to task maturity and run blind skill comparisons | [Agent management](./skills/poteto-distilled/references/harness-and-management.md) covers seven layers, five levels of trust and Andy Grove's management lessons. |
| **D. Update the skill daily** | Check public sources outside X such as `pstack`, `poteto/*`, `poteto.fyi` and `awesome-100x-prompts`. Merge useful changes and replace obsolete advice. | [Update protocol](./skills/poteto-distilled/references/evolution-protocol.md) explains cursors, deduplication, replacement rules and the 160-line limit. |

---

## Installation (the commands below install the upstream Chinese edition)

### Option 1. Use the Skills CLI with Antigravity, Claude Code, Codex, Cursor, Hermes and others

```bash
npx skills add DeaglePC/poteto-distilled
```

To install globally for every detected agent, run

```bash
npx skills add DeaglePC/poteto-distilled -g --all
```

### Option 2. Copy the files by hand

Copy the whole [`skills/poteto-distilled/`](./skills/poteto-distilled/) folder into your agent's skills directory.

- **Orca Bot** uses `~/.orca/bots/<bot-name>/skills/poteto-distilled/`
- **Claude Code** uses `~/.claude/skills/poteto-distilled/` or `.claude/skills/poteto-distilled/`.
- **Codex and general agents** use `~/.agents/skills/poteto-distilled/` or `.agents/skills/poteto-distilled/`.

---

## Copyable prompt for installing the skill and creating a self-updating poteto Orca Bot

Send the whole block to your Orca Bot or AI agent to install the skill, download the avatar, propose creating a `poteto` bot and schedule daily incremental updates.

```text
Install the open-source poteto-distilled skill and create a dedicated, self-updating poteto Orca Bot for me. Follow these steps and verify each one.

1. Install the skill. Fetch skills/poteto-distilled/ from https://github.com/DeaglePC/poteto-distilled, including SKILL.md and every references/*.md file. Install it in my current agent's personal skills directory and in the new bot's skills/poteto-distilled/ directory.
2. Download a high-resolution avatar from `https://github.com/poteto.png` as `poteto-avatar.png`. Tell me the local path. Never contact X directly. If Orca needs me to upload it manually, give me the path.
3. Create the poteto Orca Bot.
   - In Orca, run `orca bot create --offer --name 'poteto' --purpose 'An assistant based on the methods of @poteto. Help me write effective prompts and natural Chinese and English X posts in that style. Update the skill daily using new material.'` Use bot/SOUL.md in the repository to define its responsibilities and limits.
   - Wait for me to click Create bot. Then copy bot/SOUL.md into the new bot and install poteto-distilled under its skills/ directory.
4. Schedule daily incremental updates.
   - Run `orca automations trigger-options --bot poteto`, then schedule 09:00 local time with `orca automations create --bot poteto --name 'Daily poteto skill update' --trigger '0 9 * * *' --runs-in new`. Use the contents of bot/daily-evolution-prompt.md as the prompt.
   - Initialize the cursor in `memory/poteto-evolution-state.json`. Fetch only new material and follow evolution-protocol.md to keep SKILL.md short.
5. Verify the installation. Report the skill and avatar paths, bot status and scheduled task ID. Run a small example with poteto-distilled to confirm it works.
```

---

## Everyday examples

- **Clarify intent and improve prompts**
  - `Use poteto's sharpen method on this request. Optimize my data export script. Don't change the code yet.`
  - `Use poteto's reframe method. I want a button to respond immediately and roll back on failure, without cluttering the screen. What do professionals call that? Rewrite my request using those terms.`
  - `Write a poteto-style 100x performance prompt with benchmarks and a ban on changing tests.`
  - `Use maximum-entropy speedpainting to write prompts for five unconventional prototypes for this product's homepage.`
- **Write X posts in poteto's style and edit out AI clichés**
  - `Write a Chinese post in poteto's style on why a long AGENTS.md can make an AI less effective.`
  - `Rewrite this product update in poteto's English X style. Run unslop on the whole thing.`
- **AI engineering and skill design**
  - `Use poteto's seven layers to audit this repository. Which AGENTS.md rules should I delete and which should become lint checks?`

---

## Repository layout

```text
poteto-distilled/
├── README.md
├── LICENSE
├── CHANGELOG.md
├── skills/
│   └── poteto-distilled/
│       ├── SKILL.md                           # Entry point, up to 160 lines, four modes
│       └── references/
│           ├── prompt-patterns.md             # 12 templates, 24 principles, 40 terms, 14 pitfalls
│           ├── x-voice-playbook.md            # 250 samples, six formats, bilingual adaptation
│           ├── unslop-and-writing-rules.md    # unslop, technical-writing and /bro
│           ├── harness-and-management.md      # Seven layers, trust, Grove, blind comparisons
│           └── evolution-protocol.md          # Daily updates and size limits
└── bot/
    ├── SOUL.md                                # Bot identity and limits
    ├── daily-evolution-prompt.md              # Full daily task prompt
    └── setup-prompt.md                        # Standalone installation and setup prompt
```

---

## English Summary

**`poteto-distilled`** distills Lauren Tan's (`@poteto`) AI prompting methodology, `pstack` engineering discipline, and authentic X writing voice (quantified from 250 real `@poteto` X posts) into a lean, modular agent skill plus a self-evolving Orca Bot blueprint.

- **Install:** `npx skills add DeaglePC/poteto-distilled`
- **Modes:** (A) Prompt architect & clinic (`in-your-own-words`, `reframe`, `sharpen`, delusional 100x prompts with verification guardrails, speedpainting max-entropy prototyping, overnight contracts, 24 steering principles); (B) `@poteto` X voice writing & `unslop` editing (English & Chinese); (C) 7-layer deterministic harness & agent management; (D) Daily incremental self-evolution protocol with anti-bloat caps.
- **License:** MIT. Unofficial community distillation; credit for original methodologies belongs to Lauren Tan (`@poteto`).
