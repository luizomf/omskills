#!/usr/bin/env python3
"""Validate the omskills catalog, manifests, and Markdown links."""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFESTS = [
    ROOT / ".codex-plugin/plugin.json",
    ROOT / ".claude-plugin/plugin.json",
]
# Fenced blocks hold templates for consuming repositories, not live links.
FENCE = re.compile(r"(?ms)^```[^\n]*\n.*?^```[ \t]*$")
LINK = re.compile(r"\]\(([^)\s]+)\)")
INSTALL_HINT = (
    "skills are installed as flat sibling links, so a skill file may link only "
    "inside its own folder (./FILE.md) or to a sibling skill (../<name>/SKILL.md)"
)


def fail(message: str) -> None:
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def frontmatter_name(skill_file: Path) -> str:
    match = re.match(r"\A---\n(.*?)\n---", skill_file.read_text(), re.DOTALL)
    if not match:
        fail(f"missing frontmatter: {skill_file.relative_to(ROOT)}")
    name = re.search(r"(?m)^name:\s*['\"]?([^'\"\n]+)", match.group(1))
    if not name:
        fail(f"missing frontmatter name: {skill_file.relative_to(ROOT)}")
    return name.group(1).strip()


def relative_links(markdown_file: Path) -> list[str]:
    prose = FENCE.sub("", markdown_file.read_text())
    links = []
    for match in LINK.finditer(prose):
        target = match.group(1).split("#", 1)[0]
        if not target or re.match(r"^[a-z][a-z0-9+.-]*:", target):
            continue
        links.append(target)
    return links


def skill_link_target(skills_dir: Path, markdown_file: Path, reference: str) -> Path:
    """Resolve a link lexically, the way an installed flat copy sees it.

    The result is the same file whether the skill folder is read in place or
    through a symlink in a harness's skills directory.
    """
    if os.path.isabs(reference):
        raise ValueError(f"absolute link; {INSTALL_HINT}")
    target = Path(os.path.normpath(markdown_file.parent / reference))
    try:
        parts = target.relative_to(skills_dir).parts
    except ValueError:
        raise ValueError(f"link leaves skills/; {INSTALL_HINT}") from None
    if len(parts) < 2:
        raise ValueError(f"link to the skills/ folder itself; {INSTALL_HINT}")
    if not target.is_file():
        raise ValueError("missing link target")
    return target


def main() -> None:
    manifests = [json.loads(path.read_text()) for path in MANIFESTS]
    if manifests[0] != manifests[1]:
        fail("Codex and Claude plugin manifests differ")
    entries = manifests[0].get("skills", [])
    if len(entries) != len(set(entries)):
        fail("plugin manifest contains duplicate skill paths")

    skills_dir = ROOT / "skills"
    names = []
    for entry in entries:
        relative = Path(entry.removeprefix("./"))
        if len(relative.parts) != 2 or relative.parts[0] != "skills":
            fail(f"manifest path must be ./skills/<name>: {entry}")
        skill_file = ROOT / relative / "SKILL.md"
        if not skill_file.is_file():
            fail(f"missing skill file: {skill_file.relative_to(ROOT)}")
        if frontmatter_name(skill_file) != relative.name:
            fail(f"frontmatter name does not match directory: {entry}")
        names.append(relative.name)

    on_disk = {path.name for path in skills_dir.iterdir() if path.is_dir()}
    if on_disk != set(names):
        fail(
            "skills/ folders and the manifest differ: "
            f"only on disk {sorted(on_disk - set(names))}, "
            f"only in manifest {sorted(set(names) - on_disk)}"
        )

    readme = (ROOT / "README.md").read_text()
    documented = re.findall(r"\(\./skills/([^/)]+)/SKILL\.md\)", readme)
    if sorted(documented) != sorted(names):
        fail("README.md must link every manifest skill exactly once")

    for markdown_file in sorted(skills_dir.rglob("*.md")):
        for reference in relative_links(markdown_file):
            try:
                skill_link_target(skills_dir, markdown_file, reference)
            except ValueError as error:
                fail(f"{error}: {markdown_file.relative_to(ROOT)} -> {reference}")

    docs = [ROOT / name for name in ("README.md", "AGENTS.md", "CONTEXT.md")]
    docs += sorted((ROOT / "docs").rglob("*.md"))
    for markdown_file in docs:
        for reference in relative_links(markdown_file):
            if not (markdown_file.parent / reference).exists():
                fail(f"missing link target: {markdown_file.relative_to(ROOT)} -> {reference}")

    print(f"catalog ok: {len(names)} skills")


if __name__ == "__main__":
    main()
