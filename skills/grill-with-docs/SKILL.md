---
name: grill-with-docs
description: Stress-test a repository plan or design through bounded Question rounds while updating domain terms and durable architecture decisions. Use when the settled answers belong in the repository's CONTEXT.md or ADRs.
---

# Grill With Docs

Run [grill-me](../grill-me/SKILL.md)'s Question rounds against a repository,
and record what gets settled in its domain docs as you go.

## Use the repository's language

Read `CONTEXT.md`, `CONTEXT-MAP.md` and the ADRs when they exist. During the
interview:

- flag terms that conflict with the glossary;
- propose one canonical term when several words name one concept, or one word
  names several;
- use concrete scenarios to decide which side of a boundary owns a behavior;
- check claims about current behavior against the code and report
  contradictions.

## Record what's settled

When the user confirms a term's meaning, ownership or distinction, update
`CONTEXT.md` in the same turn (create it if later work will need the term).
Definitions and relationships only, no plans or session notes. Format:
[CONTEXT-FORMAT.md](./CONTEXT-FORMAT.md).

Propose an ADR when all three hold: reversing the decision would cost real
work (migration, coordinated changes), a future reader would be surprised
without the rationale, and it was a genuine trade-off. Write it once the user
agrees with the decision itself. Format: [ADR-FORMAT.md](./ADR-FORMAT.md).

## Finish

Finish as grill-me does. A new Spec goes through
[to-spec](../to-spec/SKILL.md); an existing Spec or Ticket gets updated in
place rather than duplicated.

A scratch note for a fresh session goes in `.scratch/<topic-slug>/grill.md`
(make sure Git ignores `.scratch/`; never commit it), self-contained for an
agent without this conversation:

```markdown
# Grill continuation: <topic>

## Objective and scope

## Established decisions

## Constraints and exclusions

## Unresolved Questions

## Evidence pointers

## Recommended next destination
```
