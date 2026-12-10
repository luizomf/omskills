# Working on omskills

> **Public repository.** Code, commits, issues and PRs here are public: keep
> secrets, credentials, private IPs or paths, host names, and personal context
> out of them.

Agent skills, docs and helper scripts, not an application. Deliver by
committing and pushing to `origin/main`; no branch or PR needed. Force-push,
history rewrites, releases and visibility changes stay with the owner: they
change what the public sees.

Adopt upstream ideas ([mattpocock/skills](https://github.com/mattpocock/skills))
one at a time, not by wholesale sync.

## Layout

- `skills/<name>/SKILL.md`: one folder per skill, flat. Harnesses install them
  as sibling symlinks, so a skill links only to its own files (`./FILE.md`) or
  to a sibling (`../<name>/SKILL.md`); `scripts/check-catalog.py` rejects
  anything else.
- `.codex-plugin/plugin.json` and `.claude-plugin/plugin.json`: identical
  manifests listing every skill. Every skill folder is in both and in the
  README's Skills list.
- `scripts/link-skills.sh`: links the manifest into the harness skill dirs and
  removes links of dropped skills. After adding, renaming or dropping a skill,
  rerun it on every machine that uses these skills.
- `CONTEXT.md` and `docs/adr/`: domain vocabulary and design decisions.
- `docs/agents/`: this repository's own tracker and label config.

Renaming a skill means the folder, frontmatter `name`, manifests, README and
every reference together. Whether a skill is discoverable is your call, no
sign-off needed: set `disable-model-invocation: true` when it shouldn't fire on
its own (voice, for example).

## Checks

All four run in CI; run them before pushing:

```sh
./scripts/check-catalog.py
python3 -B tests/test-skill-pointers.py
python3 -B tests/test-html-report.py
./tests/test-link-skills.sh
```

For edited skill or instruction text, run a comprehension test as in
[prompt-comprehension-audits](skills/prompt-comprehension-audits/SKILL.md).
