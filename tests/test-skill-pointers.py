#!/usr/bin/env python3
"""Skill links must resolve on their own in an installed copy.

Harnesses read skills through flat symlinks (~/.claude/skills/<name> ->
repo/skills/<name>). An agent follows a relative link from the path it loaded,
without resolving symlinks first, so every link must reach the same file both
ways. This guard replaced a per-skill "resolve the physical path first" ritual.
"""

import importlib.util
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent.parent
SPEC = importlib.util.spec_from_file_location("catalog", ROOT / "scripts/check-catalog.py")
catalog = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(catalog)


class InstalledLinksTest(unittest.TestCase):
    def test_every_link_resolves_the_same_through_the_install(self):
        with tempfile.TemporaryDirectory(prefix="omskills-install-") as dest:
            env = dict(os.environ, OMSKILLS_DEST=dest)
            subprocess.run(
                [str(ROOT / "scripts/link-skills.sh")],
                env=env, check=True, capture_output=True,
            )
            checked = 0
            for name in sorted(os.listdir(dest)):
                installed = Path(dest) / name
                if not installed.is_symlink():
                    continue
                for directory, _, files in os.walk(installed):
                    for file in files:
                        if not file.endswith(".md"):
                            continue
                        loaded = Path(directory) / file
                        for reference in catalog.relative_links(loaded):
                            lexical = os.path.normpath(loaded.parent / reference)
                            physical = loaded.resolve().parent / reference
                            with self.subTest(file=str(loaded), link=reference):
                                self.assertTrue(
                                    os.path.isfile(lexical),
                                    f"{reference} does not resolve from the installed "
                                    f"copy; {catalog.INSTALL_HINT}",
                                )
                                self.assertEqual(
                                    os.path.realpath(lexical), os.path.realpath(physical)
                                )
                            checked += 1
            self.assertGreater(checked, 0)


class SkillLinkRuleTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="omskills-links-")
        self.addCleanup(temp.cleanup)
        self.skills = Path(temp.name) / "skills"
        self.source = self.skills / "caller/SKILL.md"
        self.sibling = self.skills / "callee/SKILL.md"
        for path in (self.source, self.sibling):
            path.parent.mkdir(parents=True)
            path.write_text("# skill\n")

    def target(self, reference):
        return catalog.skill_link_target(self.skills, self.source, reference)

    def test_sibling_and_bundled_links_pass(self):
        (self.source.parent / "DETAILS.md").write_text("# details\n")
        self.assertEqual(self.target("../callee/SKILL.md"), self.sibling)
        self.assertEqual(self.target("./DETAILS.md"), self.source.parent / "DETAILS.md")

    def test_bucket_style_link_rejected_with_hint(self):
        with self.assertRaisesRegex(ValueError, "sibling skill"):
            self.target("../../productivity/callee/SKILL.md")

    def test_absolute_and_missing_rejected(self):
        with self.assertRaisesRegex(ValueError, "absolute"):
            self.target(str(self.sibling))
        with self.assertRaisesRegex(ValueError, "missing"):
            self.target("../absent/SKILL.md")

    def test_fenced_templates_are_ignored(self):
        self.source.write_text("```md\n[x](../../outside.md)\n```\n[y](../callee/SKILL.md)\n")
        self.assertEqual(catalog.relative_links(self.source), ["../callee/SKILL.md"])


if __name__ == "__main__":
    unittest.main()
