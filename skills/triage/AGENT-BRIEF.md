# Agent briefs

A brief fills the gaps in a Ticket's contract, in its body or a comment; skip
it when the Ticket is already complete. For an issue it says what to build;
for a PR, what's left to do on the existing diff.

The brief may wait weeks while the code moves, so:

- describe interfaces, types and behavior, not file paths or line numbers;
- say what the system should do, not how to implement it;
- give testable acceptance criteria, each verifiable on its own;
- state what's out of scope, so the agent doesn't gold-plate.

```markdown
## Agent Brief

**Category:** bug / enhancement
**Summary:** one line on what needs to happen

**Current behavior:**
What happens now (the broken behavior, or the status quo a feature builds on).

**Desired behavior:**
What should happen afterwards, including edge cases and errors.

**Key interfaces:**
- `TypeName`: what changes and why
- `functionName()`: current return vs. desired return

**Acceptance criteria:**
- [ ] Specific, testable criterion

**Out of scope:**
- Adjacent thing this issue leaves alone
```

Example (bug):

```markdown
## Agent Brief

**Category:** bug
**Summary:** Skill description truncation cuts mid-word

**Current behavior:**
Descriptions over 1024 characters are cut at exactly 1024, ending mid-word.

**Desired behavior:**
Cut at the last word boundary before 1024 characters and append "...".

**Key interfaces:**
- `SkillMetadata.description`: no type change; the code that fills it must
  respect word boundaries

**Acceptance criteria:**
- [ ] Descriptions under 1024 chars are unchanged
- [ ] Longer ones end at a word boundary followed by "..."
- [ ] Total length including "..." stays within 1024 chars

**Out of scope:**
- Changing the 1024 limit
```
