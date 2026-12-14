# One owner, one review pass, one-way handoff

## Context

An earlier delivery route split a coordinator from a separate writer, froze
dispatch into phases and JSON outcomes, and sent corrections back to the
reviewer for approval. The extra handoffs lost context, stalled on approval
loops, and kept the dispatcher from checking real delivery. A long multi-issue
delivery showed a simpler split worked better.

## Decision

- **One owner per change.** The conversation that takes a request or Ticket
  keeps it through implementation, review, corrections and delivery
  (`orchestrate`). Loading the skill or the user stepping away adds no
  coordinator and no approval stops.
- **One independent pass where the risk warrants it.** Behavior, security,
  data-handling and contract changes get one fresh-context adversarial review
  of the whole candidate (`adversarial-review`). The reviewer reports every
  supported finding in that pass. Editorial changes can skip it.
- **One-way handoff.** The owner verifies each finding, fixes what holds and
  is worth its cost, and records why the rest were rejected or deferred. Corrections don't go back for reviewer
  approval or trigger another review; a further review is a separate request.
- **Light dispatch for several Tickets.** `dispatch-tickets` tracks the queue,
  dependencies, owners and blockers, and checks real delivery evidence (merged
  commits, closed issues, passing checks). It writes no code; each Ticket keeps
  its own owner. One Ticket's blocker doesn't stop independent Tickets.

## Consequences

Fewer handoffs and no approval loops; the owner carries the context. Review
quality rests on the single pass being thorough, which is why the adversarial
contract asks for every supported finding rather than the top few. The earlier
coordinator/writer topology remains in Git history and the tracker.
