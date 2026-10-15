# journal skill

A Claude Code skill that keeps a project's design journal as one private web page (an Artifact), with one entry per design decision.

- `/journal create` starts a journal. Run this first. It also runs automatically when the project has no `.journal.json`.
- `/journal entry [description]` adds an entry. With no description it works out the topic from the conversation and recent commits. Say "preview" to see the draft before it is inserted.
- `/journal format` asks how the journal should look and read (style, colours, fonts, width, entry length, pictures) and applies it.
- `/journal edit <n>` changes an existing entry in place.
- `/journal delete <n>` removes an entry. `/journal reorder <n> <to>` reorders. Everything renumbers.
- `/journal theme <light|dark|auto>` switches the page theme.
- `/journal sync` compares the page's CSS with the template and fixes drift in either direction.

## Editing an entry

`/journal edit <n> [what to change]` rewrites entry `n` in place. Examples:

- `/journal edit 12 fix the typo in the second paragraph`
- `/journal edit 7 add the new onboarding screenshots`
- `/journal edit 3 retitle it "Two taps too many"`

How it works:

1. Claude reads entry `n` from the journal file, then works out which fields change: `category`, `date`, `title`, `body`, `lesson`. Fields not mentioned stay as they are. If `body` changes, the whole body is replaced, so Claude rewrites it in full.
2. `scripts/edit_entry.py` swaps the entry in place. Its number and position stay the same, and the side rail and contents line update to match.
3. Claude republishes the file to the same link, as with a new entry.

To remove or reorder entries use `delete` and `move`.

## Format

`/journal format` opens a short form (Claude's question tool) and applies your answers. You can set:

- Look, saved in the page: theme (light, dark, auto), accent colour, fonts (`editorial` serif, `clean` sans, `classic` Georgia), page width, text size.
- Content, saved in `.journal.json`: entry length (short is 2 to 3 paragraphs, medium 3 to 6, long 6 to 10), how often to include pictures, and free-text notes such as "dry, no jokes".

Every later `/journal entry` follows the saved content settings. After a look change, `/journal sync` can copy it into the template so future journals match.

## Deleting, reordering and inserting

- `/journal delete 4` removes entry 4 after Claude confirms the title with you.
- `/journal reorder 7 2` makes entry 7 become entry 2; entries 2 to 6 shift down one.
- `/journal entry` with "put it between 3 and 4" inserts a new entry as number 4 and shifts the rest up.

Each renumbers every entry, the side rail and the contents list. Links between entries inside bodies follow the renumbering.

## Theme

`/journal theme dark` (or `light`, or `auto` to follow the viewer's system setting). New journals default to light. Pages made before themes existed have no `data-theme` attribute, so the command refuses and tells you what to copy from the template.

## Sync

The page's CSS and side-rail script live in two places: each journal and `assets/journal-template.html`. If you tweak one, the other falls behind. `/journal sync` prints the differences and asks which side wins: the template overwrites the journal, or the journal overwrites the template so future journals match.

## Install

User-level, so it works in any project:

```
cp -r journal ~/.claude/skills/journal
```

Start a new session so the skill is listed.

## Layout

```
journal/
  SKILL.md                      entry point and add-entry workflow
  references/create.md          start-a-journal workflow
  references/voice.md           entry shape, wording rules, picture HTML
  scripts/new_journal.py        builds a page from the template, writes .journal.json
  scripts/add_entry.py          inserts an entry, updates rail and contents
  scripts/edit_entry.py         changes one existing entry
  scripts/renumber.py           deletes or reorders entries and renumbers
  scripts/set_format.py         applies /journal format answers
  scripts/set_theme.py          switches light, dark or auto
  scripts/check_drift.py        compares and syncs CSS between a journal and the template
  assets/journal-template.html  page CSS, side-rail script, empty skeleton
```

`add_entry.py` and `edit_entry.py` rely on exact markup in the page: `<article id="eNN" class="col">`, `<footer class="col">`, `</ol></nav>` (side rail) and the `<nav class="col contents">` block. Keep the template and any existing journals in step if you change them.

## Customising

- Voice and behaviour: edit `SKILL.md` and `references/voice.md`. They are plain-English instructions.
- Look of the page: edit the CSS in `assets/journal-template.html` (affects new journals; edit an existing journal's HTML to change that one).
- Entry fields or markup: edit `scripts/add_entry.py` and `scripts/edit_entry.py`. If you change the markup, update `scripts/renumber.py` too.
- Theme colours: the `:root` variables and the `html[data-theme="dark"]` block in the template.
- Per project: `.journal.json` at the project root sets the journal file, title and published link.

The local HTML file is the source of truth; the Artifact is its private published copy, republished to the same link on each change.

## Status

The scripts are tested end to end (create a page, add entries, footer replace, missing-image warning). The template was written from a description, not copied from an existing journal, so if you already have a journal page, compare its CSS with the template and port any differences. Not yet run as a live skill: triggering, topic inference, and the Artifact publish step.
