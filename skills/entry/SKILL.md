---
name: entry
description: Add one entry to the project design journal. Use for /journal:entry [description], or when the user asks to "journal this", "log this decision" or "add a journal entry". With no description, work out the topic from the conversation and recent commits. Say "preview" to see the draft before it is inserted.
---

# Add an entry

Read `${CLAUDE_PLUGIN_ROOT}/references/common.md` first (config, publish, report, rules).

## 1. Decide the topic

A description from the user wins. Otherwise:

1. Read the date of the last entry in the journal file.
2. Look at the conversation so far, `git log --since=<that date> --stat`, and `git status`.
3. Pick the one change that carries a decision (something tried, something that went wrong, something that replaced it). Skip pure churn: dependency bumps, typo fixes, formatting.
4. If several qualify, write the biggest and mention the others in your reply.

If nothing carries a decision, say so and stop. Do not pad the journal.

## 2. Write it in the journal's voice

Read `${CLAUDE_PLUGIN_ROOT}/references/voice.md`, then read the last two entries in the journal so the new one matches. If `.journal.json` has a `format` block, follow it: `length` (short is 2 to 3 paragraphs, medium 3 to 6, long 6 to 10), `pictures` (`often`: add one whenever a real one exists; `when-real`: only if clearly useful; `never`: none) and `notes` (free-text style asks from the user, which win over `voice.md` where they conflict). Never invent events, numbers, screen names or quotes. If you do not know a fact, look in the code, the commits or the conversation, or leave the sentence out.

## 3. Pictures

Only add a picture when a real one exists or is cheap to take (simulator, browser pane, a file the user gave you). Copy it into the `img/` folder next to the journal file. Never invent or mock one. Skip the picture rather than fake it. The HTML snippets are in `voice.md`.

## 4. Preview (only if the user asked for one)

If the user said "preview" or "show me first", print the drafted entry (title, category, date, body, lesson) in chat and wait for a yes or edits. Otherwise skip this and insert.

## 5. Insert it

Write the spec to your scratchpad, not the project:

```json
{ "category": "Website", "date": "Oct 2026", "title": "A second front door",
  "body": ["Plain strings become <p>.", "<div class=\"strips\">...raw html blocks...</div>"],
  "lesson": "One sentence." }
```

Run:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/add_entry.py" --journal <file> --spec <spec.json> [--footer "..."] [--at <n>]
```

`--at <n>` inserts the entry as number `n` between existing ones. Later entries shift up and everything is renumbered. Without it, the entry goes at the end.

It places the entry before the closing footer, adds the side-rail link and the contents line, warns about missing image files, and prints `{"id": "e25", "number": 25}`. Pass `--footer` only when the project's state changed enough that the closing "Where it stands" paragraph is now wrong.

## 6. Publish and report

Follow Publish and Report in `common.md`. Give the entry number and title.
