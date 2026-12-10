# Out-of-scope records

`.out-of-scope/` in a repository keeps one file per rejected **concept**
(`dark-mode.md`, `plugin-system.md`), so the reasoning survives the closed
issue and a repeat request finds the earlier decision.

Write it as a short design note: what isn't supported, why (scope, technical
constraint, strategic choice; a durable reason, not "busy right now"), and the
requests that asked for it:

````markdown
# Dark Mode

This project does not support dark mode or user-facing theming.

## Why this is out of scope

The rendering pipeline assumes one palette resolved at build time; runtime
themes would need a theme provider, theme-aware styles and stored
preferences, which doesn't fit the project's focus on content authoring.

## Prior requests

- [#42](https://github.com/example/project/issues/42): "Add dark mode support"
````

During triage, read every file here and match by concept, not keywords
("night theme" matches `dark-mode.md`). On a match, show the earlier decision
with the new item: the user either confirms (append the item to "Prior
requests" and close), reconsiders (update or delete the file, triage
normally), or calls them distinct (triage normally).

Write here only when an enhancement (issue or PR) is rejected as `wontfix`.
Something closed as already implemented doesn't belong here: it would make a
built feature look rejected. If a decision changes, update or delete its file
and leave the old issues closed.
