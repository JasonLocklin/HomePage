---
description: The HTML and CSS of this site, and the outside of its feed.
---
The [[Library/JasonLocklin/Site Generator]] builds the site with the three blocks here, because `templates` in [[Library/Config]] names this page.

# HTML
The layout of every page. Each `${…}` is Lua:

* `title`: the page title (frontmatter `title`, else the last part of the page name), already escaped
* `description`: the page's `description`, else the site's, already escaped
* `content`: the page's rendered HTML
* `backlinks`: an HTML list of the recent pages linking here, or `nil` when there are none
* `root`: the relative path back to the site root (`""` or `../` …), for links to `style.css` and other pages
* `page`: the whole page object, with `page.name`, `page.date`, `page.tags` and every frontmatter field
* `site`: the site settings from the `ssg` configuration (`site.title`, `site.baseUrl`, …), not escaped: text goes through `ssg.escape`
* any global, such as `ssg`

Only recent pages (without `feed: false`) show their date and tags; each tag links to its section on the Tags page. A page with a `mastodon` or `bluesky` field (the address of a post about it) ends with links to discuss it there. The `rel="me"` link lets Mastodon verify that the site and the Mastodon profile belong to the same person. The menu and the licence come from the site settings on [[Library/Config]] (`site.menu`, `site.license`).

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>${title} · ${ssg.escape(site.title)}</title>
  <meta name="description" content="${description}">
  <meta name="color-scheme" content="dark">
  <link rel="stylesheet" href="${root}style.css">
  <link rel="me" href="https://mastodon.bsd.cafe/@JL">
  <link rel="alternate" type="application/rss+xml" title="${ssg.escape(site.title)}" href="${root}feed.xml">
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>
  <header>
    <a class="site" href="${root}index.html">${ssg.escape(site.title)}</a>
    <nav aria-label="Site">
      ${table.concat(query[[from name = site.menu select '<a href="' .. root .. ssg.slug(name) .. '.html">' .. ssg.escape(name) .. '</a>']], " ")}
      <a class="feed" href="${root}feed.xml" aria-label="RSS feed"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M2 13.5a1.5 1.5 0 1 0 3 0 1.5 1.5 0 0 0-3 0Zm-1-6v2a6.5 6.5 0 0 1 6.5 6.5h2A8.5 8.5 0 0 0 1 7.5Zm0-5v2A11.5 11.5 0 0 1 12.5 16h2A13.5 13.5 0 0 0 1 2.5Z"/></svg></a>
    </nav>
  </header>
  <main id="main">
    <h1>${title}</h1>
    ${page.feed ~= false and ('<p class="date"><time>' .. page.date .. '</time>'
      .. table.concat(query[[from t = page.tags or {} select ' · <a href="' .. root .. 'tags.html#' .. ssg.slug(t) .. '">#' .. ssg.escape(t) .. '</a>']])
      .. '</p>') or ""}
    ${content}
    ${(page.mastodon or page.bluesky) and ('<aside class="discuss"><h2>Discuss this page</h2><ul>'
      .. (page.mastodon and '<li><a href="' .. ssg.escape(page.mastodon) .. '">On Mastodon</a></li>' or "")
      .. (page.bluesky and '<li><a href="' .. ssg.escape(page.bluesky) .. '">On Bluesky</a></li>' or "")
      .. '</ul></aside>') or ""}
    ${backlinks and ('<aside class="backlinks"><h2>Linked from</h2>' .. backlinks .. '</aside>') or ""}
  </main>
  <footer>© ${os.date("%Y")} ${ssg.escape(site.author)} · <a rel="license" href="${ssg.escape(site.license.url)}">${ssg.escape(site.license.name)}</a></footer>
</body>
</html>
```

# CSS
The whole stylesheet of the published site, after the old Zola site's Terminus look: warm off-white text on warm dark grey, one amber accent, like an old CRT, for the site name, page titles and links, the reader's own monospace font. Only the amber parts glow, and only the site name, page titles, quotes, code blocks and portraits carry faint scan lines. Code blocks are amber, with brackets in bold and comments dimmed, the same in every language (the generator marks them). Nothing moves. Nothing is loaded from elsewhere. The SilverBullet editor doesn't use it.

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
header .site, h1, blockquote, pre { background-image: repeating-linear-gradient(transparent 0 2px, rgb(0 0 0 / .12) 2px 4px); }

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
/* Icons in links (ssg.iconLink): images/icons/*.svg, Font Awesome Free (CC BY 4.0), amber in the files */
img[src*="images/icons/"] { display: inline; height: 1em; margin: 0 .4em 0 0; vertical-align: -.125em; }
a:has(> img[src*="images/icons/"]) { white-space: nowrap; }  /* the icon stays with its name */
pre, code { font: inherit; }
code { color: var(--accent); }
/* Long lines wrap: a box that scrolls sideways can't be reached by keyboard without a tabindex */
pre { padding: .75rem 1rem; white-space: pre-wrap; overflow-wrap: anywhere; background-color: var(--panel); border: 1px solid var(--rule);
      color: var(--accent); text-shadow: 0 0 2px var(--glow-color);   /* a tight glow keeps code sharp */
      clear: both; }   /* below a diagram, not beside it, so code lines keep the full width */
pre .b { font-weight: 900; color: #ffd27a; }           /* brackets: as heavy as the font goes, the diagrams' light amber */
pre .c { font-weight: 300; color: #c9a46e; text-shadow: none; }   /* comments: light where the font has it, warm tan, 7:1 */
table { width: 100%; margin-bottom: 1.25rem; border-collapse: collapse; }
th, td { padding: .35rem .75rem .35rem 0; text-align: left; vertical-align: top; border-bottom: 1px solid var(--rule); }
th { font-weight: normal; }
td:first-child { white-space: nowrap; }
aside.backlinks { margin-top: 3rem; }
footer { margin-top: 3rem; padding-top: .75rem; border-top: 1px solid var(--rule); font-size: .9rem; }

/* The website: a diagram's picture goes beside the text, on the right unless its text has `%% float: left`.
   On a screen narrower than 48rem, it goes across the page. */
main { display: flow-root; }   /* a diagram at the end of a page stays above the footer */
img[src*="diagrams/"] { max-height: none; margin: 1.5rem auto; }   /* a tall diagram keeps its size */
@media (min-width: 48rem) {   /* below this width, the text beside a diagram gets too few words a line */
  img[src*="diagrams/"] { float: right; margin: .25rem 0 1rem 1.75rem; }
  img[src*="diagrams/"][src$="-left.svg"] { float: left; margin: .25rem 1.75rem 1rem 0; }
}

@media print {
  :root { --fg: #000; --muted: #444; --accent: #000; --bg: #fff; --panel: transparent; --glow-color: transparent; }
  * { text-shadow: none !important; }
  nav, .skip { display: none; }
  header .site, pre .b, pre .c { color: #000; background: none; }   /* browsers leave backgrounds out, so no light text */
}
```

# Feed
The outside of `feed.xml`; `${items}` is the pages, newest first. The `xml-stylesheet` line makes browsers show the feed as a page, styled by `feed.css`, a plain file at the top of the space. Feed readers ignore it. (No XSLT: browsers are removing it.)

```xml
<?xml version="1.0" encoding="UTF-8"?>
<?xml-stylesheet type="text/css" href="feed.css"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:content="http://purl.org/rss/1.0/modules/content/">
<channel>
  <title>${ssg.escape(site.title)}</title>
  <link>${site.baseUrl}</link>
  <description>${ssg.escape(site.description)}</description>
  <copyright>© ${os.date("%Y")} ${ssg.escape(site.author)}, ${site.license.name}: ${site.license.url}</copyright>
  <atom:link href="${site.baseUrl}feed.xml" rel="self" type="application/rss+xml"/>
${items}
</channel>
</rss>
```
