# Shared rules for every journal skill

Plugin files live under `${CLAUDE_PLUGIN_ROOT}` (scripts in `scripts/`, the page template in `assets/`, writing guides in `references/`).

## Project config

The journal's location and published URL are in `.journal.json` at the project root:

```json
{ "file": "marketing/journal/acme-journal.html", "title": "Acme Design Journal", "artifact": "https://claude.ai/artifact/..." }
```

`artifact` may be missing until the first publish. A `format` block may also be present (see the format skill).

If the project root has no `.journal.json`, run the `create` skill first (read `${CLAUDE_PLUGIN_ROOT}/references/create.md`), then carry on with the request.

## Publish

1. If `.journal.json` has an `artifact` URL: read it first with the Artifact tool (`action: "read"`). The tool requires it, and it shows edits made elsewhere. Merge anything someone else changed, then publish the local file to the same `url`, passing new images in `files`.
2. If there is no URL: publish a new private page (icon word `book`) and save the URL into `.journal.json`.

Load the `artifact-design` skill before the first publish of a page.

## Report

Two or three lines: what changed, the link, anything skipped. Say the page is private and can be shared from the Share menu. Do not suggest other ways to host it.

## Never

- Never commit or push. The user decides about git.
- Never fabricate content, numbers, screenshots or quotes.
- Never overwrite a published page without reading it first.
- Keep chat replies terse. The journal text itself is normal prose.
