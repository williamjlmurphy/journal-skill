---
name: theme
description: Switch the design journal page between light, dark and auto (follows the viewer system setting). Use for /journal:theme <light|dark|auto>.
---

# Theme

Read `${CLAUDE_PLUGIN_ROOT}/references/common.md` first.

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/set_theme.py" --journal <file> --theme <light|dark|auto>
```

Pages made before themes existed have no `data-theme` attribute; the script says so instead of guessing. Publish afterwards (see `common.md`).
