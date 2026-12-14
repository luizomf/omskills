---
name: to-tickets
description:
  Break a plan, spec, or conversation into tracer-bullet tickets with explicit
  blocking and conflict edges, then publish them to the configured tracker.
  Use when a settled plan or Spec needs splitting into tracked Tickets.
---

# To Tickets

Turn the plan in context (or the spec, issue or file the user points to; read
its body and comments) into **tracer-bullet tickets** and publish them. Use
the tracker and labels from the repository's config; if it has none, run
[setup-omskills](../setup-omskills/SKILL.md) first. Inspect the affected code
if you haven't yet, and use the project's domain terms and ADR decisions.

## Slicing

Each ticket:

- delivers one behavior through every layer it touches;
- can be demonstrated or verified on its own;
- fits one fresh agent context, with room to understand, build and verify;
- is a `bug` or an `enhancement`.

Put every requirement in the ticket itself; conversations carry no hidden
requirements. Split only where the work really separates and add only real
dependencies: an artificial split puts parallel writers in the same code, and
an invented dependency makes independent work wait.

Two relations drive scheduling:

- **Blocked by:** the ticket can't start or integrate until the blocker is
  done.
- **Conflicts with:** two unblocked tickets that overlap materially (files,
  contracts, artifacts) and shouldn't have writers at the same time. Name the
  shared surface.

Decide what can run in parallel and record it in each ticket's relations and
Execution note, so a dispatcher follows the plan instead of rebuilding it.
Parallel tickets that each deliver a branch get a final integration ticket
blocked by all of them; it combines, verifies and delivers the result.

**Wide refactors** (a rename or retype with whole-codebase reach, where no
vertical slice keeps CI green) use expand–contract: expand (add the new form
beside the old), migrate callers in batches each blocked by the expansion,
then contract (remove the old form) blocked by every migration. If no batch
can pass CI alone, run the batches on an integration branch and block a final
integrate-and-verify ticket on all of them.

## Publish

Publish without waiting for approval: the user asked for tickets, and they're
cheap to edit. Create every ticket first with one category label and
`needs-triage`, then add parent links, blocking and conflict edges in a second
pass so relations use real identifiers. Use the tracker's native parent and
blocking relations where it has them. Then report the list (title, blocked
by, conflicts with) to the user, and adjust it later if the user wants a
different split.

Describe behavior and acceptance criteria, not file paths or layer-by-layer
implementation. A snippet (schema, state machine, type) belongs in a ticket
only when it records a settled decision more precisely than prose.

Publishing doesn't start implementation. Next steps:
[triage](../triage/SKILL.md) marks tickets ready,
[orchestrate](../orchestrate/SKILL.md) delivers one, and
[dispatch-tickets](../dispatch-tickets/SKILL.md) carries several.

<issue-template>

## Parent

<parent Spec reference; omit when there is none>

## Category

`bug` | `enhancement`

## What to build

<the end-to-end behavior this ticket makes work, from the user's view>

## Acceptance criteria

- [ ] Criterion 1
- [ ] Criterion 2

## Blocked by

- <ticket reference, or "None">

## Conflicts with

- <ticket reference and shared surface, or "None">

## Execution

<parallelism, required order and delivery (branch for integration, or target
plus push/PR) not already expressed by the relations>

</issue-template>

For the local Markdown tracker, write the same sections as one file per
ticket with `**Category:**`, `**Status:** needs-triage` and
`**Lifecycle:** open` lines, linking blockers and conflicts by path.
