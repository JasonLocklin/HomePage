---
description: The HTML layout every published page is wrapped in. Edit freely.
---
The layout for every page of the site. The [[Library/JasonLocklin/Site Generator]] fills in each `${…}` with Lua:

* `title`: the page title (frontmatter `title`, else the last part of the page name), already escaped
* `description`: the page's `description`, else the site's, already escaped
* `content`: the page's rendered HTML
* `backlinks`: an HTML list of the recent pages linking here, or `nil` when there are none
* `root`: the relative path back to the site root (`""` or `../` …), for links to `style.css` and other pages
* `page`: the whole page object, with `page.name`, `page.date`, `page.tags` and every frontmatter field
* `site`: the site settings from the `ssg` configuration (`site.title`, `site.baseUrl`, …)
* any global, such as `ssg`

Only posts (pages without `feed: false`) show their date. The menu links to pages by their file names; a new menu page needs a line here.

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>${title} · ${site.title}</title>
  <meta name="description" content="${description}">
  <meta name="color-scheme" content="dark">
  <link rel="stylesheet" href="${root}style.css">
  <link rel="alternate" type="application/rss+xml" title="${site.title}" href="${root}feed.xml">
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>
  <header>
    <a class="site" href="${root}index.html">${site.title}</a>
    <nav aria-label="Site">
      <a href="${root}posts.html">Posts</a>
      <a href="${root}about.html">About</a>
      <a href="${root}now.html">Now</a>
      <a href="${root}uses.html">Uses</a>
      <a href="${root}links.html">Links</a>
      <a href="${root}tags.html">Tags</a>
      <a href="${root}feed.xml">RSS</a>
    </nav>
  </header>
  <main id="main">
    <h1>${title}</h1>
    ${page.feed ~= false and ('<p class="date"><time datetime="' .. page.date .. '">' .. page.date .. '</time></p>') or ""}
    ${content}
    ${backlinks and ('<aside class="backlinks"><h2>Linked from</h2>' .. backlinks .. '</aside>') or ""}
  </main>
  <footer>© ${os.date("%Y")} ${site.title} · <a href="${root}feed.xml">RSS</a></footer>
</body>
</html>
```
