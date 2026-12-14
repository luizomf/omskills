---
name: to-spec
description:
  Synthesize the current conversation and repository context into a spec, then
  publish it to the configured issue tracker without a requirements interview.
  Use when the conversation has settled what to build and it should become a
  tracked Spec.
---

# To Spec

Write a Spec from what the conversation, the repository, or a supplied notes
file has already established, and publish it. No requirements interview and no
invented decisions: mark what is still open as unresolved.

1. Use the tracker from the repository's config; if it has none, run
   [setup-omskills](../setup-omskills/SKILL.md) first.
2. Read the supplied context. In a notes file, keep its decisions,
   constraints and exclusions, and keep its open questions open.
3. Inspect the affected code if you haven't yet. Use the project's domain
   terms and respect its ADRs.
4. Search the tracker for a Spec that already covers this. If there is one,
   update it (keep its accepted content outside your change) instead of
   creating a duplicate.
5. Fill the template and publish. Record test seams, interfaces and ordering
   constraints only when they are already established;
   [to-tickets](../to-tickets/SKILL.md) decides execution later.
6. Once the Spec holds everything worth keeping from a supplied notes file,
   the notes file can go, unless open work still depends on it.

A Spec is a planning issue, not an implementation unit: it gets no readiness
label. Next step is [to-tickets](../to-tickets/SKILL.md).

<spec-template>

## Problem Statement

<the established problem, from the user's view>

## Solution

<the established solution, from the user's view>

## User Stories

<numbered list covering every established goal and user-visible outcome;
separate stories for success, failure and edge outcomes that look different
to the user; no unstated requirements>

1. As an <actor>, I want <feature>, so that <benefit>.

## Implementation Decisions

<established decisions: modules, interfaces, architecture, schema, contracts.
No file paths or code, except a snippet (schema, state machine, type) that
records a settled decision more precisely than prose>

## Testing Guidance

- **Test seams:** <established caller-visible seams, or "Not yet established">
- **Observable behavior:** <outcomes later tickets must preserve and verify>
- **Prior art:** <existing tests already identified, or "None identified">

## Out of Scope

<boundaries the source supports>

## Further Notes

<anything established that fits nowhere else, or "None">

</spec-template>
