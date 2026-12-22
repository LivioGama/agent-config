#!/usr/bin/env python3
"""Concatenate ~/.agent-config/rules/*.md into one instruction file.

Usage: render-agents-md.py CONFIG_ROOT [TOOL]

A rule's front matter may name `targets: ["devin"]`. Without TOOL, only rules for every tool are
included (no `targets`, or "*"). With TOOL (claude, codex, devin, cursor, gemini), that tool's own
rules are included too.
"""
import pathlib
import re
import sys

HEADER = ("# Agent Conventions\n\n"
          "_Single source of truth. Edit `~/.agent-config/rules/*.md`, then run `build-agent-config`._\n")
# front matter uses rulesync's target names
ALIASES = {
    "claude": {"claude", "claudecode"},
    "codex": {"codex", "codexcli"},
    "cursor": {"cursor"},
    "devin": {"devin"},
    "gemini": {"gemini", "geminicli", "antigravity-cli", "antigravity-ide"},
}


def split_front_matter(text):
    match = re.match(r"---\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n|\Z)", text, re.S)
    return (match.group(1), text[match.end():].lstrip()) if match else ("", text)


def targets(front_matter):
    match = re.search(r"^targets:[ \t]*(.*(?:\n[ \t]*-[ \t].*)*)", front_matter, re.M)
    return set(re.findall(r"\*|[\w-]*\w", match.group(1))) if match else {"*"}


def render(config_root, tool=None):
    parts = [HEADER]
    for path in sorted(pathlib.Path(config_root, "rules").glob("*.md")):
        front_matter, body = split_front_matter(path.read_text())
        wanted = targets(front_matter)
        if not wanted or "*" in wanted or wanted & ALIASES.get(tool, set()):
            parts.append(body.rstrip())
    return "\n\n".join(parts) + "\n"


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3) or (len(sys.argv) == 3 and sys.argv[2] not in ALIASES):
        sys.exit(__doc__)
    sys.stdout.write(render(*sys.argv[1:]))
