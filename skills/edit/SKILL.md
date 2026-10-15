---
name: edit
description: Change an existing entry in the design journal (typo, new picture, new title, rewritten body). Use for /journal:edit <n> [what to change], or when the user asks to fix or update a journal entry.
---

# Edit an entry

Read `${CLAUDE_PLUGIN_ROOT}/references/common.md` first.

Read entry `n` in the journal file first. Write a spec with only the fields that change (`category`, `date`, `title`, `body`, `lesson`; `body` replaces the whole body, so write it out in full) and run:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/edit_entry.py" --journal <file> --number <n> --spec <spec.json>
```

It keeps the entry's number and position and updates the side rail and contents. Follow `voice.md` and the `format` block as when adding an entry. Then publish and report (see `common.md`).
