---
name: write-a-skill
description:
  Create or edit agent skills with SKILL.md, progressive disclosure, and
  bundled resources. Use when writing a new skill or pruning an existing one.
---

# Write a Skill

A good skill makes repeated runs follow the same process. It holds what a
capable model wouldn't know on its own: the workflow, the facts, the
templates, the agreements. Generic good practice doesn't need writing down.

## Layout

```text
skill-name/
  SKILL.md        # frontmatter + what every run needs
  REFERENCE.md    # optional: material only some branches need
  scripts/        # optional: deterministic helpers
```

```md
---
name: skill-name            # matches the folder
description: Capability first. Use when <trigger>; when <other trigger>.
disable-model-invocation: true   # only for user-invoked skills
---
```

## Description = discovery

The description is all the model sees before loading the skill (up to 1024
characters). Lead with a verb naming the capability, then one trigger per
distinct situation that should select it; collapse synonyms. A skill the user
always invokes by name gets `disable-model-invocation: true` and a plain
capability summary, which keeps it out of every session's context. The choice
is yours, no sign-off needed: pick by how the skill gets used, and make it
discoverable when agents need to find it on their own.

## Body

- Ordered steps the run needs stay in `SKILL.md`, each ending in something
  checkable ("every changed model is accounted for").
- Reference only some branches need moves to `./REFERENCE.md` (or similar),
  linked with the condition for reading it. Link directly; no chains of
  references.
- Another skill is linked as `../<name>/SKILL.md`. Skills install as flat
  sibling folders, so only those two link shapes resolve from an installed
  copy.
- Add a script when the operation is deterministic, would otherwise be
  regenerated each run, or needs careful error handling.
- One concept, one term, defined once.

## Prune

Read it sentence by sentence and delete any sentence whose removal wouldn't
change what an agent does. Say what to do rather than what to avoid; keep a
prohibition only for a hard limit, paired with the alternative and its
reason. Watch for leftovers from old versions, duplicated rules and sprawl.
Split a skill only when part of it needs its own trigger.

## Check

Run a comprehension test: a fresh model with no tools reads only the skill
and answers the questions a real user of it would ask
([prompt-comprehension-audits](../prompt-comprehension-audits/SKILL.md)). Fix
what it misreads.

In this repository, a new skill also goes in both plugin manifests and the
README, and `./scripts/check-catalog.py` plus the tests must pass. Then
`./scripts/link-skills.sh` links it into the harness skill folders
(`~/.agents/skills`, `~/.claude/skills`, `~/.pi/agent/skills`).
