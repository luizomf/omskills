---
name: wayfinder
description:
  Plan work that exceeds one agent session as a shared map of investigation
  tickets, then resolve one ticket per session until the route to the
  destination is clear. Use when the route to a goal is too foggy or too large
  for one session, or to work an existing map.
---

# Wayfinder

A **map** finds the route from a loose idea to a named **destination**: a
spec, a decision needed before planning, or an in-place change such as a data
migration. Any domain works (code, course content, ...). Map tickets
investigate the route; they don't implement the destination. The map is done
when no decision remains before execution; then the work goes to
[to-spec](../to-spec/SKILL.md), [to-tickets](../to-tickets/SKILL.md) or
straight to [orchestrate](../orchestrate/SKILL.md).

Refer to maps and tickets by their linked title, not a bare number.

## Map

The map is an issue labelled `wayfinder:map` in the configured tracker; its
tickets are child issues. Storage, child links, blocking and frontier queries
follow the "Wayfinding operations" section of the repository's tracker
config; no config yet: run [setup-omskills](../setup-omskills/SKILL.md).

```markdown
## Destination

<the spec, decision, or change that ends this map; one or two lines>

## Notes

<domain; skills every session should use; standing preferences>

## Decisions so far

- [<closed ticket title>](link): <one-line gist of the answer>

## Not yet specified

<in-scope questions not yet precise enough for a ticket>

## Out of scope

<work beyond the destination; it never becomes a ticket here>
```

The map indexes decisions; the detail lives in each ticket.

## Tickets

Each ticket is a child issue with one question sized for one fresh session,
exactly one `wayfinder:<type>` label, its answer in a resolution comment (not
the body), and links to any assets it produced.

```markdown
## Question

<the decision or investigation this ticket resolves>
```

Types (HITL needs a live human answering for themselves; an agent never
plays that part):

- **research** (AFK): needs knowledge outside the working directory; produce
  and link a Markdown summary.
- **prototype** (HITL): a reaction to a concrete artifact decides it; produce
  and link a throwaway outline, stub or UI/logic sketch. Shipping it takes a
  separate implementation ticket.
- **grilling** (HITL): run [grill-with-docs](../grill-with-docs/SKILL.md),
  staying inside this ticket. The default type.
- **task** (AFK or HITL): preparation a later decision needs (get access,
  sign up for a service, move data to inspect it). Do what you can; give the
  human a checklist for the rest; record what changed and facts later tickets
  need (URLs, row counts, where a credential lives).

Assigning a ticket to the developer driving the map claims it; other sessions
skip claimed tickets. Use the tracker's native blocking relation. The
**frontier** is open, unblocked, unclaimed tickets. Frontier tickets run in
parallel only when nothing shows they share decisions or artifacts.

**Fog:** create a ticket once its question can be stated precisely, even if
it's blocked; until then it sits in "Not yet specified" with what's known.
Work beyond the destination goes to "Out of scope"; a ticket found to be out of
scope gets closed with a one-line reason there.

## Chart a map (from a loose idea)

1. Name the destination with [grill-with-docs](../grill-with-docs/SKILL.md);
   it sets the scope.
2. Grill breadth-first for stateable decisions, immediate actions and fog. If
   the whole route fits one session, skip the map and say so.
3. Create the map, then all stateable tickets, then their blocking relations
   (second pass, so relations use real ids).
4. Stop there; charting resolves no ticket.

## Work a map (given its URL or number)

1. Load the map body, not every ticket.
2. Take the named ticket, or the first on the frontier. It has to belong to
   this map and be open, unblocked and unclaimed (or already yours); otherwise
   report why and stop. Claim it.
3. Resolve only that ticket, using the skills named in Notes; load related
   tickets as needed.
4. Post the answer, close the ticket, add its line to "Decisions so far".
5. Create newly stateable tickets (relations second), clear graduated fog,
   close what became out of scope, update tickets the answer invalidated.
