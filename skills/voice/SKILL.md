---
name: voice
description: Speak answers aloud through the bq queue (voicept/voiceen), fire-and-forget.
disable-model-invocation: true
compatibility: Requires bq, voicept/voiceen, and local audio playback.
---

# Voice

Voice stays on until the user asks to stop. Keep writing the answer as usual;
speak the useful answer or question (or the text you were asked to read), and
keep routine progress silent. When the user's own instructions describe their
voice setup (language, tone, when to speak), follow those; the command below is
the default.

`bq`, `voicept` (Portuguese) and `voiceen` (English) are installed and
maintained by the user, so submit directly, without checks. One call through
the ordinary shell, text single-quoted as literal data:

```bash
bq --label pi-voice --json --cwd "$(pwd)" --concurrency-key audio-playback --stdin -- bash -lc voicept <<< 'Filhote, agora eu consigo gritar, mano.'
```

For English, swap `voicept` for `voiceen`. Acceptance means queued, so move on:
no waiting, polling, or completion message. If `bq` itself reports an error,
say so in a line and carry on in writing; don't retry (that could speak twice)
or debug playback.
