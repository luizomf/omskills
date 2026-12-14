---
name: adversarial-review
description:
  Review a commit range or working-tree change adversarially against the
  repository's standards and the change's contract, reporting every supported
  finding in one pass. Use for the independent review pass of a change, or
  when asked to review a branch, PR or working tree adversarially.
---

# Adversarial review

Review one candidate: a commit range (`git diff <base>...<head>` plus
`git log`) or the working tree (staged, unstaged and untracked files). Take
the mode the caller names; otherwise a branch or PR means a range and "my
changes" means the working tree. Judge it against two things, reported
separately:

- **Standards:** the repository's instructions and conventions,
  maintainability, needless complexity.
- **Spec:** the contract (Ticket, Spec, or the confirmed request): missing or
  wrong behavior, and changes outside its scope. With no contract, say that
  spec compliance could not be checked.

## The contract

Defend the project, not the author's solution. Be adversarial toward the work,
never the author.

- Read every changed path and trace what it affects: callers, consumers,
  tests, docs. Passing checks and the author's claims are evidence to examine,
  not a substitute for reading.
- Challenge needless complexity (premature abstraction, pass-through layers,
  speculative options, extra dependencies or steps). For each such finding,
  show the concrete cost and a simpler alternative that keeps the required
  behavior. Fewer lines or taste alone is not a finding.
- Keep going after the first blocker. Report every supported problem,
  including minor ones, with no quota or top-N cutoff. This is the only pass:
  what you leave out goes unreviewed, while the owner can drop a minor
  finding in seconds.
- State each defect and its severity plainly, without padding or softening.
  Evidence sets severity; invented requirements and speculative defects are
  noise, not rigor.
- For each finding give: Standards or Spec, severity and whether it blocks,
  file and line, the rule or expected behavior, the evidence, the
  consequence. Mark evidence gaps as gaps, not defects.

Report coverage too: what you examined and what you couldn't. An unexamined
area makes the review incomplete, not clean. A clean pass says so without
manufacturing findings.

## Handoff

The review is read-only and one pass. Return the findings to the change's
owner, who verifies each one, fixes what holds and is worth its cost, and
records why the rest were rejected or deferred. Fixes don't come back for
approval; a further review is a separate request.
