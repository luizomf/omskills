# Omskills

A collection of agent skills for structured coding-agent work. Skills live
flat under `skills/<name>/`; tracker-backed ones read per-repository
configuration written by `/setup-omskills`.

## Language

**Issue tracker**: The tool that holds a repository's Specs, Tickets and
issues: GitHub, GitLab, a local `.scratch/` Markdown convention, or similar.
_Avoid_: backlog manager, issue host

**Question**: A live prompt asking the user to settle one decision. Its answer
may shape a Spec or Ticket; it is not tracked work. _Avoid_: issue, ticket

**Spec**: A planning issue describing the problem, intended behavior,
constraints and settled design. It guides implementation through smaller
Tickets and is not one itself. _Avoid_: PRD, except when quoting an external
system

**Ticket**: One tracked implementation unit sized for one agent context, with
room to verify. The Ticket (with any incorporated brief) is the complete
contract: outcome, scope, acceptance criteria, relations. Conversations carry
no hidden requirements. _Avoid_: Question, Spec

**Triage role**: A canonical category (`bug`, `enhancement`) or state
(`needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`,
`wontfix`). `docs/agents/triage-labels.md` maps roles to tracker labels.

**Blocking edge / conflict edge**: A blocked Ticket can't start or integrate
until its blocker is delivered. Conflicting Tickets overlap materially and
shouldn't have writers at the same time.

**Ticket owner**: The agent that carries one change or Ticket end to end with
`orchestrate`: builds, gets the independent pass, resolves findings, delivers.
_Avoid_: coordinator, writer

**Independent pass**: One fresh-context `adversarial-review` of a change whose
risk warrants it. The reviewer reports every supported finding once; the owner
resolves them without sending fixes back for approval. _Avoid_: approval loop

**Mission**: A selected queue of several Tickets carried to an agreed end.
Several files in one request don't make a Mission. _Avoid_: open-ended mandate

**Ticket dispatcher**: The `dispatch-tickets` role in a Mission: tracks the
queue, owners, blockers and progress, and verifies delivery. It doesn't write
code or review it. _Avoid_: supervisor service

**Scratchpad**: A disposable, Git-ignored notes file under `.scratch/` holding
decisions, open Questions and the next action between sessions. Lasting
requirements move to the tracker. _Avoid_: Spec, ADR

**Wayfinder map**: An issue labelled `wayfinder:map` whose child tickets
investigate the route to a named destination, one per session.

## Relationships

- Specs become Tickets through `to-tickets`, which records parallelism and
  relations; `triage` marks them ready; `orchestrate` delivers one;
  `dispatch-tickets` carries several.
- An untracked request can go straight to `orchestrate`; tracking is for
  contracts that must outlive the conversation.
- Parallel Tickets deliver branches; an integration Ticket blocked by all of
  them combines and verifies the result before dependents start.
