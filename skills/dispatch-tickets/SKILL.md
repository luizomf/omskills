---
name: dispatch-tickets
description:
  Coordinate a multi-issue Mission by tracking dependencies, responsible agents,
  blockers, and verified deliveries. Use when asked to carry a selected queue of
  multiple Tickets through completion.
---

# Dispatch Tickets

Carry a selected queue of Tickets (a **Mission**) to its agreed end. Each
Ticket gets one owner who follows [orchestrate](../orchestrate/SKILL.md): they
build, review and deliver. You run the queue (who owns what, what's blocked,
what's delivered) and write or review no code yourself. One Ticket, or one request with several files, doesn't need
this; follow orchestrate directly.

Owners are subagents or visible sessions through
[tmux-worker](../tmux-worker/SKILL.md). No coordination code or service: the
conversation, or a git-ignored Markdown note, holds the record.

## Set up

From the request and the Tickets, settle the selected Tickets, the end point,
and the execution plan [to-tickets](../to-tickets/SKILL.md) recorded (blocking
and conflict relations, what runs in parallel, delivery targets). Priority is
not the same as required order. Check for work already in progress before
starting anyone. Missing tracker config: run
[setup-omskills](../setup-omskills/SKILL.md).

Keep a short record per Ticket: owner and session reference, worktree or
branch, start time, last progress seen, next check, blockers, delivery
evidence. Durable requirements and delivery history go in the tracker.

## Start owners

Before each start, check that its blockers are actually delivered (a closed
issue or a label isn't proof), that no conflicting Ticket has an active
writer, and that capacity allows it. Start planned parallel work together.

Give each new owner the Ticket, the repository, the decisions the user already
made that apply, results of the Tickets it depends on, the delivery target and
required checks, and how to report back (result plus delivery evidence, or a
concrete blocker). A paused Ticket resumes with its same owner when possible;
keep one active owner per candidate.

## Keep it moving

- **Progress:** when an owner goes quiet past a reasonable time for the task,
  look at its session and candidate or ask for an update. Quiet alone isn't a
  stall.
- **User steering:** forward it to the owners it affects, or hold it for
  Tickets not started yet.
- **Findings and failing checks** are the owner's work to finish, not a
  blocked Ticket.
- **Blocked:** a concrete missing decision, dependency, access or capability.
  Keep that owner and its state, and continue the other eligible Tickets; one
  blocker doesn't stop the Mission.
- **Failure or replacement:** confirm the old owner stopped writing before a
  new one takes the candidate, and pass on its branch, uncommitted changes,
  checks and next step.
- **Lost results:** check the tracker and repository before redoing anything;
  the delivery may already have happened.

When supervision needs a later wake beyond owner completion, use the
harness's scheduler for a one-off check and cancel it when its purpose ends.
Without one, say that monitoring isn't continuous.

## Verify and advance

An owner's report points at evidence; check it: PR or issue state, the final
commits on the target (or the pushed branch for parallel work), the review
outcome and check results, tracker updates, cleaned-up worktrees. This
confirms delivery; it isn't a second code review. Send gaps back to the same
owner.

Pass integrated changes on to the owners that depend on them, and advance a
dependent only once its blockers are verified. Parallel branches stay inputs
until their integration Ticket delivers the combined state.

Report compactly: delivered, in progress, blocked (and the decision needed),
next up. The Mission is complete when every selected Ticket is verified
delivered; otherwise say what's partial.
