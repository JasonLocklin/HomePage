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
