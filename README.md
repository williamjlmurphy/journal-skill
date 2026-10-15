# journal

A Claude Code plugin that keeps a project's design journal as one private web page (an Artifact), with one entry per design decision: what looked right, what went wrong, what replaced it, and a lesson.

Each command is its own skill, so they autocomplete as `/journal:<name>`.

## Install

```
/plugin marketplace add humanpersoninc/journal-skill
/plugin install journal@journal-skill
```

Then start a new session.

## Commands

Start here:

| Command | What it does |
| :- | :- |
| `/journal:create` | Starts a journal. Run this first. Every other command runs it automatically if the project has no `.journal.json`. |
| `/journal:format` | Opens a short form: theme, accent colour, fonts, page width, text size, entry length, how many pictures, tone notes. |
| `/journal:entry [description]` | Adds an entry. With no description it works out the topic from the conversation and recent commits. Say "preview" to see the draft first. |
| `/journal:edit <n> [change]` | Rewrites entry `n` in place. |
| `/journal:delete <n>` | Removes entry `n` after confirming, then renumbers. |
| `/journal:reorder <n> <to>` | Makes entry `n` become entry `to`, then renumbers. |
| `/journal:theme <light\|dark\|auto>` | Switches the page theme. `auto` follows the viewer's system. |
| `/journal:sync` | Compares the page's CSS with the template and fixes drift in either direction. |

## How it works

The local HTML file (for example `marketing/journal/acme-journal.html`) is the source of truth. The Artifact is its private published copy, republished to the same link after each change. `.journal.json` at the project root records the file, title, link and content settings.

Look settings from `/journal:format` are saved in the page. Content settings (entry length, pictures, notes) are saved in `.journal.json` and followed by every later entry.

Examples:

- `/journal:edit 12 fix the typo in the second paragraph`
- `/journal:reorder 7 2` shifts entries 2 to 6 down one.
- `/journal:entry put it between 3 and 4` inserts a new entry as number 4.

Deleting, reordering and inserting renumber every entry, the side rail and the contents list. Links between entries inside bodies follow.

## Sync

The page's CSS and side-rail script live in two places: each journal and `assets/journal-template.html`. If you tweak one, the other falls behind. `/journal:sync` prints the differences and asks which side wins.

## Layout

```
.claude-plugin/plugin.json      plugin manifest
.claude-plugin/marketplace.json lets the repo be added as a marketplace
skills/<name>/SKILL.md          one skill per command
references/common.md            shared rules: config, publish, report, never
references/create.md            start-a-journal workflow
references/voice.md             entry shape, wording rules, picture HTML
scripts/new_journal.py          builds a page from the template, writes .journal.json
scripts/add_entry.py            inserts an entry (optionally at a position)
scripts/edit_entry.py           changes one existing entry
scripts/renumber.py             deletes or reorders entries and renumbers
scripts/set_format.py           applies /journal:format answers
scripts/set_theme.py            switches light, dark or auto
scripts/check_drift.py          compares and syncs CSS between a journal and the template
assets/journal-template.html    page CSS, side-rail script, empty skeleton
```

## Customising

- Behaviour: edit the skill in `skills/<name>/SKILL.md`. They are plain-English instructions.
- Voice and wording: edit `references/voice.md`.
- Look of the page: edit the CSS in `assets/journal-template.html` (new journals), and see `/journal:sync` for existing ones. Theme colours are the `:root` variables and the `html[data-theme="dark"]` block.
- Entry markup: edit `scripts/add_entry.py` and `scripts/edit_entry.py`, and update `scripts/renumber.py` too. They rely on exact markup: `<article id="eNN" class="col">`, `<footer class="col">`, `</ol></nav>` (side rail) and the `<nav class="col contents">` block.

## Status

The scripts are tested end to end (create a page, add, edit, delete, reorder, insert, theme, format, drift check). The template was written from a description, not copied from an existing journal, so if you already have a journal page, run `/journal:sync` to compare. Not yet run as a live plugin: skill triggering, the format form, and the Artifact publish step.
