# Domain Docs

Before exploring the code, read:

- `CONTEXT.md` at the root, or `CONTEXT-MAP.md` if it exists (it points to one
  `CONTEXT.md` per context; read the relevant ones);
- the ADRs in `docs/adr/` (and each relevant context's `docs/adr/`) that touch
  the area you're working in.

Missing files are fine: `grill-with-docs` creates them when terms or decisions
get settled.

```
/                                /
├── CONTEXT.md                   ├── CONTEXT-MAP.md
├── docs/adr/                    ├── docs/adr/          ← system-wide
└── src/                         └── src/
    single-context                   ├── ordering/
                                     │   ├── CONTEXT.md
                                     │   └── docs/adr/  ← context-specific
                                     └── billing/ ...
```

Name domain concepts (issue titles, proposals, test names) with the
glossary's terms. A concept missing from the glossary is either language the
project doesn't use or a real gap worth noting for `grill-with-docs`.

When your output contradicts an ADR, say so explicitly:

> _Contradicts ADR-0007 (event-sourced orders), but worth reopening because…_
