---
name: grill-me
description: Stress-test any plan, idea, or design through bounded rounds of independent decision Questions. Use when the user asks to be grilled, or a plan still has open decisions that would change its outcome.
---

# Grill Me

Interview the user until every decision that could change the plan's outcome
or scope is settled. Track the open decisions, their prerequisites and the
known facts in your head; the user needs the next Questions, not the tree.

Each round:

1. Check the user's answers against the evidence, earlier answers and stated
   constraints. Raise conflicts before treating an answer as settled; an
   unanswered Question stays open.
2. Look up discoverable facts yourself (code, docs, the web) instead of asking
   the user for them.
3. Ask at most three Questions whose prerequisites are settled and that don't
   depend on each other, then wait.

```markdown
### Q<number> — <short title>

<question text or options>

**Recommendation:** <recommended answer, with the evidence or trade-off>
```

Probe assumptions, vague or overloaded terms, contradictions, edge cases and
missing constraints. Leave project files unchanged; the grill decides, it
doesn't build.

## Finish

When no open Question or unknown fact could still change the outcome:

1. Summarize the decisions, constraints, exclusions and any remaining open
   Questions (and why they don't block). Ask the user to confirm or correct it.
2. Recommend where the result goes, unless the user already said: conversation
   only; a scratch note for a fresh session; a new Spec
   ([to-spec](../to-spec/SKILL.md)); an update to an existing Spec or Ticket;
   or `CONTEXT.md` / an ADR ([grill-with-docs](../grill-with-docs/SKILL.md)
   covers those).

Report the destination and a short summary. Carrying it out is the next step,
not part of the grill.
