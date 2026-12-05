#!/usr/bin/env python3
"""Regenerate the Gemini CLI extension's copies from the Claude plugins (the source of truth).

Gemini CLI installs an extension from a repository's root, so the root holds copies of the plugins' skills and
commands. Edit plugins/*/skills and plugins/*/commands, then run this. `--check` exits 1 if a copy is stale (CI).
Codex reads plugins/katy and plugins/fst directly; it needs no copies.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = {"katy-forecast": "plugins/katy/skills/katy-forecast/SKILL.md",
          "fst-read": "plugins/fst/skills/fst-read/SKILL.md"}
COMMANDS = {"katy": "plugins/katy/commands/katy.md", "fst": "plugins/fst/commands/fst.md"}


def command_toml(src: str) -> str:
    text = (ROOT / src).read_text()
    m = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not m:
        raise SystemExit(f"{src}: no front matter")
    desc = re.search(r"^description: (.*)$", m.group(1), re.M)
    if not desc:
        raise SystemExit(f"{src}: no description")
    body = m.group(2).strip().replace("$ARGUMENTS", "{{args}}")
    if '"""' in body or '"' in desc.group(1):
        raise SystemExit(f"{src}: quotes would break the TOML")
    return (f"# Generated from {src} by scripts/sync_ports.py. Edit the source, then run the script.\n"
            f'description = "{desc.group(1)}"\nprompt = """\n{body}\n"""\n')


def targets() -> dict[Path, str]:
    out = {ROOT / "skills" / name / "SKILL.md": (ROOT / src).read_text() for name, src in SKILLS.items()}
    out.update({ROOT / "commands" / f"{name}.toml": command_toml(src) for name, src in COMMANDS.items()})
    return out


def main() -> int:
    check = "--check" in sys.argv[1:]
    stale = []
    for path, want in targets().items():
        if path.exists() and path.read_text() == want:
            continue
        stale.append(path.relative_to(ROOT))
        if not check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(want)
    if check and stale:
        print("Stale Gemini copies (run python3 scripts/sync_ports.py):", *stale, sep="\n  ")
        return 1
    print("updated: " + ", ".join(map(str, stale)) if stale else "Gemini copies are current.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
