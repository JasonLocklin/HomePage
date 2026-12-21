---
description: SilverBullet Classic Dark, recoloured like an amber CRT (warm dark grey, off-white text, one amber accent), in the diagrams' colours.
---
Recolours the **SilverBullet Classic Dark** theme like an amber CRT: warm off-white text on warm dark grey, and amber for links, headings and the accent. The diagrams use the same colours ([[Library/JasonLocklin/Site Generator/Diagrams]]). Everything else stays Classic: its layout, and its monospace font, iA Writer Mono.

It needs the Classic themes: `Library: Install` with `github:silverbulletmd/silverbullet-libraries@main/Library/silverbulletmd/Themes/Classic.md`. Then pick **SilverBullet Classic Dark** in Configuration → Appearance → Theme, or with **Theme: Select** for this device only. The colours below apply only while that theme is active. Classic Dark mixes its other colours from these.

```space-style
html[data-sb-theme="Library/silverbulletmd/Themes/Classic/Dark"] {
  --root-background-color: #221e17;      /* warm dark grey, the diagrams' background */
  --root-color: #efe6d4;                 /* warm off-white */
  --subtle-color: #b2a388;               /* muted text */
  --subtle-background-color: rgb(0 0 0 / .22);   /* code blocks: a darker grey */
  --ui-surface-border-color: rgb(239 230 212 / .14);   /* lines: the text colour, faint */
  --ui-accent-color: #ffb000;            /* CRT amber */
  --ui-accent-contrast-color: #221e17;   /* text on amber */
  --link-color: #ffb000;
  --link-missing-color: #e07a3a;         /* a page that doesn't exist yet: orange */
  --link-invalid-color: #e05a3a;         /* a broken link: red-orange, in place of Classic's magenta */
  --meta-color: #c98c00;                 /* darker amber, like the diagrams' muted lines, in place of Classic's red */
  --highlight-color: rgb(255 176 0 / .3);
  --editor-heading-color: #ffb000;
}
```
