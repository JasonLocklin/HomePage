---
description: The look of diagrams, in the editor and in the website.
---
How diagrams look: like the vector graphics of a 1970s PLATO terminal. Thin amber lines glow on the page's own background. Nothing is filled, except the faint shades that tell a chart's slices apart.

It is a `space-style` block, so the editor uses it too. The build puts it inside every diagram's picture file ([[Library/Site/Extras]]). Where the picture sits on the page is up to the CSS on [[Library/Site/Templates]]. Pele colours a diagram through the `--pele-…` CSS variables set here on its picture (`svg.pele`).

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
  --pele-font: Oxanium, ui-monospace, Menlo, Consolas, monospace;   /* the headings' font; the editor shows the next one */
  --pele-series-1: rgb(255 176 0 / .3); --pele-series-2: rgb(255 176 0 / .18);
  --pele-series-3: rgb(255 176 0 / .08);  --pele-series-4: transparent;
  background: var(--pele-bg);
}
/* Phosphor glow: one faint, tight halo, so the lines and labels stay sharp */
svg.pele > g { filter: drop-shadow(0 0 2px rgb(255 176 0 / .45)); }
svg.pele text { font-weight: 300; }                       /* strokes as thin as the lines */
svg.pele .pele-slice { stroke: #ffb000; }                 /* chart slices: outlined, faintly shaded */
svg.pele .pele-slice-labels { fill: var(--pele-fg); }
svg.pele .pele-legend rect { stroke: #ffb000; }
```
