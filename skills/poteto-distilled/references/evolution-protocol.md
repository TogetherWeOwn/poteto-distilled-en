# Daily incremental updates to the skill

Apply Lauren Tan's techniques for keeping `brainmaxxing` (`/reflect` and `/meditate`) and `pstack` (`/no-prose`) lean as you update `poteto-distilled`.

---

## 1. Track what you've seen in `evolution-state.json`

Read state first on every run. The default is `state/evolution-state.json` in the knowledge base or `memory/poteto-evolution-state.json` in the bot directory. Save cursors to avoid fetching the same material twice.

```json
{
  "last_run_at": "2026-12-17T11:25:00+08:00",
  "last_seen_x_id": "2133112995723292804",
  "last_seen_x_datetime": "2026-12-16T08:12:24.000Z",
  "last_seen_pstack_version": "0.15.51",
  "last_seen_pstack_sha": "",
  "last_seen_poteto_fyi_count": 57,
  "evolution_runs": 1,
  "seen_x_ids": []
}
```

---

## 2. Check only new material outside X each day

> Never request, open or scrape `x.com` or `twitter.com` directly by any method, including browser automation, curl or third-party X APIs. Use only the following public sources outside X. Retain the old `seen_x_ids` field in `evolution-state.json` for archive compatibility and skip it during checks.

1. **Upstream GitHub repositories**
   - Check the version in `pstack/plugin.json` and recent `pstack/` commits in `cursor/plugins`. Fetch new or changed skills and principles only when the version or `sha` changes.
   - Also check `poteto/brainmaxxing`, `poteto/how`, `poteto/noodle` and `poteto/verification-skill-example` for new commits.
2. **Curated community index**
   - Check `https://poteto.fyi/llms.txt` for new interview and talk notes, articles or prompts, including useful items the community has archived elsewhere.
3. **Community prompt collections and other public sources outside X**
   - Check community repositories such as `songth1ef/awesome-100x-prompts` for new commits.
   - Check public technical blogs, podcasts and YouTube talk notes as needed. Verify material before including it.

---

## 3. Decide what deserves inclusion

An item must meet at least one of these criteria.
- **New prompting method or original template.** A reusable prompt structure or steering phrase.
- **New professional term.** A term that makes requests more precise. Include a plain definition and usage.
- **New skill, principle or reversal.** For example, pstack adds or retires a skill, or Lauren reconsiders an earlier practice such as adversarial review.
- **New evidence about style.** A distinct new post format, a frequent new analogy or a shift in expression.

**Discard** greetings, reposts without comment, restatements of existing material and third-party rumors without primary evidence.

---

## 4. Merge or replace material to control growth

1. **Archive the original additions first.** Append selected items to the local knowledge base log by date with original URLs and timestamps.
2. **Edit the relevant file.**
   - Prompts, terms and pitfalls belong in `references/prompt-patterns.md`.
   - X writing patterns and examples belong in `references/x-voice-playbook.md`.
   - Writing and editing rules belong in `references/unslop-and-writing-rules.md`.
   - New pstack skills, agent tools and management methods belong in `references/harness-and-management.md`.
3. **Replace outdated views.** If Lauren changes her mind, **revise the old entry in place and date it**. Remove contradictory guidance.
4. **Enforce the size limit.** Keep `SKILL.md` within **160 lines**. Edit it only for a new top-level use case or mode.
5. **Log changes.** After a real change, add one to three dated lines to `CHANGELOG.md` with original links. Advance the `evolution-state.json` cursor.

---

## 5. Verify and report

- **Check structure.** Validate the YAML front matter in `SKILL.md`, all `references/*.md` paths and the absence of new words banned by `unslop` or em dashes.
- **Report briefly.**
  - For a substantive update, give the number of new sources, number of selected items, files edited and specific changes with original links.
  - Otherwise say "Today's check found nothing worth changing in the skill. The cursor is up to date." Never edit just to show activity.
