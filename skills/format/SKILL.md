---
name: format
description: Ask how the design journal should look and read (theme, accent colour, fonts, page width, text size, entry length, pictures, tone) and apply the answers. Use for /journal:format, or when the user wants to restyle the journal or change how long entries are.
---

# Format

Read `${CLAUDE_PLUGIN_ROOT}/references/common.md` first. This skill takes no arguments; it opens a form.

1. Ask with the `AskUserQuestion` tool (it shows a form). Use up to four questions in one call, each with a recommended first option, and let the user's "Other" text through:
   - Fonts: `editorial` (serif), `clean` (sans), `classic` (Georgia).
   - Theme: `light`, `dark` or `auto` (follows the viewer's system).
   - Accent colour: a few suggestions, or "Other" for a hex code.
   - Entry length: `short`, `medium`, `long`.
2. If more is needed (page width, text size, picture habits, tone notes), ask a second call. If `AskUserQuestion` is not available, ask the same questions in plain chat.
3. Apply the answers:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/set_format.py" --journal <file> \
  [--theme light|dark|auto] [--accent #RRGGBB] [--fonts editorial|clean|classic] \
  [--width narrow|standard|wide] [--text small|medium|large] \
  [--length short|medium|long] [--pictures often|when-real|never] [--notes "..."]
```

Look settings (theme, accent, fonts, width, text) change the journal page. Content settings (length, pictures, notes) are saved in `.journal.json` under `format` and used by every later entry. Pass only what the user chose. Turn a colour name into a hex code yourself.

4. Publish the page if the look changed (see `common.md`). Reply in two or three lines with what changed. Mention that `/journal:sync` can copy the new look into the template for future journals.
