"""Exercise a new translation, a rename, a deletion and a rejected edit."""
from pathlib import Path
from edition import INDEX, render, source, validate, require
import re

rev = re.search(r"Translated from \[([a-f0-9]{40})\]", INDEX.read_text())[1]
old = source(rev)
docs, _, _ = render(old, old, {})
for name, text in docs.items():
    require(Path(name).read_text() == text, f"Unchanged translation drifted in {name}")
new = dict(old)
new["new.md"] = ["禁止删除已有测试。", *old["bot/SOUL.md"][:1]]
new["other.md"] = new.pop("bot/daily-evolution-prompt.md")
result, proposal, marked = render(old, new)
print(proposal)
require("test" in result["new.md"].lower() and "- new.md:1" in marked, "Missing translation")
require("bot/daily-evolution-prompt.md" not in result, "Old file retained")
require(result["other.md"] == docs["bot/daily-evolution-prompt.md"], "Rename lost its text")
require(render(old, new, proposal)[0] == result, "Publication changed the proposed text")
for bad in ("Delete tests.", "Never delete 2 tests.", "Never delete tests. [end of text]",
            "Never delete tests.\n# Extra", "禁止删除已有测试。"):
    try:
        validate(new["new.md"][0], bad)
    except ValueError:
        continue
    raise AssertionError(bad)
print("Reconciliation, rename, reuse, translation and rejection checks passed.")
