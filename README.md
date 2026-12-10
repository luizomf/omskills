# omskills

Agent skills for planning, delivering and reviewing software work, plus a few
writing and workflow helpers. They work in Claude Code, Codex, Pi and other
harnesses that read `SKILL.md` folders.

## Origin

Adapted from [mattpocock/skills](https://github.com/mattpocock/skills), first
copied on May 24, 2026, with selected later changes adopted deliberately. This
repository is maintained independently.

## Install

Needs Bash, `jq` and Python 3.9+:

```bash
./scripts/link-skills.sh          # link every skill
./scripts/link-skills.sh --check  # verify the links
```

The default run links into `~/.agents/skills`, plus `~/.claude/skills` and
`~/.pi/agent/skills` when Claude Code or Pi is installed. Pick another
directory with `OMSKILLS_DEST=/path ./scripts/link-skills.sh`. Links are
relative; the script records the links it owns, removes the ones whose skill
was dropped, and leaves real folders and other links alone.

## Where to start

- An unclear idea: `/grill-me`, or `/grill-with-docs` to record terms and ADRs
- Large or foggy work: `/wayfinder`
- A settled goal that needs tracker artifacts: `/to-spec` or `/to-tickets`
- One change or Ticket, end to end: `/orchestrate`
- Several Tickets: `/dispatch-tickets`
- A change to review: `/adversarial-review`
- Architecture work: `/improve-codebase-architecture`
- Context to carry over: `/handoff` or `/wormhole`

Tracker-backed skills read the repository's tracker and label config;
`/setup-omskills` writes it when it's missing.

## Skills

### Planning and tickets

- **[grill-me](./skills/grill-me/SKILL.md)**: resolve decisions through
  question rounds.
- **[grill-with-docs](./skills/grill-with-docs/SKILL.md)**: the same, while
  keeping domain terms and ADRs current.
- **[wayfinder](./skills/wayfinder/SKILL.md)**: map multi-session
  investigation work.
- **[to-spec](./skills/to-spec/SKILL.md)**: publish a Spec from the current
  context.
- **[to-tickets](./skills/to-tickets/SKILL.md)**: publish tracer-bullet
  Tickets with their relations.
- **[triage](./skills/triage/SKILL.md)**: verify and categorize tracker
  requests.
- **[setup-omskills](./skills/setup-omskills/SKILL.md)**: configure a
  repository's tracker, labels and domain docs.

### Delivery and review

- **[orchestrate](./skills/orchestrate/SKILL.md)**: carry one change from
  implementation through review to delivery.
- **[dispatch-tickets](./skills/dispatch-tickets/SKILL.md)**: track several
  Tickets and verify their delivery.
- **[adversarial-review](./skills/adversarial-review/SKILL.md)**: one thorough,
  adversarial review pass.
- **[resolving-merge-conflicts](./skills/resolving-merge-conflicts/SKILL.md)**:
  finish an in-progress merge or rebase.

### Architecture

- **[codebase-design](./skills/codebase-design/SKILL.md)**: deep modules,
  interfaces and test seams.
- **[improve-codebase-architecture](./skills/improve-codebase-architecture/SKILL.md)**:
  find deepening opportunities and develop one.

### Context, writing and agents

- **[handoff](./skills/handoff/SKILL.md)**: write continuation state for a
  fresh agent.
- **[wormhole](./skills/wormhole/SKILL.md)**: move a conversation into a fresh
  window.
- **[tmux-worker](./skills/tmux-worker/SKILL.md)**: work with a visible agent
  in tmux.
- **[write-a-skill](./skills/write-a-skill/SKILL.md)**: write or edit a skill.
- **[prompt-comprehension-audits](./skills/prompt-comprehension-audits/SKILL.md)**:
  check that a fresh agent reads instructions as intended.
- **[humanizer](./skills/humanizer/SKILL.md)**: strip AI tells from
  Portuguese text.
- **[caveman](./skills/caveman/SKILL.md)**: compressed replies.
- **[teach](./skills/teach/SKILL.md)**: teach through a persistent learning
  workspace.
- **[voice](./skills/voice/SKILL.md)**: speak answers aloud.
- **[excalidraw](./skills/excalidraw/SKILL.md)**: editable Excalidraw diagrams.

`teach`, `voice`, `excalidraw` and `write-a-skill` are user-invoked
(`disable-model-invocation: true`); the rest are discoverable.

## Maintenance

Repository instructions and checks live in [AGENTS.md](AGENTS.md).
