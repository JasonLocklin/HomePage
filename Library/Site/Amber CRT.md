---
description: SilverBullet Classic Dark, recoloured like an amber CRT (warm dark grey, off-white text, one amber accent), in the diagrams' colours.
---
Recolours the **SilverBullet Classic Dark** theme like an amber CRT: warm off-white text on warm dark grey, and amber for links, headings and the accent. The colours come from [[Library/Site/Palette]], the website's own; only the two for bad links are set here. Everything else stays Classic: its layout, and its monospace font, iA Writer Mono.

It needs the Classic themes: `Library: Install` with `github:silverbulletmd/silverbullet-libraries@main/Library/silverbulletmd/Themes/Classic.md`. Then pick **SilverBullet Classic Dark** in Configuration → Appearance → Theme, or with **Theme: Select** for this device only. The colours below apply only while that theme is active. Classic Dark mixes its other colours from these.

```space-style
html[data-sb-theme="Library/silverbulletmd/Themes/Classic/Dark"] {
  --root-background-color: var(--bg);
  --root-color: var(--fg);
  --subtle-color: var(--muted);
  --subtle-background-color: var(--panel);     /* code blocks */
  --ui-surface-border-color: var(--rule);
  --ui-accent-color: var(--accent);
  --ui-accent-contrast-color: var(--bg);      /* text on amber */
  --link-color: var(--accent);
  --link-missing-color: #e07a3a;              /* a page that doesn't exist yet: orange */
  --link-invalid-color: #e05a3a;              /* a broken link: red-orange, in place of Classic's magenta */
  --meta-color: var(--accent-dark);           /* in place of Classic's red */
  --highlight-color: color-mix(in srgb, var(--accent) 30%, transparent);
  --editor-heading-color: var(--accent);
}
```
