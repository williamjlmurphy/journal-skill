---
name: delete
description: Remove an entry from the design journal and renumber the rest. Use for /journal:delete <n>.
---

# Delete an entry

Read `${CLAUDE_PLUGIN_ROOT}/references/common.md` first.

Confirm with the user first, naming the entry number and title, because the text is gone from the file (it survives only in the published page's history).

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/renumber.py" --journal <file> --delete <n>
```

It renumbers every entry, the side rail and the contents list. Links between entries inside bodies (`href="#e05"`) follow the renumbering. Then publish and report (see `common.md`), saying which numbers changed.
