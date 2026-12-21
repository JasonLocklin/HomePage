---
description: The look of diagrams, in the editor, in the picture files and in the website.
---
How diagrams look: like the vector graphics of a 1970s PLATO terminal. Thin amber lines glow on the page's own background. Nothing is filled, except the faint shades that tell a chart's slices apart.

It is a `space-style` block, so the editor uses it too. The build puts it inside every diagram's picture file, and adds it to the site's `style.css` for the last rules, which place the pictures on the page. Pele colours a diagram through the `--pele-…` CSS variables set here on its picture (`svg.pele`).

```space-style
svg.pele {
  --pele-bg: #221e17;                      /* the page's background: not transparent, so it reads on a white feed reader too */
  --pele-fg: #ffb000;
  --pele-line: #ffb000;
  --pele-border: #ffb000;
  --pele-muted: #c98c00;
  --pele-accent: #ffd27a;
  --pele-surface: transparent;             /* wire frames: no fills */
  --pele-surface-alt: transparent;
  --pele-radius: 0;
  --pele-font: ui-monospace, "Fira Code", "Cascadia Mono", "DejaVu Sans Mono", Menlo, Consolas, monospace;
  --pele-series-1: rgb(255 176 0 / .3); --pele-series-2: rgb(255 176 0 / .18);
  --pele-series-3: rgb(255 176 0 / .08);  --pele-series-4: transparent;
  background: var(--pele-bg);
}
/* Phosphor glow: one faint, tight halo, so the lines and labels stay sharp */
svg.pele > g { filter: drop-shadow(0 0 2px rgb(255 176 0 / .45)); }
svg.pele .pele-slice { stroke: #ffb000; }                 /* chart slices: outlined, faintly shaded */
svg.pele .pele-slice-labels { fill: var(--pele-fg); }
svg.pele .pele-legend rect { stroke: #ffb000; }

/* The website: a diagram's picture goes beside the text, on the right unless its text has `%% float: left`.
   On a screen narrower than 48rem, it goes across the page. */
main { display: flow-root; }   /* a diagram at the end of a page stays above the footer */
img[src*="diagrams/"] { max-height: none; margin: 1.5rem auto; }   /* a tall diagram keeps its size, if Style caps pictures' height */
@media (min-width: 48rem) {   /* below this width, the text beside a diagram gets too few words a line */
  img[src*="diagrams/"] { float: right; margin: .25rem 0 1rem 1.75rem; }
  img[src*="diagrams/"][src$="-left.svg"] { float: left; margin: .25rem 1.75rem 1rem 0; }
}
```
