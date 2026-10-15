---
name: journal
description: Add an entry to the project's design journal, or start a new journal. Use when the user runs /journal, or asks to "journal this", "log this decision", "add a journal entry", "fix journal entry 12", or "start a design journal". The journal is one private web page (an Artifact) with one entry per design decision: what looked right, what went wrong, what replaced it, and a lesson. `/journal [description]` adds an entry; `/journal edit <n>` changes an existing entry; `/journal create` starts a journal (also runs automatically when the project has no .journal.json).
---

# /journal

Keeps a design journal for the current project. One web page, one entry per design decision.

- `/journal [description]` adds one entry. A description is the topic. With none, work the topic out yourself (step 1).
- `/journal edit <n>` changes an existing entry (see Editing an entry).
- `/journal create` starts a new journal. If the project root has no `.journal.json`, do this first, then offer the entry. Follow `references/create.md` and stop reading here.

Skill files live in `~/.claude/skills/journal/`. The journal's location and published URL are in `.journal.json` at the project root:

```json
{ "file": "marketing/journal/bravura-journal.html", "title": "Bravura Design Journal", "artifact": "https://claude.ai/artifact/..." }
```

`artifact` may be missing until the first publish.

## Adding an entry

### 1. Decide the topic

A description from the user wins. Otherwise:

1. Read the date of the last entry in the journal file.
2. Look at the conversation so far, `git log --since=<that date> --stat`, and `git status`.
3. Pick the one change that carries a decision (something tried, something that went wrong, something that replaced it). Skip pure churn: dependency bumps, typo fixes, formatting.
4. If several qualify, write the biggest and mention the others in your reply.

If nothing carries a decision, say so and stop. Do not pad the journal.

### 2. Write it in the journal's voice

Read `references/voice.md`, then read the last two entries in the journal so the new one matches. Never invent events, numbers, screen names or quotes. If you do not know a fact, look in the code, the commits or the conversation, or leave the sentence out.

### 3. Pictures

Only add a picture when a real one exists or is cheap to take (simulator, browser pane, a file the user gave you). Copy it into the `img/` folder next to the journal file. Never invent or mock one. Skip the picture rather than fake it. The HTML snippets are in `voice.md`.

### 3b. Preview (only if the user asked for one)

If the user said "preview" or "show me first", print the drafted entry (title, category, date, body, lesson) in chat and wait for a yes or edits. Otherwise skip this and insert.

### 4. Insert it

Write the spec to your scratchpad, not the project:

```json
{ "category": "Website", "date": "Oct 2026", "title": "A second front door",
  "body": ["Plain strings become <p>.", "<div class=\"strips\">...raw html blocks...</div>"],
  "lesson": "One sentence." }
```

Run:

```
python3 ~/.claude/skills/journal/scripts/add_entry.py --journal <file> --spec <spec.json> [--footer "..."]
```

It numbers the entry (highest `eNN` + 1), places it before the closing footer, adds the side-rail link and the contents line, warns about missing image files, and prints `{"id": "e25", "number": 25}`.

Pass `--footer` only when the project's state changed enough that the closing "Where it stands" paragraph is now wrong. Otherwise leave it.

### 5. Publish

1. If `.journal.json` has an `artifact` URL: read it first with the Artifact tool (`action: "read"`). The tool requires it, and it shows edits made elsewhere. Merge anything someone else changed, then publish the local file to the same `url`, passing new images in `files`.
2. If there is no URL: publish a new private page (icon word `book`) and save the URL into `.journal.json`.

Load the `artifact-design` skill before the first publish of a page.

### 6. Report

Two or three lines: entry number and title, the link, anything skipped. Say the page is private and can be shared from the Share menu. Do not suggest other ways to host it.

## Editing an entry

`/journal edit <n> [what to change]` changes entry `n` in place. Read the entry in the journal file first. Write a spec with only the fields that change (`category`, `date`, `title`, `body`, `lesson`; `body` replaces the whole body) and run:

```
python3 ~/.claude/skills/journal/scripts/edit_entry.py --journal <file> --number <n> --spec <spec.json>
```

It keeps the entry's number and position and updates the rail and contents. Then publish and report as in steps 5 and 6. Reordering is not supported, because entry numbers are fixed.

## Never

- Never commit or push. The user decides about git.
- Never fabricate content, numbers, screenshots or quotes.
- Never overwrite a published page without reading it first.
- Keep chat replies terse. The journal text itself is normal prose.
