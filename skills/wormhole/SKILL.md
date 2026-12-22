---
name: wormhole
description: Move the current conversation into a fresh interactive agent window and retire the origin Pi after a successful transfer. Use from Pi inside tmux when the user asks to move the conversation to a fresh window.
compatibility: Requires tmux, with Pi as the origin harness.
---

# Wormhole

Move this conversation into a fresh interactive agent in a new window of the
current tmux session, then retire the origin Pi once the new agent confirms
it took over. Message mechanics (single-line sends, buffers, readiness) follow
[tmux-worker](../tmux-worker/SKILL.md).

1. Record the socket, your pane and the session:

   ```bash
   tmux display-message -t "$TMUX_PANE" -p \
     '#{socket_path} #{pane_id} #{session_name}'
   ```

2. Write a [handoff](../handoff/SKILL.md) file, with this section near the top:

   ```md
   ## Wormhole context

   You are the continuation of a conversation moved through a wormhole, not an
   independent worker. The origin Pi stays alive until you send the
   jump-complete callback; that callback also retires it with `/quit`. `/quit`
   exits Pi, not tmux; whether its pane or window closes depends on how it was
   launched, and either outcome is fine.
   ```

3. Write a bootstrap prompt in a unique temp file with: the handoff path; "restore
   only what that file records"; the literal origin socket and pane; and the
   completion commands, sent once, in separate `tmux send-keys` calls to the
   origin pane: `[PONG worm] jump complete; report: <handoff-path>`, `Enter`,
   `/quit`, `Enter`. The new agent sends them once it has restored the context
   and reached its first safe turn boundary: the handoff's next action done or
   underway, its recorded user gate reached, or a blocker. If the handoff names
   no next action, restoring the context is that boundary. Then it confirms
   the jump to the user in their language, says the origin Pi exited, and
   reports where things stand.

4. Open a detached window named `worm-<something unused>` in the current
   directory running the harness's interactive launcher. For Pi, use its
   configured profile and keep the current provider, model and reasoning
   unless the user asked otherwise. If you can't identify the launcher, return
   the handoff path instead of guessing.

5. When the new agent shows its input editor (answer a project-trust prompt
   only if the user's instructions already grant that; otherwise it's theirs),
   tell it to read and follow the bootstrap prompt, then switch the session to
   the new window.

The origin keeps running until the callback arrives and exits only through
that `/quit`.
