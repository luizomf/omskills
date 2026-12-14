---
name: improve-codebase-architecture
description: Scan a codebase for deepening opportunities, write a visual HTML report, and develop a selected candidate through a decision interview. Use when asked to improve a codebase's architecture or find refactoring candidates.
---

# Improve Codebase Architecture

Find **deepening opportunities**: refactors that put more behavior behind a
smaller interface at a clear seam, so tests and navigation get easier.

Speak two vocabularies. Architecture terms come from
[codebase-design](../codebase-design/SKILL.md) (module, interface, depth,
seam, adapter, leverage, locality, the deletion test); don't swap in
"component", "service", "API" or "boundary". Domain terms come from
`CONTEXT.md` ("Order intake module", not a class name). ADRs in `docs/adr/`
stand unless you bring evidence for reopening one.

## 1. Scan

Read the glossary and ADRs, then the code. A fresh-context helper can do the
scan and write its findings to a file; either way, follow references from the
code rather than a fixed directory list. Be adversarial toward the current
architecture: report every supported opportunity, separate observed problems
from hoped-for benefits, and invent nothing to fill the report. Friction worth
noting:

- one domain behavior spread across several modules;
- interfaces that expose nearly every implementation decision;
- pure functions extracted for tests while bugs live in how they're called;
- modules whose callers must know another module's internals;
- behavior untested through its interface, or tests that bypass it.

Apply the deletion test to each suspected shallow module.

## 2. Write and open the report

Write one HTML file outside the repository,
`${TMPDIR:-/tmp}/architecture-review-<timestamp>.html`, following
[HTML-REPORT.md](./HTML-REPORT.md). One card per candidate: files, problem,
solution (behavior to concentrate and where the seam goes, no interface yet),
benefits, before/after diagrams, and a strength badge (`Strong`,
`Worth exploring`, `Speculative`). Close with the top recommendation, or say
plainly that nothing is supported and what was covered. A candidate that
conflicts with an ADR gets a warning naming it.

Read the file back, then open it (`open` on macOS, `xdg-open` on Linux). If no
opener works, give the path. Stop here unless the user already named a
candidate to develop.

## 3. Develop the chosen candidate

Run [grill-with-docs](../grill-with-docs/SKILL.md) rounds inside that
candidate to settle behavior ownership, seam placement, the interface as test
surface, and which existing tests stay. Add new domain terms to `CONTEXT.md`
as they're confirmed. Record a rejected architecture as an ADR only when
future agents would otherwise propose it again. To compare interface options,
use codebase-design's Design It Twice. Finish with a summary of the design and
ask what's next.
