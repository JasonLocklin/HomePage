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
* `page`: the whole page object, with `page.name`, `page.published`, `page.tags` and every frontmatter field
* `site`: the site settings from the `ssg` configuration (`site.title`, `site.baseUrl`, …), not escaped: text goes through `ssg.escape`
* any global, such as `ssg`

Only pages with a publish date show their date and tags; each tag links to its section on the Tags page. A page with a `mastodon` or `bluesky` field (the address of a post about it) ends with links to discuss it there. The `rel="me"` link lets Mastodon verify that the site and the Mastodon profile belong to the same person. The menu and the licence come from the site settings on [[Library/Config]] (`site.menu`, `site.license`).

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
    ${type(page.published) == "string" and ('<p class="date"><time>' .. page.published .. '</time>'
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
The whole stylesheet of the published site and its feed. It refers to the old amber monochrome terminals (Unix terminals, PLATO, 1980s BBSs) without copying any one of them: warm off-white text on warm dark grey, and one amber accent. Three things carry the look, and the rest stays plain and readable:

* **The site name and page titles** are solid amber bars with scan lines, as wide as the words, like a terminal's reverse video. Their letters, and those of the menu and the smaller headings, are Oxanium: squared off, but clean.
* **Amber text** has a faint glow and no scan lines, which need a solid area: in letters they look like strikethrough.
* **The text** is in Sono, which looks like a fixed-width font and reads like a proportional one. Code is in iA Writer Mono.

Nothing puts lines or glow on the background. The fonts are files in `fonts/`, listed under `files` in [[Library/Config]], with their licence (SIL Open Font License). Nothing moves. Nothing is loaded from elsewhere. The SilverBullet editor doesn't use this stylesheet.

The colours come from [[Library/Site/Palette]]: the first line puts them in.

```css
${ssg.style("Library/Site/Palette")}
@font-face { font-family: Sono; src: url(fonts/sono-regular.woff2); font-display: swap; }
@font-face { font-family: Sono; src: url(fonts/sono-bold.woff2); font-weight: bold; font-display: swap; }
@font-face { font-family: Oxanium; src: url(fonts/oxanium-semibold.woff2); font-weight: 600; font-display: swap; }
@font-face { font-family: "iA Writer Mono"; src: url(fonts/ia-writer-mono-regular.woff2); font-display: swap; }
@font-face { font-family: "iA Writer Mono"; src: url(fonts/ia-writer-mono-bold.woff2); font-weight: bold; font-display: swap; }
:root {
  --mono: "iA Writer Mono", ui-monospace, Menlo, Consolas, monospace;
  --heading: Oxanium, sans-serif;
  --scan-lines: repeating-linear-gradient(transparent 0 2px, rgb(0 0 0 / .14) 2px 4px);
  --glow: 0 0 6px color-mix(in srgb, var(--accent) 25%, transparent);   /* phosphor: one soft halo, so small text stays sharp */
}
body {
  max-width: 49rem; margin: 0 auto; padding: 2rem 1.25rem 3rem;
  font: 1rem/1.6 Sono, var(--mono); overflow-wrap: break-word;   /* a word breaks only when it can't fit on a line */
  color: var(--fg); background: var(--bg);
}

/* SilverBullet writes paragraphs as <span class="p"> between <br/>s */
main > br { display: none; }
main > .p { display: flow-root; margin: 0 0 1.25rem; }  /* flow-root: stays a column beside a floated picture */

a[href] { color: var(--accent); text-underline-offset: .2em; text-shadow: var(--glow); }
a:hover { text-decoration-thickness: 2px; }
/* Icons in links, in the link's colour: the feed's, and ssg.iconLink's (images/icons/, Font Awesome Free, CC BY 4.0) */
a svg { width: auto; height: 1em; vertical-align: -.125em; fill: currentColor; }
a.icon { white-space: nowrap; }   /* the icon stays with its name */
a.icon svg { margin-right: .4em; }
a.feed { text-decoration: none; }
a.feed svg { filter: drop-shadow(0 0 4px color-mix(in srgb, var(--accent) 50%, transparent)); }
:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
::selection { color: var(--bg); background: var(--accent); text-shadow: none; }
.skip { position: absolute; left: -100vw; }
.skip:focus { left: 1rem; top: 1rem; padding: .25rem .5rem; background: var(--bg); }

/* Reverse video: scan lines need a solid area */
header .site, main > h1:first-child {
  width: fit-content; padding: .25rem .7rem; font-family: var(--heading); font-weight: 600; text-shadow: none;
  color: var(--bg); background: var(--accent) var(--scan-lines); box-shadow: 0 0 12px color-mix(in srgb, var(--accent) 40%, transparent);
}
header .site { display: block; font-size: 1.3rem; line-height: 1.3; text-decoration: none; }
nav { display: flex; flex-wrap: wrap; gap: .25rem 1.25rem; margin: 1rem 0 2.5rem; font: 600 1.2rem/1.6 var(--heading); }

h1, h2, h3, h4 { margin: 2rem 0 1rem; font-family: var(--heading); font-weight: 600; line-height: 1.3; }
h1 { font-size: 1.6rem; }   /* a `# Heading` in the text */
main > h1:first-child { font-size: 2.2rem; line-height: 1.2; }
@media (max-width: 40rem) { main > h1:first-child { font-size: 1.75rem; } }
h2 { font-size: 1.4rem; }
h3 { font-size: 1.2rem; }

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
pre, code { font-family: var(--mono); font-size: .95rem; }
code { color: var(--accent); }
/* Long lines wrap: a box that scrolls sideways can't be reached by keyboard without a tabindex */
pre { padding: .75rem 1rem; white-space: pre-wrap; overflow-wrap: anywhere; background-color: var(--panel); border: 1px solid var(--rule);
      color: var(--accent); text-shadow: 0 0 2px color-mix(in srgb, var(--accent) 25%, transparent);   /* a tight glow keeps code sharp */
      clear: both; }   /* below a diagram, not beside it, so code lines keep the full width */
pre .b { font-weight: 900; color: var(--accent-light); }   /* brackets: as heavy as the font goes, the diagrams' light amber */
pre .c { font-weight: 300; color: var(--comment); text-shadow: none; }   /* comments: light where the font has it */
table { width: 100%; margin-bottom: 1.25rem; border-collapse: collapse; }
th, td { padding: .35rem .75rem .35rem 0; text-align: left; vertical-align: top; border-bottom: 1px solid var(--rule); }
th { font-weight: normal; }
td:first-child { white-space: nowrap; }
aside.backlinks { margin-top: 3rem; }
footer { margin-top: 3rem; padding-top: .75rem; border-top: 1px solid var(--rule); font-size: .9rem; }

/* The website: a diagram's picture goes beside the text.
   On a screen narrower than 48rem, it goes across the page. */
main { display: flow-root; }   /* a diagram at the end of a page stays above the footer */
img[src*="diagrams/"] { max-height: none; margin: 1.5rem auto; }   /* a tall diagram keeps its size */
@media (min-width: 48rem) {   /* below this width, the text beside a diagram gets too few words a line */
  img[src*="diagrams/"] { float: right; margin: .25rem 0 1rem 1.75rem; }
}

/* feed.xml in a browser: these are its raw RSS elements, so titles can't be links. No XSLT: browsers are removing it */
rss * { display: none; }
rss, channel, channel > title, channel > description, item, item > title, item > pubDate, item > description { display: block; }
rss { max-width: 49rem; margin: 0 auto; padding: 2rem 1.25rem; font: 1rem/1.6 Sono, var(--mono); color: var(--fg); background: var(--bg); }
channel > title { width: fit-content; padding: .25rem .7rem; font: 2.2rem/1.2 var(--heading); color: var(--bg); background: var(--accent); }
channel > description { margin: .5rem 0 1rem; color: var(--muted); }
channel > description::after { content: " This is a web feed: to follow new posts, copy this page's address into your feed reader."; }
item { padding: .75rem 0; border-bottom: 1px solid var(--rule); }
item > title { font: 1.2rem/1.4 var(--heading); color: var(--accent); }
item > pubDate { font-size: .9rem; color: var(--muted); }

@media print {
  :root { --fg: #000; --muted: #444; --accent: #000; --bg: #fff; --panel: transparent; }
  * { text-shadow: none !important; }
  nav, .skip { display: none; }
  header .site, main > h1:first-child, pre .b, pre .c { color: #000; background: none; box-shadow: none; }
  header .site, main > h1:first-child { padding: 0; }   /* browsers leave backgrounds out, so no light text */
}
```

# Feed
The outside of `feed.xml`; `${items}` is the pages, newest first. The `xml-stylesheet` line makes browsers show the feed as a page, styled by the CSS above. Feed readers ignore it.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<?xml-stylesheet type="text/css" href="style.css"?>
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
