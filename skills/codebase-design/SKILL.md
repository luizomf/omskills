---
name: codebase-design
description: Design or improve deep modules. Use when shaping a module interface, deepening modules, placing a seam, reducing coupling, designing for testability, or when another skill requires the deep-module vocabulary.
---

# Codebase Design

Design **deep modules**: callers get a lot of behavior through a small
interface at a clear seam. The payoff is leverage across callers, locality of
changes and bugs, and tests that use the same interface production does.

## Glossary

Use these terms as defined; "component", "service", "API" and "boundary" mean
other or narrower things.

- **Module**: anything with one interface and an implementation (function,
  class, package, vertical slice). Says nothing about size.
- **Interface**: everything a caller must know to use the module correctly:
  types, invariants, ordering, error modes, configuration, performance. An
  API signature is only part of it.
- **Implementation**: the code inside. When it fills a role at a seam, call it
  an **adapter**; adapter size and implementation size are independent.
- **Depth**: behavior a caller can exercise relative to what it must learn.
  Deeper means fewer methods, parameters, invariants, ordering rules, error
  modes or settings for the same behavior. **Shallow** means callers
  coordinate the implementation's steps themselves.
- **Seam** (Michael Feathers): a place where behavior can change without
  editing code there. Where the seam sits and what sits behind it are
  separate decisions. A seam can be internal to a module.
- **Test seam**: the caller-visible seam that production and behavior tests
  share. Tests may plug a different adapter in; they don't reach past the
  interface.
- **Leverage**: one interface serving many callers or tests, so a change
  lands once.
- **Locality**: a behavior's code, knowledge, bugs and tests live in one
  module, not spread across its callers.

## Principles

- **Depth is relative to the interface.** Internal composition doesn't make a
  module shallow.
- **Deletion test.** Imagine deleting the module and keeping the behavior. If
  no caller has to absorb rules, it was a pass-through. If rules would be
  copied across callers, it earns its place. Evidence, not an automatic
  verdict.
- **The interface is the test surface.** A test that has to bypass the
  interface shows the interface is missing behavior, or the behavior belongs
  elsewhere.
- **Two justified adapters warrant a port** (usually production + test).
- Implementation lines divided by interface lines is not depth: it grows by
  adding code without adding behavior.

When comparing designs, ask whether several methods can become one operation,
whether the module can own a parameter, and whether invariants, ordering,
configuration or errors can move behind the interface while every caller and
test still gets what it needs.

## More

- Deepening a cluster with known dependencies: [DEEPENING.md](./DEEPENING.md).
- Comparing alternative interfaces: [DESIGN-IT-TWICE.md](./DESIGN-IT-TWICE.md).
- Scanning a whole repository for candidates:
  [improve-codebase-architecture](../improve-codebase-architecture/SKILL.md).
