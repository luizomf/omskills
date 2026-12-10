# Design It Twice

When alternative interfaces would expose a real trade-off, have one
fresh-context designer (a subagent, or yourself in a separate pass) produce two
or three genuinely different options, then compare them and recommend one.

Give the designer the constraints, callers, dependencies, domain vocabulary,
relevant code paths, what the module should hide, the glossary in
[SKILL.md](./SKILL.md) and [DEEPENING.md](./DEEPENING.md), and this brief:

```text
Design two or three materially different interfaces for this module. Vary seam placement or the primary optimization, not just names. For each option show the interface, a caller example, what the implementation hides, the dependency and adapter strategy, invariants and error modes, and the trade-offs in depth, locality and leverage. Recommend one. Don't edit code.
```

Useful contrasts: minimal interface, simplest common caller, extensibility.
Use only the ones that fit the problem.

Check each option against the repository and domain constraints; combine
compatible strengths. Settle what the evidence decides yourself; bring a real
open trade-off to the user with [grill-with-docs](../grill-with-docs/SKILL.md).
