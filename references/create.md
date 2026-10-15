# Create a journal

Starts a new journal for the current project. Also runs when the project root has no `.journal.json`.

## 1. Read the project first

Do not interview first. Read `CLAUDE.md`, the README, any memory files, and `git log --reverse` (skim, do not dump). Form a guess for everything below.

## 2. Ask at most three short questions

Fill in your guesses so the user can just say yes.

1. Name and kicker. Example: title `Acme Design Journal`, kicker `Design journal`.
2. Why it started, for the prologue (one or two sentences). Offer your draft.
3. Where to save it. Default `marketing/journal/` if `marketing/` exists, else `docs/journal/`.

Also ask whether to backfill entries from history. Default no.

If the user already answered any of these in the command, skip that question.

## 3. Create the page

Write the prologue paragraphs to a scratchpad file (blank line between paragraphs), then run:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/new_journal.py" \
  --file marketing/journal/<name>-journal.html \
  --title "<Title>" --kicker "<Kicker>" \
  --headline "<Headline>" --standfirst "<One or two sentences under the headline>" \
  --prologue-title "Why this exists" --prologue <prologue.txt> \
  --footer "<Where it stands, one paragraph>" \
  --theme light
```

`--theme` is `light` (default), `dark` or `auto`; only ask if the user mentions it. It fills the template, creates `img/` beside the page, and writes `.journal.json` at the project root. It refuses to overwrite an existing file.

If the journal folder is not gitignored, say so in the reply. Do not edit `.gitignore` or commit.

## 4. Backfill (only if asked)

Add entries oldest first through `add_entry.py`, one per real decision found in the history. Same rules as the entry skill: no invented events, numbers or quotes. Fewer true entries beat many thin ones.

## 5. Publish privately

Load `artifact-design`, publish the file as a new private Artifact (icon word `book`), then save the URL as `artifact` in `.journal.json`.

## 6. Offer format and the first entry

End with one line offering `/journal:format` (look and entry length) and to write the first entry now with `/journal:entry`. Reply in 2 to 3 lines: file path, link, private (share from the Share menu).
