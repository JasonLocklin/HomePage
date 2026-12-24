---
description: The site's colours, in one place.
---
Every colour of the website, its feed, the diagrams and the editor's [[Library/Site/Amber CRT]] theme. Change one here, reload SilverBullet (**System: Reload**), and run **Site: Build**. The lines and glows are tints of these colours, so they follow.

It is a `space-style` block, so the editor reads it itself. [[Library/Site/Templates]] puts it at the top of the site's stylesheet, and [[Library/Site/Extras]] into each diagram's picture. The portraits are the exception: their amber is in the picture files (`tools/crt_image.py`).

All of them share the amber's hue (38° to 41°), so a page reads as one palette. Contrast against the background (WCAG AA needs 4.5:1): text 13.4:1, amber 9:1, muted 6.7:1.

```space-style
:root {
  --bg: #221e17;             /* warm dark grey */
  --fg: #efe6d4;             /* warm off-white */
  --muted: #b2a388;          /* dates, captions, table heads */
  --accent: #ffb000;         /* CRT amber: links, headings, diagrams */
  --accent-light: #ffd27a;   /* brackets in code */
  --accent-dark: #c98c00;    /* the diagrams' minor lines */
  --comment: #c9a46e;        /* comments in code: warm tan */
  --rule: color-mix(in srgb, var(--fg) 14%, transparent);   /* lines: the text colour, faint */
  --panel: rgb(0 0 0 / .22);                                /* code blocks: the background, darker */
}
```
