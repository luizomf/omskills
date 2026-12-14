---
name: orchestrate
description:
  Carry one change or Ticket from implementation through review to delivery in
  the current conversation. Use when you own a change end to end.
---

# Orchestrate

You own the change from first read to delivery. This skill is how you run it,
not another agent to launch: one owner, one independent pass where the risk
warrants it, findings handed one way.

1. **Understand.** Read the request (or the Ticket and its comments), the
   repository instructions, and the code and tests it touches. Tracked work
   in a repository without tracker config: run
   [setup-omskills](../setup-omskills/SKILL.md) first.
2. **Build and verify.** Implement and run the repository's checks. Helpers
   can take pieces; the decisions stay with you.
3. **Get one independent pass when the risk warrants it:** behavior changes,
   security, data handling, or changes to a contract other work relies on.
   Run [adversarial-review](../adversarial-review/SKILL.md) in a fresh context
   (a subagent or another session) with the contract, the exact candidate
   (commit range or working tree) and your check results, not your transcript.
   Editorial and obviously safe changes skip it.
4. **Resolve the findings yourself.** Check each against the evidence. Fix
   what holds and is worth its cost: a minor finding can be true and still
   not pay for the churn. Note why you rejected or deferred the rest. Fixes go
   straight to delivery, without another review round, because each round
   finds something new to touch and the change never lands.
5. **Deliver.** Use the repository's delivery method: push, or open a PR and
   merge it yourself once checks pass. Update the tracker, remove the
   worktrees and branches you created, and report what changed, the findings
   with their dispositions, and the checks you ran.

Several Tickets at once: [dispatch-tickets](../dispatch-tickets/SKILL.md)
tracks the queue, and each Ticket's owner still follows these steps.
