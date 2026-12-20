---
description: The site's CSS, written to _site/style.css as it is.
---
The whole stylesheet of the published site, after the old Zola site's Terminus look: light text on warm dark grey, one orange accent for the site name, page titles and links, the reader's own monospace font. Only the orange parts glow, and only the site name and page title carry faint scan lines; both effects go for readers who ask for reduced motion. Nothing is loaded from elsewhere. It's a `css` block, not `space-style`, so it styles the website and leaves the SilverBullet editor alone.

Contrast against the background (WCAG AA needs 4.5:1): text 15:1, accent 8.7:1, muted 6.7:1.

```css
:root {
  --bg: #211f1a;
  --fg: whitesmoke;
  --accent: rgb(255 168 106);
  --muted: #a6a5a3;
  --glow: 0 0 8px rgb(255 168 106 / .5);
  color-scheme: dark;
}
body {
  max-width: 49rem; margin: 0 auto; padding: 2rem 1.25rem 3rem;
  font: 1rem/1.6 ui-monospace, "Fira Code", "Cascadia Mono", "DejaVu Sans Mono", Menlo, Consolas, monospace;
  color: var(--fg); background: var(--bg);
}

/* SilverBullet writes paragraphs as <span class="p"> between <br/>s */
main > br { display: none; }
main > .p { display: block; margin: 0 0 1.25rem; }

a { color: var(--accent); text-underline-offset: .2em; text-shadow: var(--glow); }
a:hover { text-decoration-thickness: 2px; }
:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
.skip { position: absolute; left: -100vw; }
.skip:focus { left: 1rem; top: 1rem; padding: .25rem .5rem; background: var(--bg); }

/* The site name: an orange block, as on the old site */
header .site {
  display: inline-block; padding: .2rem .6rem; font-weight: bold; text-decoration: none; text-shadow: none;
  color: var(--bg); background: var(--accent); box-shadow: 0 0 12px rgb(255 168 106 / .45);
}
nav { display: flex; flex-wrap: wrap; gap: .25rem 1.25rem; margin: 1rem 0 2.5rem; }

h1, h2, h3, h4 { margin: 2rem 0 1rem; line-height: 1.3; }
h1 { font-size: 1.45rem; color: var(--accent); text-shadow: var(--glow);
     padding-bottom: .4rem; border-bottom: 3px dotted var(--accent); }
h2 { font-size: 1.25rem; }
h3 { font-size: 1.1rem; }
h4 { font-size: 1rem; }
header .site, h1 { background-image: repeating-linear-gradient(transparent 0 2px, rgb(0 0 0 / .12) 2px 4px); }

.date, aside, footer { color: var(--muted); }
blockquote { margin: 1.5rem 0; padding-left: 1rem; border-left: 2px solid var(--accent); color: var(--muted); }
hr { border: 0; border-top: 1px solid rgb(255 255 255 / .15); }
img { display: block; width: auto; height: auto; max-height: 20rem; margin: 1.5rem 0; }
pre, code { font: inherit; }
code { color: var(--accent); }
pre { padding: .75rem 1rem; overflow-x: auto; background: rgb(0 0 0 / .25); border: 1px solid rgb(255 255 255 / .1); }
pre code { color: var(--fg); }
table { width: 100%; border-collapse: collapse; }
th, td { padding: .35rem .75rem .35rem 0; text-align: left; vertical-align: top; border-bottom: 1px solid rgb(255 255 255 / .12); }
th { color: var(--muted); font-weight: normal; }
td:first-child { white-space: nowrap; color: var(--muted); }
aside.backlinks { margin-top: 3rem; }
footer { margin-top: 3rem; padding-top: .75rem; border-top: 1px solid rgb(255 255 255 / .15); font-size: .9rem; }

@media (prefers-reduced-motion: reduce) {
  a, h1 { text-shadow: none; }
  header .site { box-shadow: none; }
  header .site, h1 { background-image: none; }
}
@media print {
  body { color: #000; background: #fff; }
  nav, .skip { display: none; }
  a, h1, code { color: #000; text-shadow: none; }
}
```
