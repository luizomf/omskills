# Issue tracker: Local Markdown

Local-only work lives as Markdown under `.scratch/`. It's disposable (cleanup
may remove it), so move lasting requirements and decisions to a durable
tracker before the work ends.

`.scratch/` stays out of Git: check that it's ignored (add it to `.gitignore`
if not) before writing anything there, and never commit its contents. If it
can't be ignored, don't use this tracker.

## Conventions

- One file per Spec, Ticket or map, at a path that fits the work (for example
  `.scratch/<topic>/spec.md`, `.scratch/<topic>/issues/<name>.md`). The
  repository-relative path is its identity; link it explicitly.
- Triage roles as `Category:` and `Status:` lines; lifecycle separately as
  `Lifecycle: open`, `claimed` or `resolved` (claiming never overwrites
  `Status`).
- Comments and history appended under `## Comments`.
- When handing a local Ticket to another session, give the repository and
  path.

**Publish:** create one file per item and return the paths. **Fetch:** read
the file, comments included.

## Wayfinding operations

- **Map:** one file with the Destination, Notes, Decisions so far, Not yet
  specified and Out of scope sections, plus an ordered index of child paths.
- **Child:** one file per investigation, linked from the map, with
  `Type: research | prototype | grilling | task` and `Lifecycle: open`.
- **Blocking:** blocker paths in `Blocked by:`; unblocked when every blocker is
  `Lifecycle: resolved`.
- **Frontier:** open children with no unresolved blockers, in index order.
- **Claim:** set `Lifecycle: claimed`.
- **Resolve:** append the answer under `## Comments`, set
  `Lifecycle: resolved`, add the linked title and a one-line gist to the map's
  Decisions so far.
