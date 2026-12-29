"""Reconcile a pinned English edition against an upstream Git tree of documents."""
from datetime import datetime, timezone
import json
import re
import subprocess
import sys
from pathlib import Path

from english import translate

ORIGIN = "https://github.com/DeaglePC/poteto-distilled"
INDEX = Path(".github/EDITION.md")
HAN = re.compile(r"[\u3400-\u9fff]")
PROTECTED = re.compile(r"https?://[^\s`<>）)。，、]+|(?<![a-zA-Z])\d+(?:\.\d+)*%?|\x60[^\x60]+\x60")
SEED = "c6d5c43c1f6aa9cd21dbc2a3385f5f15ef9bafad"


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def git(*args):
    return subprocess.check_output(["git", *args]).decode()


def source(revision):
    require(re.fullmatch("[a-f0-9]{40}", revision), "Invalid revision")
    subprocess.run(["git", "fetch", "--no-tags", "--depth=1", ORIGIN, revision], check=True)
    docs = {}
    for entry in git("ls-tree", "-r", "-z", revision).split("\0"):
        if not entry:
            continue
        meta, name = entry.split("\t", 1)
        if name == "LICENSE":
            require(git("cat-file", "blob", meta.split()[2]) == Path(name).read_text(),
                    "License changed. Check publication terms first.")
            continue
        require(meta.startswith("100644 blob ") and
                re.fullmatch(r"(?:[\w][\w .-]*/)*[\w][\w .-]*\.(?:md|txt|mdx)", name, re.I)
                and name.isascii() and all(p.upper() not in {"AGENTS.MD", "CLAUDE.MD", "GEMINI.MD"}
                                           for p in name.split("/")),
                f"Review new upstream path or format: {name!r}")
        docs[name] = git("cat-file", "blob", meta.split()[2]).splitlines()
    require("LICENSE" in git("ls-tree", "--name-only", revision).splitlines(), "Missing license")
    require("README.md" in docs and "skills/poteto-distilled/SKILL.md" in docs, "Missing entry point")
    return docs


def literals(line):
    return sorted(item for item in PROTECTED.findall(line) if not HAN.search(item))


def validate(src, dst):
    require(bool(dst.strip()) and not HAN.search(dst) and "[end of text]" not in dst
            and len(dst.splitlines()) == 1, "Missing or incomplete translation")
    require(literals(src) == literals(dst), "Code, numbers or URLs changed")
    for marker in ("|", "`", "**", "](", "<", ">"):
        require(src.count(marker) == dst.count(marker), "Markdown structure changed")
    prefix = re.match(r"^\s*(?:#+ |[-*] |\d+\. |> |\|)?", src)[0]
    require(dst.startswith(prefix), "Lost Markdown prefix")
    if re.search("禁止|严禁|不得|绝不|不要|不准", src):
        require(re.search(r"\b(no|never|not|avoid|ban\w*|prohibit\w*|forbid\w*|without|cannot|mustn't|don't)\b",
                          dst, re.I), "Possible lost prohibition")


def render(old, new, proposed=None):
    memory = {}
    marked = set(INDEX.read_text().splitlines())
    banner = Path("README.md").read_text().splitlines()[:2]
    for name, lines in old.items():
        current = Path(name).read_text().splitlines()[2 if name == "README.md" else 0:]
        require(len(lines) == len(current), f"Source alignment changed in {name}")
        for pos, (src, dst) in enumerate(zip(lines, current), 1):
            require(bool(src.strip()) == bool(dst.strip()) and not HAN.search(dst), f"{name}:{pos}")
            if f"- {name}:{pos}" in marked:
                validate(src, dst)
            memory.setdefault(src, (dst, f"- {name}:{pos}" in marked))
    output, changes, machine = {}, {}, []
    for name, lines in new.items():
        translated = []
        for pos, line in enumerate(lines, 1):
            if line not in memory:
                if HAN.search(line):
                    key = f"{name}:{pos}"
                    if proposed is None:
                        value = line[:len(line)-len(line.lstrip())] + translate(line.strip())
                    else:
                        value = proposed[key]
                    validate(line, value)
                    changes[key] = value
                    memory[line] = value, True
                else:
                    memory[line] = line, False
            value, automatic = memory[line]
            translated.append(value)
            if automatic:
                machine.append(f"- {name}:{pos}")
        if name == "README.md":
            translated = banner + translated
        output[name] = "\n".join(translated) + "\n"
    for name, body in output.items():
        for dest in re.findall(r"\]\(([^)#\s]+)", body):
            if not dest.startswith(("https://", "http://", "mailto:")):
                target = (Path(name).parent / dest).resolve().relative_to(Path.cwd()).as_posix()
                require(target in output or target in ("LICENSE", str(INDEX)) or
                        any(p.startswith(target + "/") for p in output), f"Broken link in {name}")
    return output, changes, machine


def publish(old, output, revision, machine):
    for name, text in output.items():
        path = Path(name)
        require(name in old or not path.exists(), "Local path collision")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    for name in old.keys() - output.keys():
        Path(name).unlink()
    INDEX.write_text(f"""# English edition

Translated from [{revision}]({ORIGIN}/tree/{revision}).

[See newer upstream changes]({ORIGIN}/compare/{revision}...main) · [Check GitHub Actions](https://github.com/TogetherWeOwn/poteto-distilled-en/actions/workflows/english.yml)

This unofficial translation preserves the original license, examples, Chinese defaults and attribution. Statistics and biographical claims come from DeaglePC. Chinese examples appear in English. The setup commands target the original project. For the English files, copy [the translated folder](../skills/poteto-distilled/) manually. Review third-party instructions before using them.

Last full check: {datetime.now(timezone.utc):%Y-%m} UTC. The workflow rechecks source alignment, links, a sample translation, renames and rejected output each month even if the source stays unchanged.

## Updates

GitHub Actions checks the upstream default branch every 15 minutes. Schedules can slip. A run uses the latest snapshot, including additions, renames and removals. A quiet run skips the translation download. Run the workflow manually to recheck the edition.

The starting translation covers [the December 29 edition]({ORIGIN}/tree/{SEED}). Unchanged lines keep their English text. A read-only job translates new Chinese lines locally with [Qwen3 4B Instruct](https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-GGUF) and [llama.cpp](https://github.com/ggml-org/llama.cpp). No hosted inference or login is involved. A separate job rebuilds the documents and checks the proposed lines before committing.

Checks catch formatting errors, altered literals and some lost prohibitions. They cannot guarantee meaning. A failed check, changed license or unsupported file type leaves the previous edition in place. Inspect the failed run and compare the source before relying on an instruction. GitHub may suspend scheduled runs after 60 days without repository activity.

## Automatic translations by upstream file and line

{chr(10).join(machine) or "None since the starting translation."}
""")
    subprocess.run(["git", "add", "--", str(INDEX), *sorted(old.keys() | output.keys())], check=True)


if __name__ == "__main__":
    mode, revision, file = sys.argv[1:]
    previous = re.search(r"Translated from \[([a-f0-9]{40})\]", INDEX.read_text())[1]
    old = source(previous)
    new = old if previous == revision else source(revision)
    proposal = json.loads(Path(file).read_text()) if mode == "publish" else None
    output, changes, machine = render(old, new, proposal)
    print(f"{len(output)} documents, {len(changes)} newly translated lines")
    if mode == "publish":
        require(changes == proposal, "Unexpected proposed changes")
        publish(old, output, revision, machine)
    else:
        Path(file).write_text(json.dumps(changes))
