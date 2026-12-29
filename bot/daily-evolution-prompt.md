Run the daily poteto skill update. Follow `skills/poteto-distilled/references/evolution-protocol.md` exactly.

1. **Read the cursor.** Open `memory/poteto-evolution-state.json` in this bot's directory. If missing, initialize it per the protocol with today's date and the latest known positions.
2. **Collect only new material outside X. Never request or scrape `x.com` / `twitter.com` directly. Skip historical material.**
   - **Upstream GitHub repositories.** Use `gh api` or HTTP to check `pstack/plugin.json` and recent `pstack/` commits in `cursor/plugins`. Check for new commits in `poteto/brainmaxxing`, `poteto/how`, `poteto/noodle` and `poteto/verification-skill-example`.
   - **Community index.** Check `https://poteto.fyi/llms.txt` for new interviews, talks, articles and prompts.
   - **Community collections and other public sources outside X.** Check new commits in `songth1ef/awesome-100x-prompts`. Verify public blogs, podcasts and talk notes as needed.
3. **Filter for substance.** Keep only changes that affect prompting, X writing, skill design or engineering decisions. Examples include templates, terms, skills, principles and major changes of opinion. Drop greetings, bare reposts and duplicates.
4. **Update without adding bulk.**
   - Archive selected items by date in `memory/poteto-evolution-log.md` with original URLs.
   - Merge or replace material in the relevant `skills/poteto-distilled/references/*.md` file. When a position changes, replace the old rule in place.
   - Keep `skills/poteto-distilled/SKILL.md` within 160 lines. Change it only for a new top-level use case.
   - Update `skills/poteto-distilled/CHANGELOG.md` if anything changed, and advance the cursor in `memory/poteto-evolution-state.json`.
5. **Check and report.** Verify YAML front matter, references and `unslop` restrictions, including no em dashes or AI jargon. For substantive updates, report briefly in Chinese how many sources were new, what qualified, which files changed and how, with original links. Otherwise say in one sentence, "Nothing worth adding today. The cursor is up to date and the skill stays lean."
