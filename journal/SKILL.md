---
name: journal
description: Keep a project's design journal: add an entry, edit, delete or reorder entries, set the format, or start a new journal. Use when the user runs /journal, or asks to "journal this", "log this decision", "add a journal entry", "fix journal entry 12", or "start a design journal". The journal is one private web page (an Artifact) with one entry per design decision: what looked right, what went wrong, what replaced it, and a lesson. `/journal entry [description]` adds an entry; `/journal format` asks how the journal should look and read; `/journal edit <n>` changes an existing entry; `/journal delete <n>`, `/journal reorder <n> <to>` and `/journal theme <light|dark|auto>` reshape the journal; `/journal sync` checks the page's CSS against the template; `/journal create` starts a journal (also runs automatically when the project has no .journal.json).
---

# /journal

Keeps a design journal for the current project. One web page, one entry per design decision.

- `/journal entry [description]` adds one entry. A description is the topic. With none, work the topic out yourself (step 1).
- `/journal format` asks the user how the journal should look and read, then applies it. See Format.
- A bare `/journal` with no subcommand: if the project has a journal, list these commands in a few lines; if not, run create.
- `/journal edit <n>` changes an existing entry. `/journal delete <n>` and `/journal reorder <n> <to>` remove or reorder entries. `/journal theme <light|dark|auto>` changes the page theme. `/journal sync` checks for CSS drift. See the sections below.
- `/journal create` starts a new journal. If the project root has no `.journal.json`, any other subcommand runs this first, then continues. Follow `references/create.md` and stop reading here.

Skill files live in `~/.claude/skills/journal/`. The journal's location and published URL are in `.journal.json` at the project root:

```json
{ "file": "marketing/journal/acme-journal.html", "title": "Acme Design Journal", "artifact": "https://claude.ai/artifact/..." }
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

Read `references/voice.md`, then read the last two entries in the journal so the new one matches. If `.journal.json` has a `format` block, follow it: `length` (short is 2 to 3 paragraphs, medium 3 to 6, long 6 to 10), `pictures` (`often`: add one whenever a real one exists; `when-real`: only if clearly useful; `never`: none) and `notes` (free-text style asks from the user, which win over `voice.md` where they conflict). Never invent events, numbers, screen names or quotes. If you do not know a fact, look in the code, the commits or the conversation, or leave the sentence out.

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
python3 ~/.claude/skills/journal/scripts/add_entry.py --journal <file> --spec <spec.json> [--footer "..."] [--at <n>]
```

Add `--at <n>` to insert the entry as number `n` between existing ones. Later entries shift up and everything is renumbered.

It numbers the entry (highest `eNN` + 1), places it before the closing footer, adds the side-rail link and the contents line, warns about missing image files, and prints `{"id": "e25", "number": 25}`.

Pass `--footer` only when the project's state changed enough that the closing "Where it stands" paragraph is now wrong. Otherwise leave it.

### 5. Publish

1. If `.journal.json` has an `artifact` URL: read it first with the Artifact tool (`action: "read"`). The tool requires it, and it shows edits made elsewhere. Merge anything someone else changed, then publish the local file to the same `url`, passing new images in `files`.
2. If there is no URL: publish a new private page (icon word `book`) and save the URL into `.journal.json`.

Load the `artifact-design` skill before the first publish of a page.

### 6. Report

Two or three lines: entry number and title, the link, anything skipped. Say the page is private and can be shared from the Share menu. Do not suggest other ways to host it.

## Format

`/journal format` lets the user say how the journal should look and read. It takes no arguments; it opens a form.

1. Ask with the `AskUserQuestion` tool (it shows a form). Use up to four questions in one call, each with a recommended first option, and let the user's "Other" text through:
   - Style: fonts `editorial` (serif), `clean` (sans), `classic` (Georgia), plus theme `light`, `dark` or `auto`. Two questions.
   - Accent colour: a few suggestions, or "Other" for a hex code.
   - Entry length: `short`, `medium`, `long`.
2. If more is needed (page width, text size, picture habits, tone notes), ask a second call. If `AskUserQuestion` is not available, ask the same questions in plain chat.
3. Apply the answers:

```
python3 ~/.claude/skills/journal/scripts/set_format.py --journal <file> \
  [--theme light|dark|auto] [--accent #RRGGBB] [--fonts editorial|clean|classic] \
  [--width narrow|standard|wide] [--text small|medium|large] \
  [--length short|medium|long] [--pictures often|when-real|never] [--notes "..."]
```

   Look settings (theme, accent, fonts, width, text) change the journal page. Content settings (length, pictures, notes) are saved in `.journal.json` under `format` and used by every later entry. Pass only what the user chose. Turn a colour name into a hex code yourself.
4. Publish the page if the look changed. Reply in two or three lines with what changed. Mention that `/journal sync` can copy the new look into the template for future journals.

## Editing an entry

`/journal edit <n> [what to change]` changes entry `n` in place. Read the entry in the journal file first. Write a spec with only the fields that change (`category`, `date`, `title`, `body`, `lesson`; `body` replaces the whole body) and run:

```
python3 ~/.claude/skills/journal/scripts/edit_entry.py --journal <file> --number <n> --spec <spec.json>
```

It keeps the entry's number and position and updates the rail and contents. Then publish and report as in steps 5 and 6. 

## Deleting and reordering entries

`/journal delete <n>` removes entry `n`. `/journal reorder <n> <to>` makes entry `n` become entry `to`. Confirm a delete with the user first, naming the entry title, because the text is gone from the file (it stays in the published page's history only).

```
python3 ~/.claude/skills/journal/scripts/renumber.py --journal <file> --delete <n>
python3 ~/.claude/skills/journal/scripts/renumber.py --journal <file> --reorder <n> --to <to>
```

Both renumber every entry, the side rail and the contents list. Links between entries inside bodies (`href="#e05"`) follow the renumbering. Then publish and report as in steps 5 and 6, and say which numbers changed.

## Theme

`/journal theme <light|dark|auto>` switches the page (`auto` follows the viewer's system setting):

```
python3 ~/.claude/skills/journal/scripts/set_theme.py --journal <file> --theme <mode>
```

Pages made before themes existed have no `data-theme` attribute; the script says so instead of guessing. Publish afterwards.

## Sync (CSS drift)

The page's CSS and side-rail script exist twice: in each journal and in `assets/journal-template.html`. `/journal sync` compares them:

```
python3 ~/.claude/skills/journal/scripts/check_drift.py --journal <file>
```

It prints a diff, or "in sync". Show the user the differences in plain words and ask which side should win. Then rerun with `--apply template` (journal takes the template's look) or `--apply journal` (the template takes the journal's look, so future journals match). Never pick a side without asking. If the journal changed, publish afterwards.

## Never

- Never commit or push. The user decides about git.
- Never fabricate content, numbers, screenshots or quotes.
- Never overwrite a published page without reading it first.
- Keep chat replies terse. The journal text itself is normal prose.
