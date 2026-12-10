---
name: prompt-comprehension-audits
description:
  Check whether a fresh agent understands an instruction file, skill, or
  prompt as intended. Use after writing or editing instructions, or when asked
  for a comprehension test.
---

# Prompt comprehension audits

Give the files to a fresh, small model with no tools, settings, or memory,
and ask the real questions an agent starting work would have: how to run the
checks, what to do with X, whether Y needs anyone's approval. A wrong, hedged,
or "not stated" answer points at text to fix; fix it and ask again.

Run it as a separate process, because a subagent or a plain session still
carries the instructions its own harness loaded and mixes them into the
answers. With Claude Code, from a directory with no instruction files of its
own:

```sh
(cd / && claude -p --model haiku --tools "" --setting-sources "") < prompt.txt
```

`prompt.txt` holds the files and numbered questions, and asks for brief
answers that quote the line used. The
[`prompt-test`](https://github.com/luizomf/dotfiles/blob/main/scripts/prompt-test)
script builds that prompt for you:
`prompt-test FILE... < questions.txt`.
