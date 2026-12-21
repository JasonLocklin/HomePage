---
description: An editor theme in amber CRT colours (warm dark grey, off-white text, one amber accent), recoloured from SilverBullet's dark theme.
tags: meta/theme
displayName: Amber CRT
scheme: dark
---
SilverBullet's dark theme, recoloured like an amber CRT: warm off-white text on warm dark grey, and amber for links, heading marks and the accent. The diagrams use the same colours ([[Library/JasonLocklin/Site Generator/Diagrams]]). A dark theme starts from SilverBullet Dark, so this page sets only the base colours, and the rest derive from them.

Pick it in Configuration → Appearance → Theme, or with **Theme: Select** for this device only. For a monospace look, also choose a monospace editor font under Fonts.

```space-style
html {
  --root-background-color: #221e17;      /* warm dark grey, the diagrams' background */
  --root-color: #efe6d4;                 /* warm off-white */
  --subtle-color: #b2a388;               /* muted text */
  --subtle-background-color: rgb(0 0 0 / .22);   /* code blocks: a darker grey */
  --ui-surface-border-color: rgb(239 230 212 / .14);   /* lines: the text colour, faint */
  --ui-accent-color: #ffb000;            /* CRT amber */
  --ui-accent-contrast-color: #221e17;   /* text on amber */
  --link-color: #ffb000;
  --link-missing-color: #e07a3a;         /* a page that doesn't exist yet: orange */
  --meta-color: #c98c00;                 /* darker amber, like the diagrams' muted lines */
  --highlight-color: rgb(255 176 0 / .3);
  --editor-heading-color: #ffb000;
}
```
