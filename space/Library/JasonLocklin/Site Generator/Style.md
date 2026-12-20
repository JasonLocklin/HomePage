---
description: The site's CSS, written to _site/style.css as it is.
---
The whole stylesheet of the published site, after the old Zola site's Terminus look: warm off-white text on warm dark grey, one amber accent, like an old CRT, for the site name, page titles and links, the reader's own monospace font. Only the amber parts glow, and only the site name, page titles, quotes and portraits carry faint scan lines. Nothing moves. Nothing is loaded from elsewhere. It's a `css` block, not `space-style`, so it styles the website and leaves the SilverBullet editor alone.

Every colour shares the amber's hue (38° to 41°), so the page reads as one palette; lines and panels are tints of the text and background colours. Contrast against the background (WCAG AA needs 4.5:1): text 13.4:1, amber 9:1, muted 6.7:1.

```css
:root {
  --bg: #221e17;                     /* warm dark grey */
  --fg: #efe6d4;                     /* warm off-white */
  --muted: #b2a388;                  /* dates, captions, table heads */
  --accent: #ffb000;                 /* CRT amber */
  --rule: rgb(239 230 212 / .14);    /* lines: --fg, faint */
  --panel: rgb(0 0 0 / .22);         /* code blocks: --bg, darker */
  --glow-color: rgb(255 176 0 / .5);
  --glow: 0 0 1px var(--accent), 0 0 8px var(--glow-color);   /* phosphor: a tight core and a soft halo */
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
a.feed svg { width: 1em; height: 1em; vertical-align: -.1em; fill: currentColor; filter: drop-shadow(0 0 4px var(--glow-color)); }
:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
::selection { color: var(--bg); background: var(--accent); text-shadow: none; }
.skip { position: absolute; left: -100vw; }
.skip:focus { left: 1rem; top: 1rem; padding: .25rem .5rem; background: var(--bg); }

/* The site name: an amber block */
header .site {
  display: inline-block; padding: .2rem .6rem; font-weight: bold; text-decoration: none; text-shadow: none;
  color: var(--bg); background: var(--accent); box-shadow: 0 0 12px var(--glow-color);
}
nav { display: flex; flex-wrap: wrap; gap: .25rem 1.25rem; margin: 1rem 0 2.5rem; }

h1, h2, h3, h4 { margin: 2rem 0 1rem; line-height: 1.3; }
h1 { font-size: 1.45rem; color: var(--accent); text-shadow: var(--glow), 0 0 18px rgb(255 176 0 / .25);
     padding-bottom: .4rem; border-bottom: 3px dotted var(--accent); }
h2 { font-size: 1.25rem; }
h3 { font-size: 1.1rem; }
header .site, h1, blockquote { background-image: repeating-linear-gradient(transparent 0 2px, rgb(0 0 0 / .12) 2px 4px); }

.date, aside, footer, th, td:first-child { color: var(--muted); }
blockquote { display: flow-root; margin: 1.5rem 0; padding: .25rem 1rem; border-left: 2px solid var(--accent);
             color: var(--accent); text-shadow: var(--glow); }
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
/* Icons before the email and profile links, as on the old site: Font Awesome Free 6.7.2 (Mastodon and Bluesky:
   6.5.2, from the R package fontawesome; CC BY 4.0, fontawesome.com), inline as data, drawn in the link's colour through a mask. */
main :is(a[href^="mailto:"],
         a[href^="https://github.com/"],
         a[href^="https://www.linkedin.com/"],
         a[href^="https://scholar.google."],
         a[href^="https://orcid.org/"],
         a[href^="https://www.researchgate.net/"],
         a[href^="https://mastodon.bsd.cafe/"],
         a[href^="https://bsky.app/"]) {
  white-space: nowrap;   /* the icon stays with its name */
  &::before {
    content: ""; display: inline-block; width: 1em; height: 1em; margin-right: .4em; vertical-align: -.125em;
    background: currentColor; mask: var(--icon) center / contain no-repeat;
  }
}
main a[href^="mailto:"] { --icon: url("data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 512 512'><path d='M48 64C21.5 64 0 85.5 0 112c0 15.1 7.1 29.3 19.2 38.4L236.8 313.6c11.4 8.5 27 8.5 38.4 0L492.8 150.4c12.1-9.1 19.2-23.3 19.2-38.4c0-26.5-21.5-48-48-48L48 64zM0 176L0 384c0 35.3 28.7 64 64 64l384 0c35.3 0 64-28.7 64-64l0-208L294.4 339.2c-22.8 17.1-54 17.1-76.8 0L0 176z'/></svg>"); }
main a[href^="https://github.com/"] { --icon: url("data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 496 512'><path d='M165.9 397.4c0 2-2.3 3.6-5.2 3.6-3.3.3-5.6-1.3-5.6-3.6 0-2 2.3-3.6 5.2-3.6 3-.3 5.6 1.3 5.6 3.6zm-31.1-4.5c-.7 2 1.3 4.3 4.3 4.9 2.6 1 5.6 0 6.2-2s-1.3-4.3-4.3-5.2c-2.6-.7-5.5.3-6.2 2.3zm44.2-1.7c-2.9.7-4.9 2.6-4.6 4.9.3 2 2.9 3.3 5.9 2.6 2.9-.7 4.9-2.6 4.6-4.6-.3-1.9-3-3.2-5.9-2.9zM244.8 8C106.1 8 0 113.3 0 252c0 110.9 69.8 205.8 169.5 239.2 12.8 2.3 17.3-5.6 17.3-12.1 0-6.2-.3-40.4-.3-61.4 0 0-70 15-84.7-29.8 0 0-11.4-29.1-27.8-36.6 0 0-22.9-15.7 1.6-15.4 0 0 24.9 2 38.6 25.8 21.9 38.6 58.6 27.5 72.9 20.9 2.3-16 8.8-27.1 16-33.7-55.9-6.2-112.3-14.3-112.3-110.5 0-27.5 7.6-41.3 23.6-58.9-2.6-6.5-11.1-33.3 2.6-67.9 20.9-6.5 69 27 69 27 20-5.6 41.5-8.5 62.8-8.5s42.8 2.9 62.8 8.5c0 0 48.1-33.6 69-27 13.7 34.7 5.2 61.4 2.6 67.9 16 17.7 25.8 31.5 25.8 58.9 0 96.5-58.9 104.2-114.8 110.5 9.2 7.9 17 22.9 17 46.4 0 33.7-.3 75.4-.3 83.6 0 6.5 4.6 14.4 17.3 12.1C428.2 457.8 496 362.9 496 252 496 113.3 383.5 8 244.8 8zM97.2 352.9c-1.3 1-1 3.3.7 5.2 1.6 1.6 3.9 2.3 5.2 1 1.3-1 1-3.3-.7-5.2-1.6-1.6-3.9-2.3-5.2-1zm-10.8-8.1c-.7 1.3.3 2.9 2.3 3.9 1.6 1 3.6.7 4.3-.7.7-1.3-.3-2.9-2.3-3.9-2-.6-3.6-.3-4.3.7zm32.4 35.6c-1.6 1.3-1 4.3 1.3 6.2 2.3 2.3 5.2 2.6 6.5 1 1.3-1.3.7-4.3-1.3-6.2-2.2-2.3-5.2-2.6-6.5-1zm-11.4-14.7c-1.6 1-1.6 3.6 0 5.9 1.6 2.3 4.3 3.3 5.6 2.3 1.6-1.3 1.6-3.9 0-6.2-1.4-2.3-4-3.3-5.6-2z'/></svg>"); }
main a[href^="https://www.linkedin.com/"] { --icon: url("data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 448 512'><path d='M416 32H31.9C14.3 32 0 46.5 0 64.3v383.4C0 465.5 14.3 480 31.9 480H416c17.6 0 32-14.5 32-32.3V64.3c0-17.8-14.4-32.3-32-32.3zM135.4 416H69V202.2h66.5V416zm-33.2-243c-21.3 0-38.5-17.3-38.5-38.5S80.9 96 102.2 96c21.2 0 38.5 17.3 38.5 38.5 0 21.3-17.2 38.5-38.5 38.5zm282.1 243h-66.4V312c0-24.8-.5-56.7-34.5-56.7-34.6 0-39.9 27-39.9 54.9V416h-66.4V202.2h63.7v29.2h.9c8.9-16.8 30.6-34.5 62.9-34.5 67.2 0 79.7 44.3 79.7 101.9V416z'/></svg>"); }
main a[href^="https://scholar.google."] { --icon: url("data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 512 512'><path d='M390.9 298.5c0 0 0 .1 .1 .1c9.2 19.4 14.4 41.1 14.4 64C405.3 445.1 338.5 512 256 512s-149.3-66.9-149.3-149.3c0-22.9 5.2-44.6 14.4-64h0c1.7-3.6 3.6-7.2 5.6-10.7c4.4-7.6 9.4-14.7 15-21.3c27.4-32.6 68.5-53.3 114.4-53.3c33.6 0 64.6 11.1 89.6 29.9c9.1 6.9 17.4 14.7 24.8 23.5c5.6 6.6 10.6 13.8 15 21.3c2 3.4 3.8 7 5.5 10.5zm26.4-18.8c-30.1-58.4-91-98.4-161.3-98.4s-131.2 40-161.3 98.4L0 202.7 256 0 512 202.7l-94.7 77.1z'/></svg>"); }
main a[href^="https://orcid.org/"] { --icon: url("data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 512 512'><path d='M294.75 188.19h-45.92V342h47.47c67.62 0 83.12-51.34 83.12-76.91 0-41.64-26.54-76.9-84.67-76.9zM256 8C119 8 8 119 8 256s111 248 248 248 248-111 248-248S393 8 256 8zm-80.79 360.76h-29.84v-207.5h29.84zm-14.92-231.14a19.57 19.57 0 1 1 19.57-19.57 19.64 19.64 0 0 1-19.57 19.57zM300 369h-81V161.26h80.6c76.73 0 110.44 54.83 110.44 103.85C410 318.39 368.38 369 300 369z'/></svg>"); }
main a[href^="https://www.researchgate.net/"] { --icon: url("data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 448 512'><path d='M0 32v448h448V32H0zm262.2 334.4c-6.6 3-33.2 6-50-14.2-9.2-10.6-25.3-33.3-42.2-63.6-8.9 0-14.7 0-21.4-.6v46.4c0 23.5 6 21.2 25.8 23.9v8.1c-6.9-.3-23.1-.8-35.6-.8-13.1 0-26.1.6-33.6.8v-8.1c15.5-2.9 22-1.3 22-23.9V225c0-22.6-6.4-21-22-23.9V193c25.8 1 53.1-.6 70.9-.6 31.7 0 55.9 14.4 55.9 45.6 0 21.1-16.7 42.2-39.2 47.5 13.6 24.2 30 45.6 42.2 58.9 7.2 7.8 17.2 14.7 27.2 14.7v7.3zm22.9-135c-23.3 0-32.2-15.7-32.2-32.2V167c0-12.2 8.8-30.4 34-30.4s30.4 17.9 30.4 17.9l-10.7 7.2s-5.5-12.5-19.7-12.5c-7.9 0-19.7 7.3-19.7 19.7v26.8c0 13.4 6.6 23.3 17.9 23.3 14.1 0 21.5-10.9 21.5-26.8h-17.9v-10.7h30.4c0 20.5 4.7 49.9-34 49.9zm-116.5 44.7c-9.4 0-13.6-.3-20-.8v-69.7c6.4-.6 15-.6 22.5-.6 23.3 0 37.2 12.2 37.2 34.5 0 21.9-15 36.6-39.7 36.6z'/></svg>"); }
main a[href^="https://mastodon.bsd.cafe/"] { --icon: url("data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 448 512'><path d='M433 179.11c0-97.2-63.71-125.7-63.71-125.7-62.52-28.7-228.56-28.4-290.48 0 0 0-63.72 28.5-63.72 125.7 0 115.7-6.6 259.4 105.63 289.1 40.51 10.7 75.32 13 103.33 11.4 50.81-2.8 79.32-18.1 79.32-18.1l-1.7-36.9s-36.31 11.4-77.12 10.1c-40.41-1.4-83-4.4-89.63-54a102.54 102.54 0 0 1-.9-13.9c85.63 20.9 158.65 9.1 178.75 6.7 56.12-6.7 105-41.3 111.23-72.9 9.8-49.8 9-121.5 9-121.5zm-75.12 125.2h-46.63v-114.2c0-49.7-64-51.6-64 6.9v62.5h-46.33V197c0-58.5-64-56.6-64-6.9v114.2H90.19c0-122.1-5.2-147.9 18.41-175 25.9-28.9 79.82-30.8 103.83 6.1l11.6 19.5 11.6-19.5c24.11-37.1 78.12-34.8 103.83-6.1 23.71 27.3 18.4 53 18.4 175z'/></svg>"); }
main a[href^="https://bsky.app/"] { --icon: url("data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 576 512'><path d='M407.8 294.7c-3.3-.4-6.7-.8-10-1.3c3.4 .4 6.7 .9 10 1.3zM288 227.1C261.9 176.4 190.9 81.9 124.9 35.3C61.6-9.4 37.5-1.7 21.6 5.5C3.3 13.8 0 41.9 0 58.4S9.1 194 15 213.9c19.5 65.7 89.1 87.9 153.2 80.7c3.3-.5 6.6-.9 10-1.4c-3.3 .5-6.6 1-10 1.4C74.3 308.6-9.1 342.8 100.3 464.5C220.6 589.1 265.1 437.8 288 361.1c22.9 76.7 49.2 222.5 185.6 103.4c102.4-103.4 28.1-156-65.8-169.9c-3.3-.4-6.7-.8-10-1.3c3.4 .4 6.7 .9 10 1.3c64.1 7.1 133.6-15.1 153.2-80.7C566.9 194 576 75 576 58.4s-3.3-44.7-21.6-52.9c-15.8-7.1-40-14.9-103.2 29.8C385.1 81.9 314.1 176.4 288 227.1z'/></svg>"); }
pre, code { font: inherit; }
code { color: var(--accent); }
/* Long lines wrap: a box that scrolls sideways can't be reached by keyboard without a tabindex */
pre { padding: .75rem 1rem; white-space: pre-wrap; overflow-wrap: anywhere; background: var(--panel); border: 1px solid var(--rule); }
pre code { color: var(--fg); }
table { width: 100%; margin-bottom: 1.25rem; border-collapse: collapse; }
th, td { padding: .35rem .75rem .35rem 0; text-align: left; vertical-align: top; border-bottom: 1px solid var(--rule); }
th { font-weight: normal; }
td:first-child { white-space: nowrap; }
aside.backlinks { margin-top: 3rem; }
footer { margin-top: 3rem; padding-top: .75rem; border-top: 1px solid var(--rule); font-size: .9rem; }

@media print {
  body { color: #000; background: #fff; }
  nav, .skip { display: none; }
  a, h1, code, blockquote { color: #000; text-shadow: none; }
}
```
