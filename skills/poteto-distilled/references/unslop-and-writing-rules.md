# Editing, technical writing and plain language checklists from pstack

## 1. Apply `unslop` before publishing or delivering

1. **Cut empty trailing phrases.** Examples include "highlighting...", "ensuring..." and Chinese equivalents of "thereby achieving" or "further improving".
2. **Remove vague attribution.** Replace "experts believe" or "industry consensus" with a source or cut it.
3. **Remove empty AI vocabulary.** In English avoid `additionally, crucial, delve, enhance, foster, landscape, pivotal, showcase, testament, underscore, vibrant`. Chinese examples translate as empowerment, levers, paradigms, underlying logic, overwhelming advantages, closed ecosystems and deep dives.
4. **Use plain verbs.** Choose "is", "has" and "use" over "serves as", "stands as", "boasts", "utilize" and "leverage".
5. **Cut "not just X, but Y".** State the conclusion directly.
6. **Avoid forced triples.** List as many points as you have.
7. **Use one name per thing.** Keep terms consistent throughout.
8. **Avoid fake ranges.** Use `from X to Y` only for points on one real scale.
9. **No dashes.** Replace em dashes, en dashes and hyphens used as dashes with periods or commas.
10. **Reserve colons for lists and examples.** Never use one as a connective.
11. **Use bold sparingly.** Skip automatic bold on proper nouns and repetitive labels like "**Performance:** Performance improved..."
12. **Skip decorative emoji** and formulaic curly quotes.
13. **Cut customer service formulas and flattering openings.** Drop "Great question!", "Of course!", "Hope this helps!" and "Let me know if you have any questions!" Give the answer.
14. **Cut filler.** Shorten "in order to" to "to". Delete "it's worth noting" and "it should be pointed out".
15. **Use at most one hedge** such as "may" in the entire piece.
16. **Avoid lofty conclusions.** End with a concrete plan, action or fact.
17. **Avoid abstract metaphors.** Replace `substrate, wedge, vector, nexus, primitive, harness, surface, scaffolding, paradigm, ratchet, north star, flywheel` with plain terms unless naming the actual tool or object.
18. **Describe what it does.** Give the mechanism or numbers. Delete any sentence you could paste unchanged into an unrelated project.
19. **One thought per sentence.** Split any sentence that requires a second reading.
20. **Use active voice.** Name the person or system doing the work.
21. **Cut weak adverbs** such as "greatly", "significantly" and "very". Use a precise verb or give a number.

---

## 2. Add `technical-writing` for documentation, READMEs, PRs and proposals

**A tired engineer should understand the document on the first read.**

1. **Choose one Diátaxis mode per document.**
   - **Tutorial.** Give each step a visible result. Limit explanations to one sentence and a link.
   - **How-to.** Assume basic competence. Name the task and give only the steps.
   - **Reference.** Stay concise, factual and neutral. Follow the structure of the subject.
   - **Explanation.** Cover context, tradeoffs, constraints and alternatives. **Only this mode allows personal opinions.**
2. **Write precise instructions.** Put conditions and warnings before actions. Cover common cases first. Name files, symbols and commands. Avoid "just", "easily" and "quickly" in steps.
3. **Remove ambiguity.** Give every "it", "this" and "which" a single clear referent. Avoid using "this" to point to a whole paragraph.

---

## 3. Use `/bro` to simplify complex replies

> Original wording: `Restate your last message. Stop using jargon and speak coherently. State it more simply and concisely, like one human talking to another.`

- Remove jargon, hashes, internal labels and process details that don't affect decisions.
- Lead with **what changed for the user**. Say "The tests passed" instead of "The CI pipeline is green".
- Read it aloud. It should sound like a colleague explaining it beside you.
