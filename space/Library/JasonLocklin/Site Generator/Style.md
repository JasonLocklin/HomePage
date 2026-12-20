---
description: The site's CSS, written to _site/style.css as it is.
---
The whole stylesheet of the published site: an amber monochrome CRT terminal. One phosphor colour on near-black, the reader's own monospace font, faint scan lines, a blinking cursor (still for readers who ask for reduced motion). Nothing is loaded from elsewhere. It's a `css` block, not `space-style`, so it styles the website and leaves the SilverBullet editor alone.

Both amber shades pass WCAG AA against the background: `--fg` is about 10.5:1, `--dim` about 6.5:1.

```css
:root {
  --bg: #140d00;
  --fg: #ffb000;
  --dim: #c98a00;
  color-scheme: dark;
}
html { background: var(--bg); }
body {
  max-width: 46rem; margin: 0 auto; padding: 1.5rem 1rem 3rem;
  font: 1rem/1.65 ui-monospace, "Cascadia Mono", "DejaVu Sans Mono", Menlo, Consolas, monospace;
  color: var(--fg); background: var(--bg);
  text-shadow: 0 0 .2em rgb(255 176 0 / .35);
}
body::after {
  content: ""; position: fixed; inset: 0; pointer-events: none;
  background: repeating-linear-gradient(transparent 0 2px, rgb(0 0 0 / .2) 2px 3px);
}

/* SilverBullet writes paragraphs as <span class="p"> between <br/>s */
main > br { display: none; }
main > .p { display: block; margin: 0 0 1rem; }

a { color: var(--fg); text-underline-offset: .2em; }
a:hover { color: var(--bg); background: var(--fg); text-shadow: none; text-decoration: none; }
:focus-visible { outline: 2px solid var(--fg); outline-offset: 2px; }
::selection { color: var(--bg); background: var(--fg); text-shadow: none; }
.skip { position: absolute; left: -100vw; }
.skip:focus { left: 1rem; top: 1rem; padding: .25rem .5rem; background: var(--bg); }

header { margin-bottom: 2rem; padding-bottom: .75rem; border-bottom: 1px dashed var(--dim); }
header .site { font-weight: bold; text-decoration: none; }
header .site::before { content: "> " / ""; }
header .site::after {
  content: ""; display: inline-block; width: .6em; height: 1.1em; margin-left: .2em;
  vertical-align: text-bottom; background: currentColor; animation: blink 1.1s steps(1) infinite;
}
@keyframes blink { 50% { opacity: 0; } }
@media (prefers-reduced-motion: reduce) { header .site::after { animation: none; } }
nav { display: flex; flex-wrap: wrap; gap: .25rem 1.25rem; margin-top: .5rem; }

h1, h2, h3, h4 { margin: 2rem 0 .75rem; font-size: 1rem; line-height: 1.3; text-transform: uppercase; letter-spacing: .08em; }
h1 { font-size: 1.35rem; }
h1 + .date { margin-top: -.5rem; }
.date, aside, footer { color: var(--dim); }
blockquote { margin: 1.5rem 0; padding-left: 1rem; border-left: 2px solid var(--dim); }
hr { border: 0; border-top: 1px dashed var(--dim); }
img {
  display: block; width: auto; height: auto; max-height: 20rem; margin: 1.5rem 0;
  filter: grayscale(1) sepia(1) saturate(4) hue-rotate(-8deg) brightness(.85);
}
pre, code { font: inherit; }
pre { padding: .75rem; overflow-x: auto; border: 1px solid var(--dim); }
table { width: 100%; border-collapse: collapse; }
th, td { padding: .3rem .75rem .3rem 0; text-align: left; vertical-align: top; border-bottom: 1px dashed var(--dim); }
td:first-child { white-space: nowrap; }
aside.backlinks { margin-top: 3rem; }
footer { margin-top: 3rem; padding-top: .75rem; border-top: 1px dashed var(--dim); font-size: .9rem; }

@media print {
  html, body { color: #000; background: #fff; text-shadow: none; }
  body::after, nav, .skip { display: none; }
  a { color: #000; }
  img { filter: none; }
}
```
