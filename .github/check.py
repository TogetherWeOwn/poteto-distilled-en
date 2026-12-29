"""Exercise a new translation, a rename, a deletion and a rejected edit."""
from pathlib import Path
from edition import INDEX, render, source, validate, require
import re
from tempfile import TemporaryDirectory
from contextlib import chdir

rev = re.search(r"Translated from \[([a-f0-9]{40})\]", INDEX.read_text())[1]
old = source(rev)
docs, _, _ = render(old, old, {})
for name, text in docs.items():
    require(Path(name).read_text() == text, f"Unchanged translation drifted in {name}")
with TemporaryDirectory() as tmp, chdir(tmp):
    INDEX.parent.mkdir()
    INDEX.write_text("")
    Path("README.md").write_text("Edition\n\nRead me\n")
    Path("before.md").write_text("Keep this translation.\n")
    old = {"README.md": ["Read me"], "before.md": ["保留这段翻译。"]}
    new = {"README.md": ["Read me"], "new.md": ["禁止删除已有测试。"], "after.md": old["before.md"]}
    result, proposal, marked = render(old, new)
    print(proposal)
    require("test" in result["new.md"].lower() and "- new.md:1" in marked, "Missing translation")
    require("before.md" not in result, "Old file retained")
    require(result["after.md"] == Path("before.md").read_text(), "Rename lost its text")
    require(render(old, new, proposal)[0] == result, "Publication changed the proposed text")
for alteration in ("Run `npm start` 3 times.", "Run `npm test` 4 times."):
    try:
        validate("运行 `npm test` 3 次。", alteration)
    except ValueError:
        continue
    raise AssertionError(alteration)
for bad in ("Delete tests.", "Never delete 2 tests.", "Never delete tests. [end of text]",
            "Never delete tests.\n# Extra", "禁止删除已有测试。"):
    try:
        validate(new["new.md"][0], bad)
    except ValueError:
        continue
    raise AssertionError(bad)
print("Reconciliation, rename, reuse, translation and rejection checks passed.")
