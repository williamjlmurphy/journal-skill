---
name: reorder
description: Move an entry to a different position in the design journal and renumber. Use for /journal:reorder <n> <to>.
---

# Reorder entries

Read `${CLAUDE_PLUGIN_ROOT}/references/common.md` first.

`/journal:reorder <n> <to>` makes entry `n` become entry `to`; the entries in between shift by one.

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/renumber.py" --journal <file> --reorder <n> --to <to>
```

It renumbers every entry, the side rail and the contents list. Links between entries inside bodies follow the renumbering. Then publish and report (see `common.md`), saying which numbers changed. To insert a new entry between others, use the `entry` skill with `--at`.
