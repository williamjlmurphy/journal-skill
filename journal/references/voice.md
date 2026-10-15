# Voice and entry shape

## Entry anatomy

Meta line (`Entry NN`, category, date), then `<h2>` title, then paragraphs, then optional pictures, then one `Lesson` line. `add_entry.py` builds the frame; you supply `category`, `date`, `title`, `body`, `lesson`.

A typical entry is 3 to 6 paragraphs:

1. What the thing was and why it looked right.
2. What went wrong, concretely (what a person saw or what broke).
3. What replaced it and how it works now.
4. Optional: what it cost or what is still open.

## Voice

- Plain, direct sentences. Written for someone who did not build the app.
- Past tense for what was wrong. Present tense for how it works now.
- Specifics over adjectives: numbers, screen names, file names, counts.
- Own the wrong turns. Say "we assumed" and "that was wrong", not "it turned out".
- Titles are short noun phrases with a little tension ("A second front door"). Not full sentences, not questions.
- The lesson is one sentence that would hold for a different app.

Avoid:

- Em-dash asides.
- "Not X, but Y" constructions.
- A colon followed by a reveal.
- Scare quotes.
- Stock phrases: "worth noting", "it turns out", "at the end of the day", "game changer".
- Emoji.
- Heavy emphasis. A single `<em>` now and then is the limit.

Plain strings in `body` become `<p>`. Inline `<em>`, `<code>` and `<a>` are allowed. A string that starts with `<` is inserted as raw HTML.

## Picture patterns

All image paths are relative to the journal file, for example `img/e25-home.png`. Always include `alt` text that says what the screenshot shows.

Portrait phone screenshots (frame ratio 1206:2622), two across:

```html
<div class="shots">
  <figure><img src="img/e25-a.png" alt="Home screen with an empty list"><figcaption>Before</figcaption></figure>
  <figure><img src="img/e25-b.png" alt="Home screen with the first item"><figcaption>After</figcaption></figure>
</div>
```

Three across: `<div class="shots three">`.

Wide screenshots, full column width:

```html
<div class="strips">
  <figure><img src="img/e25-site.png" alt="Landing page hero"><figcaption>Landing page</figcaption></figure>
</div>
```

For a small wide screenshot: `<div class="strips" style="max-width:440px;margin-inline:auto">`.

Number tiles:

```html
<div class="km">
  <div><b>24</b><span>screens</span></div>
  <div><b>3</b><span>rewrites</span></div>
</div>
```

Use number tiles only for numbers you can source.
