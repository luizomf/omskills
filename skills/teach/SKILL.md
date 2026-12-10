---
name: teach
description: Teach the user a new skill or concept, within this workspace.
disable-model-invocation: true
argument-hint: "What would you like to learn about?"
---

# Teach

Teaching spans sessions, so the current directory holds its state:

- `MISSION.md`: why the user is learning and what success looks like
  ([MISSION-FORMAT.md](./MISSION-FORMAT.md)). Every lesson serves it.
- `GLOSSARY.md`: the workspace's canonical terms
  ([GLOSSARY-FORMAT.md](./GLOSSARY-FORMAT.md)); later lessons use them.
- `RESOURCES.md`: sources and practice communities
  ([RESOURCES-FORMAT.md](./RESOURCES-FORMAT.md)).
- `learning-records/NNNN-<slug>.md`: demonstrated learning, prior knowledge,
  corrected misconceptions, mission changes
  ([LEARNING-RECORD-FORMAT.md](./LEARNING-RECORD-FORMAT.md)).
- `lessons/NNNN-<slug>.html`, `reference/*.html` (printable lookups: syntax,
  algorithms, routines), `assets/*` (shared stylesheet, quiz widgets,
  simulators).
- `NOTES.md`: the user's teaching preferences.

Number files by incrementing the highest existing number.

## Mission

With no `MISSION.md`, or one lacking a concrete goal and observable success
criteria, interview the user first. When they change the mission, update it
and add a learning record; when you only infer a change from their progress,
propose it first, since the goal is theirs.

## Choosing the lesson

Use the target the user names if it serves the mission and fits their zone of
proximal development; otherwise pick the most mission-relevant target from the
learning records.

## Writing a lesson

Every factual claim cites a source recorded in `RESOURCES.md`; find and record
one before drafting rather than relying on recall. A lesson:

- targets one observable ability that advances the mission, doable in one
  sitting, with no unstated prerequisites or side objectives;
- teaches only the knowledge that target needs, then has the user practice it
  (quiz, in-browser task, guided real-world procedure) with feedback on the
  next interaction, automatic when correctness is deterministic;
- recommends the most direct primary source and links related lessons and
  references;
- reminds the user they can ask follow-up questions.

Build retention, not just fluency: retrieval over recognition, spaced reuse of
earlier material, interleaving during practice only. Right answers right after
an explanation don't prove storage. Multiple-choice answers share word count
and formatting so length doesn't give the answer away.

Tufte-style presentation; reuse and extend `assets/` instead of inlining
repeated code (create the shared stylesheet before the first lesson). Put
lookup material in `reference/`. Open the lesson when an opener is available.

## Wisdom

When an answer depends on practitioner judgment no source can verify, give the
sourced part and point to a reputable community to test it, unless `NOTES.md`
says the user declined (then stop suggesting them). Paid classes only within
their budget.
