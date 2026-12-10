# Explicit `/setup-omskills` pointer only for hard dependencies

Some skills can't work without per-repository tracker configuration (issue
tracker operations, triage labels); others only read domain docs to sharpen
their output.

- **Hard dependency** (`to-spec`, `to-tickets`, `triage`, `wayfinder`,
  `dispatch-tickets`, `orchestrate` for tracked work): when the configuration
  is missing, run `setup-omskills` first, then continue.
- **Soft dependency** (`grill-with-docs`, `improve-codebase-architecture`,
  `codebase-design`): mention "the project's domain glossary" and "ADRs in the
  area" in general prose. Missing docs just make the output less precise.

Setup is agent-made configuration: it writes the instruction block, the
`docs/agents/` files and missing labels without a separate approval, keeps
existing configuration and label metadata, and asks only when two tracker
targets are equally plausible. Setup selects no work and widens no scope.

This keeps soft-dependency skills light and gives hard-dependency skills one
explicit path when configuration is missing.
