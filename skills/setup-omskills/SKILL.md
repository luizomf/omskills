---
name: setup-omskills
description:
  Configure repository instructions, issue-tracker operations, triage-label
  mappings, and domain-doc locations. Use when tracker-backed planning or
  delivery lacks the required repository configuration.
---

# Setup Omskills

Give a repository what the tracker-backed skills read: where issues live, the
triage label names, and where domain docs are. Write it and create the
missing labels without waiting for approval (config and labels are cheap to
change), then report what you did. Existing configuration and labels win over
the defaults below; a rerun fills gaps and changes nothing that's already set.

## Inspect

Look at what exists: `git remote -v`; root `AGENTS.md`, `CLAUDE.md`,
`GEMINI.md`, `CODEX.md` and any `## Agent skills` block in them; `CONTEXT.md`,
`CONTEXT-MAP.md`, `docs/adr/`; `docs/agents/` from an earlier setup;
`.scratch/` (a local Markdown tracker); monorepo signs (`pnpm-workspace.yaml`,
`workspaces` in `package.json`, `packages/*` with their own `src/`).

## Decide

- **Tracker:** GitHub when a remote points there (`gh`), GitLab for
  `gitlab.com` or a self-hosted GitLab (`glab`), local Markdown when
  `.scratch/` already holds tickets. Ask the user only when no remote or
  convention decides it, or two equally plausible targets compete. For Jira,
  Linear and the like, ask for the workflow in a paragraph and record it as
  prose. External PRs/MRs as a request surface: off.
- **Triage labels** (when [triage](../triage/SKILL.md) is installed): map the
  categories `bug`, `enhancement` and the states `needs-triage`, `needs-info`,
  `ready-for-agent`, `ready-for-human`, `wontfix` to existing labels with the
  same meaning, or to the role name itself.
- **Domain docs:** keep an existing layout. Otherwise single-context (root
  `CONTEXT.md` and `docs/adr/`); multi-context (`CONTEXT-MAP.md` pointing to
  one `CONTEXT.md` per package) when it's clearly a monorepo.

## Write

Instruction file: `AGENTS.md` if it exists or nothing does; otherwise the
repository's existing canonical file (when `CLAUDE.md` links to `AGENTS.md`,
that's `AGENTS.md`). Add or update this block, leaving the rest of the file
alone:

```markdown
## Agent skills

### Issue tracker

[one line on where issues live]. See `docs/agents/issue-tracker.md`.

### Triage labels

[one line on the label vocabulary]. See `docs/agents/triage-labels.md`.

### Domain docs

[single-context or multi-context]. See `docs/agents/domain.md`.
```

Then the files under `docs/agents/`, seeded from these templates (keep an
existing file and add only what's missing):

- `issue-tracker.md`: [GitHub](./issue-tracker-github.md),
  [GitLab](./issue-tracker-gitlab.md) or [local](./issue-tracker-local.md);
  for other trackers, the recorded workflow;
- `triage-labels.md`: [template](./triage-labels.md), when triage is
  installed;
- `domain.md`: [template](./domain.md).

On GitHub or GitLab, list the labels and create only the missing mapped ones;
leave every existing label's name, color and description as is.

Report the files and labels changed (or "nothing to change").
