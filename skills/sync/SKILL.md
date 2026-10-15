---
name: sync
description: Check whether the design journal page CSS has drifted from the plugin template and sync either direction. Use for /journal:sync.
---

# Sync (CSS drift)

Read `${CLAUDE_PLUGIN_ROOT}/references/common.md` first.

The page's CSS and side-rail script exist twice: in each journal and in `${CLAUDE_PLUGIN_ROOT}/assets/journal-template.html`. Compare them:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/check_drift.py" --journal <file>
```

It prints a diff, or "in sync". Show the user the differences in plain words and ask which side should win. Then rerun with `--apply template` (the journal takes the template's look) or `--apply journal` (the template takes the journal's look, so future journals match). Never pick a side without asking. If the journal changed, publish afterwards (see `common.md`).
