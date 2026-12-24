---
description: The look of diagrams, in the editor and in the website.
---
How diagrams look: like the vector graphics of a 1970s PLATO terminal. Thin amber lines glow on the page's own background. Nothing is filled, except the faint shades that tell a chart's slices apart.

It is a `space-style` block, so the editor uses it too. The build puts it inside every diagram's picture file ([[Library/Site/Extras]]). Where the picture sits on the page is up to the CSS on [[Library/Site/Templates]]. The colours come from [[Library/Site/Palette]]. Pele colours a diagram through the `--pele-…` CSS variables set here on its picture (`svg.pele`).

```space-style
svg.pele {
  --pele-bg: var(--bg);                   /* the page's background: not transparent, so it reads on a white feed reader too */
  --pele-fg: var(--accent);
  --pele-line: var(--accent);
  --pele-border: var(--accent);
  --pele-muted: var(--accent-dark);
  --pele-accent: var(--accent-light);
  --pele-surface: transparent;             /* wire frames: no fills */
  --pele-surface-alt: transparent;
  --pele-radius: 0;
  --pele-font: Oxanium, ui-monospace, Menlo, Consolas, monospace;   /* the headings' font; the editor shows the next one */
  --pele-series-1: color-mix(in srgb, var(--accent) 30%, transparent);
  --pele-series-2: color-mix(in srgb, var(--accent) 18%, transparent);
  --pele-series-3: color-mix(in srgb, var(--accent) 8%, transparent);
  --pele-series-4: transparent;
  background: var(--pele-bg);
}
/* Phosphor glow: one faint, tight halo, so the lines and labels stay sharp */
svg.pele > g { filter: drop-shadow(0 0 2px color-mix(in srgb, var(--accent) 45%, transparent)); }
svg.pele text { font-weight: 300; }                       /* strokes as thin as the lines */
svg.pele .pele-slice { stroke: var(--accent); }                 /* chart slices: outlined, faintly shaded */
svg.pele .pele-slice-labels { fill: var(--pele-fg); }
svg.pele .pele-legend rect { stroke: var(--accent); }
```
