---
description: The site's CSS, written to _site/style.css as it is.
---
The whole stylesheet of the published site, after the old Zola site's Terminus look: warm off-white text on warm dark grey, one amber accent, like an old CRT, for the site name, page titles and links, the reader's own monospace font. Only the amber parts glow, and only the site name and page title carry faint scan lines; both effects go for readers who ask for reduced motion. Nothing is loaded from elsewhere. It's a `css` block, not `space-style`, so it styles the website and leaves the SilverBullet editor alone.

Every colour shares the amber's hue (38° to 41°), so the page reads as one palette; lines and panels are tints of the text and background colours. Contrast against the background (WCAG AA needs 4.5:1): text 13.4:1, amber 9:1, muted 6.7:1.

```css
:root {
  --bg: #221e17;                     /* warm dark grey */
  --fg: #efe6d4;                     /* warm off-white */
  --muted: #b2a388;                  /* dates, captions, table heads */
  --accent: #ffb000;                 /* CRT amber */
  --rule: rgb(239 230 212 / .14);    /* lines: --fg, faint */
  --panel: rgb(0 0 0 / .22);         /* code blocks: --bg, darker */
  --glow: 0 0 8px rgb(255 176 0 / .5);
  color-scheme: dark;
}
body {
  max-width: 49rem; margin: 0 auto; padding: 2rem 1.25rem 3rem;
  font: 1rem/1.6 ui-monospace, "Fira Code", "Cascadia Mono", "DejaVu Sans Mono", Menlo, Consolas, monospace;
  color: var(--fg); background: var(--bg);
}

/* SilverBullet writes paragraphs as <span class="p"> between <br/>s */
main > br { display: none; }
main > .p { display: flow-root; margin: 0 0 1.25rem; }  /* flow-root: stays a column beside a floated picture */

a { color: var(--accent); text-underline-offset: .2em; text-shadow: var(--glow); }
a:hover { text-decoration-thickness: 2px; }
/* The feed icon: inline SVG in the link's colour, with the same glow */
a.feed { text-decoration: none; }
a.feed svg { width: 1em; height: 1em; vertical-align: -.1em; fill: currentColor; filter: drop-shadow(0 0 4px rgb(255 176 0 / .5)); }
:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
::selection { color: var(--bg); background: var(--accent); text-shadow: none; }
.skip { position: absolute; left: -100vw; }
.skip:focus { left: 1rem; top: 1rem; padding: .25rem .5rem; background: var(--bg); }

/* The site name: an amber block */
header .site {
  display: inline-block; padding: .2rem .6rem; font-weight: bold; text-decoration: none; text-shadow: none;
  color: var(--bg); background: var(--accent); box-shadow: 0 0 12px rgb(255 176 0 / .45);
}
nav { display: flex; flex-wrap: wrap; gap: .25rem 1.25rem; margin: 1rem 0 2.5rem; }

h1, h2, h3, h4 { margin: 2rem 0 1rem; line-height: 1.3; }
h1 { font-size: 1.45rem; color: var(--accent); text-shadow: var(--glow);
     padding-bottom: .4rem; border-bottom: 3px dotted var(--accent); }
h2 { font-size: 1.25rem; }
h3 { font-size: 1.1rem; }
h4 { font-size: 1rem; }
header .site, h1 { background-image: repeating-linear-gradient(transparent 0 2px, rgb(0 0 0 / .12) 2px 4px); }

.date, aside, footer, th, td:first-child { color: var(--muted); }
blockquote { display: flow-root; margin: 1.5rem 0; padding-left: 1rem; border-left: 2px solid var(--accent); color: var(--muted); }
hr { border: 0; border-top: 1px solid var(--rule); }
img { display: block; width: auto; height: auto; max-height: 20rem; margin: 1.5rem 0; }
/* The home page portrait sits left of the introduction; the next section starts below it */
img[src*="images/profile1"] { float: left; max-height: 13rem; margin: .25rem 1.75rem 1rem 0; }
img[src*="images/profile2"] { float: right; max-height: 15rem; margin: .25rem 0 1rem 1.75rem; }
main > .p:has(> img) { display: block; }  /* the float itself must stick out */
main h2, main ul, main ol { clear: both; }
@media (max-width: 40rem) { img[src*="images/profile"] { float: none; } }
/* The portraits as a small CRT screen: a light warm tint, a tube's curved corners, and two masks that let
   the page show through: faint scan lines on every third row, and darker edges like a tube's vignette */
img[src*="images/profile"] {
  filter: sepia(.35) saturate(1.4) brightness(.95);
  border-radius: 14% / 12%;
  mask-image:
    repeating-linear-gradient(#000 0 2px, rgb(0 0 0 / .8) 2px 3px),
    radial-gradient(ellipse at center, #000 55%, rgb(0 0 0 / .55) 100%);
  mask-composite: intersect;
}
pre, code { font: inherit; }
code { color: var(--accent); }
pre { padding: .75rem 1rem; overflow-x: auto; background: var(--panel); border: 1px solid var(--rule); }
pre code { color: var(--fg); }
table { width: 100%; margin-bottom: 1.25rem; border-collapse: collapse; }
th, td { padding: .35rem .75rem .35rem 0; text-align: left; vertical-align: top; border-bottom: 1px solid var(--rule); }
th { font-weight: normal; }
td:first-child { white-space: nowrap; }
aside.backlinks { margin-top: 3rem; }
footer { margin-top: 3rem; padding-top: .75rem; border-top: 1px solid var(--rule); font-size: .9rem; }

@media (prefers-reduced-motion: reduce) {
  a, h1 { text-shadow: none; }
  a.feed svg { filter: none; }
  header .site { box-shadow: none; }
  header .site, h1 { background-image: none; }
}
@media print {
  body { color: #000; background: #fff; }
  nav, .skip { display: none; }
  a, h1, code { color: #000; text-shadow: none; }
}
```
