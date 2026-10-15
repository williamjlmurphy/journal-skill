# journal skill

A Claude Code skill that keeps a project's design journal as one private web page (an Artifact), with one entry per design decision.

- `/journal create` starts a journal. Run this first. It also runs automatically when the project has no `.journal.json`.
- `/journal [description]` adds an entry. With no description it works out the topic from the conversation and recent commits. Say "preview" to see the draft before it is inserted.
- `/journal edit <n>` changes an existing entry in place.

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
  assets/journal-template.html  page CSS, side-rail script, empty skeleton
```

`add_entry.py` and `edit_entry.py` rely on exact markup in the page: `<article id="eNN" class="col">`, `<footer class="col">`, `</ol></nav>` (side rail) and the `<nav class="col contents">` block. Keep the template and any existing journals in step if you change them.

## Customising

- Voice and behaviour: edit `SKILL.md` and `references/voice.md`. They are plain-English instructions.
- Look of the page: edit the CSS in `assets/journal-template.html` (affects new journals; edit an existing journal's HTML to change that one).
- Entry fields or markup: edit `scripts/add_entry.py` and `scripts/edit_entry.py`.
- Per project: `.journal.json` at the project root sets the journal file, title and published link.

The local HTML file is the source of truth; the Artifact is its private published copy, republished to the same link on each change.

## Status

The scripts are tested end to end (create a page, add entries, footer replace, missing-image warning). The template was rebuilt from the handoff description, not copied from the Bravura journal, so compare its CSS with `bravura-journal.html` and port any differences. Not yet run as a live skill: triggering, topic inference, and the Artifact publish step.
