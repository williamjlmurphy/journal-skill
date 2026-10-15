# journal skill

A Claude Code skill that keeps a project's design journal as one private web page (an Artifact), with one entry per design decision.

- `/journal create` starts a journal. Run this first. It also runs automatically when the project has no `.journal.json`.
- `/journal [description]` adds an entry. With no description it works out the topic from the conversation and recent commits.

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

`add_entry.py` relies on exact markup in the page: `<article id="eNN" class="col">`, `<footer class="col">`, `</ol></nav>` (side rail) and the `<nav class="col contents">` block. Keep the template and any existing journals in step if you change them.

## Status

The scripts are tested end to end (create a page, add entries, footer replace, missing-image warning). The template was rebuilt from the handoff description, not copied from the Bravura journal, so compare its CSS with `bravura-journal.html` and port any differences. Not yet run as a live skill: triggering, topic inference, and the Artifact publish step.
