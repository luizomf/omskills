---
name: tmux-worker
description:
  Connect the root with an agent in a visible tmux window for multi-turn work
  across systems or harnesses. Use when another harness, model or machine
  should work alongside you where the user can watch and type.
---

# Tmux Worker

Run another agent (another harness, model or machine) in a visible window of
the current tmux session, one pane per window, so the user can watch and type
into it. This skill is the transport: window, readiness, messages, callbacks,
retirement. What the worker does and what its results mean belong to the
caller.

## 1. Record where you are

```bash
tmux display-message -t "$TMUX_PANE" -p \
  '#{socket_path} #{pane_id} #{session_name}'
```

Keep the three values literally. Your own `$TMUX_PANE` is the callback target,
even when another window is active.

## 2. Start the worker

Start the harness's interactive launcher as the top-level command of a
detached window in the current directory, and keep the worker's pane ID. Use
the launcher's normal skill discovery and profile (for Pi, its configured
profile). Use the interactive mode, not a print mode: the session stays
visible.

Wait for the normal input editor. A project-trust prompt asks whether agents
may run in that directory: answer it when the user's instructions already
grant that, otherwise leave it to them and send nothing until it's answered.

## 3. Send messages

Each message is one short line with no CR/LF. Longer text goes in a file the
worker can read (a unique name in the temp directory; on another machine,
somewhere it can reach), and the message points to it: `Read
/abs/path/prompt.md in full and follow it.` Same rule for replies.

Send through a uniquely named buffer (ASCII letters, digits, `-`, `_`), never
as a tmux command argument, since tmux can reinterpret leading options and
separators. `-p` adds bracketed paste; `Enter` goes separately:

```bash
printf '%s' "$message" |
  tmux -S "$socket" load-buffer -b "$buffer_name" -
tmux -S "$socket" paste-buffer -p -b "$buffer_name" -t "$worker_pane" -d
tmux -S "$socket" send-keys -t "$worker_pane" Enter
```

Sending doesn't block you; keep working or keep talking.

## 4. Get results back

Agree on the channel before dispatch. Pasting into a pane where the user may be
typing submits their half-written draft along with the callback, so for a
shared coordinator pane prefer, in order:

1. the harness's native result event, if it has one;
2. a result file plus a unique tmux event, when you can wait synchronously
   with a bounded timeout:

   ```bash
   tmux -S "$socket" wait-for "$callback_event"            # caller waits
   tmux -S "$callback_socket" wait-for -S "$callback_event" # worker, once, after saving the result
   ```

   The signal carries nothing; read the file. On timeout, look at the worker
   instead of resending the task;
3. a status-line notice, read on your next turn (it won't wake an idle agent).

Paste callbacks into your pane only when it's reserved for agent input. Use
the same buffer recipe with a new buffer name, and give the worker the literal
socket and pane.

## 5. Retire

Keep the worker running while the dialogue is useful; retire it when the
caller decides. For Pi, send `/quit` and `Enter` in separate calls:

```bash
tmux -S "$socket" send-keys -t "$worker_pane" -l '/quit'
tmux -S "$socket" send-keys -t "$worker_pane" Enter
```

For other harnesses use their exit command; if you don't know it, say so
rather than killing the pane. Tmux closes the pane when the top-level command
exits.

## Long-running queues

A caller supervising several workers (as in
[dispatch-tickets](../dispatch-tickets/SKILL.md)) can use the harness
scheduler's reminders for later checks. Keep one pending reminder per purpose
and cancel it when done. Quiet output or elapsed time alone isn't failure;
check the worker and its evidence before deciding.
