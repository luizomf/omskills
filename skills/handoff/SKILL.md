---
name: handoff
description:
  Compact undocumented continuation state from the current conversation for a
  fresh agent. Use when the work continues in a new session or agent, or the
  user asks for a handoff.
---

# Handoff

Write a handoff for a fresh agent: a uniquely named Markdown file in the OS
temp directory, outside the workspace. Return its exact path.

Include only what the referenced artifacts don't already say:

- the goal and the immediate next step;
- user intent, constraints and preferences not recorded elsewhere;
- decisions and their reasoning not yet in a durable artifact;
- open questions and blockers;
- the agreed stopping point;
- working-tree or external state a fresh agent couldn't safely infer.

Point to issues, specs, ADRs, docs, commits and diffs by path or URL instead of
copying them. Leave out tool logs, abandoned exploration and chit-chat, and add
nothing the conversation didn't establish.

If the user names a focus for the next session, put the state it needs first.
Replace secrets with `[REDACTED]` (the file sits in a shared temp directory)
and leave out personal details the next agent doesn't need.
