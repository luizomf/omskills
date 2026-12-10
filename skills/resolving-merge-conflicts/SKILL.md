---
name: resolving-merge-conflicts
description: Resolves an in-progress git merge or rebase conflict by understanding each change's intent and preserving both where possible. Use when a git merge or rebase has stopped with conflicts, files show conflict markers, or the user asks to resolve merge conflicts.
---

# Resolving Merge Conflicts

1. **Read the state.** Git status, the merge or rebase todo, the commit ranges
   on both sides, every conflicted file.
2. **Find each side's intent** from the commits that introduced it and the
   PRs, issues, specs or ADRs they point to.
3. **Resolve every hunk**, keeping both intended behaviors when they can
   coexist. If a hunk's intent can't be determined or resolving it would go
   beyond the task, leave the operation paused with the finished resolutions
   in place and report what's left. Don't reset, abort or discard: that throws
   away resolved work and possibly the user's.
4. **Run the repository's checks** and fix what the merge broke.
5. **Continue.** Stage only resolved paths and the fixes the merge needed,
   leaving unrelated work alone, then `git merge --continue` or
   `git rebase --continue`. For a rebase, repeat for each stop until it
   finishes.
