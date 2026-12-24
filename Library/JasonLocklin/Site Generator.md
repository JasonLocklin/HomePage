---
name: Library/JasonLocklin/Site Generator
tags: meta/library
description: A minimal static site generator in Space Lua.
---
A minimal static site generator, written in Space Lua, that produces a static website from a [SilverBullet](https://silverbullet.md) 3 space. It is meant for a personal website, a blog or a basic project website. This page is all of it: the documentation, the templates and the code.

- **One short file** for the basic features: pages, pictures, links, tags, backlinks, an RSS feed and Mermaid diagrams.
- **SilverBullet does the work:** it renders the pages and runs their Lua (`${…}`, queries, templates, transclusions) when you build, so the website matches what you see in SilverBullet as closely as static HTML can.
- **Plain output:** HTML and a little CSS, without JavaScript, for any static web host.
- **Customizable and extendable:** the layout is standard HTML and CSS on a page of your own, and you can add or replace functions with Space Lua of your own. Neither touches this page, so you can still update it.
- **Graceful degradation:** most SilverBullet features that have no static form still leave readable text, and a link to a page that is not published becomes plain text. Interactive lists and tables (`widget.new` with a `source`) leave nothing: use a query, which becomes an ordinary table.
- **Private by default:** only pages you mark as published, and the files they link to, are on the website. A space of its own is recommended, but not required.

# Use
1. Run `Library: Install` with `github:JasonLocklin/silverbullet-libraries/Site Generator.md`.
2. Put your settings in a `space-lua` block on `Library/Config`:

```lua
config.set("ssg", {
  title = "My site",
  description = "What it is about.",
  baseUrl = "https://example.org/",
})
```

3. Give your pages a `published` field in their frontmatter, and run **Site: Build**.
4. Copy `_site/` to any web server.

# Pages
- `published: 2026-01-31` publishes a page from that day on; a time after the date changes nothing. The page is in the feed (the newest 20), the backlinks, the tags and `ssg.recent()`, newest first.
- `published: true` publishes a page without a date, and keeps it out of those lists. Use it for the home page and the like.
- A page without `published`, or with `published: false`, is a draft. To publish a whole space, such as a manual, add `publishAll = true` to the settings: then only `published: false` and future dates are drafts.
- `title` and `description` are optional.
- ` ```mermaid ` blocks become pictures. They need the Pele library.

The home page is `index`, and the build needs it. It can list the newest pages:

```
${ssg.links(query[[from ssg.recent() limit 10]])}
```

Hashtags link to a page named `Tags`, which can list them all:

```
${template.each(ssg.tags(), template.new[==[
    ## ${key}
    ${ssg.links(ssg.pagesOf(group))}
]==])}
```

# Templates
These three blocks are the HTML and CSS of every page, and the outside of the feed. To change them, copy all three to a page of your own and add it to the settings: `templates = "Library/My Site"`. Each `${…}` in them is Lua: `site` has the settings and, in the HTML, `page` all the frontmatter fields.

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${title} - ${ssg.escape(site.title)}</title>
<meta name="description" content="${description}">
<link rel="stylesheet" href="${root}style.css">
<link rel="alternate" type="application/rss+xml" title="${ssg.escape(site.title)}" href="${root}feed.xml">
</head>
<body>
<header><a href="${root}index.html">${ssg.escape(site.title)}</a></header>
<main>
<h1>${title}</h1>
${type(page.published) == "string" and "<p><time>" .. page.published .. "</time></p>" or ""}
${content}
${backlinks and "<h2>Linked from</h2>" .. backlinks or ""}
</main>
</body>
</html>
```

```css
body { max-width: 40rem; margin: auto; padding: 1rem; font: 1rem/1.5 sans-serif; }
img { height: auto; }
pre { white-space: pre-wrap; }
```

```xml
<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:content="http://purl.org/rss/1.0/modules/content/">
<channel>
<title>${ssg.escape(site.title)}</title>
<link>${site.baseUrl}</link>
<description>${ssg.escape(site.description)}</description>
${items}
</channel>
</rss>
```

# Code
To change what the build does, define `ssg.toHtml` or `ssg.draw` again in a `space-lua` block of your own that starts with `-- priority: -1`, so it runs after this one.

```space-lua
-- boot: true
config.define("ssg", {
  type = "object",
  properties = {
    title = { type = "string", default = "My site" },
    description = { type = "string", default = "" },
    baseUrl = { type = "string", default = "https://example.org/" },  -- with the trailing /
    files = { type = "array", items = { type = "string" } },  -- more to publish, such as robots.txt
    publishAll = { type = "boolean", default = false },  -- pages without `published` too
    templates = { type = "string", default = "Library/JasonLocklin/Site Generator" },
  },
})
```

```space-lua
ssg = ssg or {}

--- Escapes text for HTML and XML.
function ssg.escape(s)
  return (tostring(s):gsub("&", "&amp;"):gsub("<", "&lt;"):gsub(">", "&gt;"):gsub('"', "&quot;"))
end

--- "First frost!" -> "first-frost", for file names and header ids. Ignores HTML tags and entities.
function ssg.slug(s)
  s = s:lower():gsub("<[^>]*>", ""):gsub("&%a+;", "-")
  return (s:gsub("[%s%p]+", "-"):gsub("^%-+", ""):gsub("%-+$", ""))
end

--- A page's title: its `title` field, or the last part of its name.
function ssg.title(p)
  return p.title or p.name:match("[^/]+$")
end

local function isPublished(p)
  if p.published == nil then return config.get("ssg").publishAll end
  if type(p.published) == "boolean" then return p.published end
  if not tostring(p.published):match("^%d%d%d%d%-%d%d%-%d%d") then
    error("published on " .. p.name .. " must be YYYY-MM-DD or true, not " .. tostring(p.published))
  end
  return p.published:sub(1, 10) <= os.date("%Y-%m-%d")   -- without the time, if there is one
end

--- The published pages with a date, newest first.
function ssg.recent()
  return query[[
    from p = index.contentPages()
    where type(p.published) == "string" and isPublished(p)
    order by p.published desc
  ]]
end

--- The recent pages that hold any of these indexed objects (links, tags, …).
function ssg.pagesOf(objects)
  local onPage = {}
  for _, o in ipairs(objects) do onPage[o.page] = true end
  return query[[from p = ssg.recent() where onPage[p.name] ]]
end

--- The tags on recent pages: `key` is the name, `ssg.pagesOf(group)` the pages.
function ssg.tags()
  return query[[
    from t = index.tag("tag")
    group by t.name
    having #ssg.pagesOf(group) > 0
    order by key
  ]]
end

--- A Markdown list of links to pages.
function ssg.links(pages)
  local lines = {}
  for _, p in ipairs(pages) do
    table.insert(lines, "* [[" .. p.name .. "|" .. ssg.title(p) .. "]] (" .. p.published .. ")")
  end
  return table.concat(lines, "\n")
end

--- "Posts/First frost" -> "posts/first-frost.html". Files keep their extension.
local function outPath(path)
  local base, ext = path:match("^(.-)(%.%w+)$")
  if not base or space.pageExists(path) then base, ext = path, ".html" end   -- "Release 2.0" is a page
  return base:gsub("[^/]+", ssg.slug) .. ext
end

--- The first `html`, `css` or `xml` block on the templates page.
local function codeBlock(language)
  local page = config.get("ssg").templates
  return space.readPage(page):match("```" .. language .. "\n(.-)\n```")
    or error("No " .. language .. " block on " .. page)
end

-- This build's pages and diagrams, the files that they link to, and what each output file was made from
local onSite, linked, madeFrom = {}, {}, {}

--- Writes `data` to the output file for `name`.
local function publish(name, data)
  local path = outPath(name)
  if madeFrom[path] then error(madeFrom[path] .. " and " .. name .. " both become " .. path .. "; rename one") end
  madeFrom[path] = name
  space.writeFile("_site/" .. path, type(data) == "string" and encoding.utf8Encode(data) or data)
end

--- The page or file that a link means, if there is one. As in SilverBullet,
--- "First frost" and "posts/First frost" find "Blog/Posts/First frost".
local function resolve(name)
  for _, path in ipairs({ name .. ".md", name }) do
    local found = space.lookupPaths({ path })[path]
    if found.exact then return name end
    for _, candidate in ipairs(found.candidates) do
      if ("/" .. candidate):lower():endsWith("/" .. path:lower()) and not candidate:startsWith("_site/") then
        return (candidate:gsub("%.md$", ""))
      end
    end
  end
end

--- What a local address in SilverBullet's HTML means: the page or file, and the header in it.
--- "/Posts/Hello%23Intro" -> "Posts/Hello", "Intro"
local function parseAddress(address)
  local link = encoding.urlDecode((address:gsub("&amp;", "&")))
  link = link:gsub("^%.fs/", ""):gsub("^[%./]*/", "")      -- .fs/picture.png, /Page, ../Page
  link = link:gsub("^tag:", "Tags#")                       -- a hashtag
  link = link:gsub("@L?%d+C?%d*$", ""):gsub("%$.*$", "")   -- a position or an anchor: the page itself
  return link:match("^([^#]*)#?(.*)$")
end

--- Points local links at the built files. A link to something that isn't published loses its address, which leaves its text.
local function rewriteLinks(html, root, pageName)
  return (html:gsub(' (%a+)="([^"]*)"', function(attribute, address)
    if attribute ~= "href" and attribute ~= "src" then return nil end   -- nil keeps it as it is
    if address:find("^[%w+.-]+:") or address:find("^//") or address:find("^#") then return nil end

    local name, header = parseAddress(address)
    if name == "" then name = pageName end
    local path = onSite[name] and name or resolve(name)
    local isDraft = path and space.pageExists(path) and not onSite[path]
    if not path or isDraft then return "" end

    if not onSite[path] then linked[path] = true end
    if header ~= "" then header = "#" .. ssg.slug(header) end
    return " " .. attribute .. '="' .. root .. outPath(path) .. header .. '"'
  end))
end

--- Gives headers unique ids to link to.
local function addHeaderIds(html)
  local used = {}
  return (html:gsub("<h(%d)>(.-)</h%1>", function(level, inner)
    local id, n = ssg.slug(inner), 1
    while used[id] do n = n + 1; id = ssg.slug(inner) .. "-" .. n end
    used[id] = true
    return "<h" .. level .. ' id="' .. id .. '">' .. inner .. "</h" .. level .. ">"
  end))
end

--- Draws a Mermaid diagram as SVG.
function ssg.draw(source)
  return pele.load().render(source).svg
end

--- Puts a diagram into a file and returns Markdown showing it.
local function diagram(source)
  local path = "diagrams/" .. crypto.sha256(source):sub(1, 12) .. ".svg"
  if not onSite[path] then   -- the feed shows it again
    local ok, svg = pcall(ssg.draw, source)
    if not ok then error("Can't draw this diagram (is Pele installed?): " .. tostring(svg) .. "\n" .. source) end
    publish(path, svg)
    onSite[path] = true
  end
  local alt = (source:match("accTitle:%s*([^\n]+)") or "Diagram"):gsub("[%[%]]", "")
  return "\n![" .. alt .. "](" .. path .. ")"
end

--- Markdown to HTML, as page `pageName` shows it. Local links start with `root`.
function ssg.toHtml(md, pageName, root)
  local expanded = markdown.expandMarkdown(md, { pageName = pageName, rewriteTasks = false })
  expanded = ("\n" .. expanded):gsub("\n```mermaid\n(.-)\n```", diagram):sub(2)
  expanded = expanded:gsub("(!%[[^%]\n]*%]%(<?)%.[%./]*", "%1")   -- ../picture.png: SilverBullet can't render it
  local html = markdown.markdownToHtml(expanded, { shortWikiLinks = true })
  -- SilverBullet shows a failed ${…} or ![[transclusion]] as text: stop instead of publishing it
  local text = html:gsub("</?strong>", "**")   -- in the text of a link it is still **
  local failed = text:match("%*%*Lua error:%*%*[^<]*") or text:match("%*%*Error:%*%* [%a ]*[Nn]ot found[^<]*")
  if failed then error(pageName .. ": " .. failed:gsub("%*%*", "")) end
  return addHeaderIds(rewriteLinks(html, root, pageName))
end

local function feed(site)
  local items = {}
  for _, p in ipairs(query[[from p = ssg.recent() limit 20]]) do
    local y, m, d = p.published:match("^(%d+)-(%d+)-(%d+)")
    local noon = os.time({ year = y, month = m, day = d, hour = 12 })
    local link = site.baseUrl .. outPath(p.name)
    table.insert(items, "<item><title>" .. ssg.escape(ssg.title(p)) .. "</title>"
      .. "<link>" .. link .. "</link><guid>" .. link .. "</guid>"
      .. "<pubDate>" .. os.date("%a, %d %b %Y 12:00:00 GMT", noon) .. "</pubDate>"
      .. "<description>" .. ssg.escape(p.description or "") .. "</description>"
      .. "<content:encoded>" .. ssg.escape(ssg.toHtml(space.readPage(p.name), p.name, site.baseUrl))
      .. "</content:encoded></item>")
  end
  return template.new(codeBlock("xml"), false)({ site = site, items = table.concat(items, "\n") })
end

--- Builds the site into _site/, from scratch. Stops with an error at a problem in a page.
function ssg.build()
  index.ensureFullIndex()
  local site = config.get("ssg")
  local layout = template.new(codeBlock("html"), false)
  if site.baseUrl:sub(-1) ~= "/" then error("The setting baseUrl must end with /") end
  local pages = query[[from p = index.contentPages() where isPublished(p)]]
  local linksTo = {}   -- page name -> the links to it
  for _, g in ipairs(query[[from l = index.tag("link") where l.toPage and l.toPage ~= l.page group by l.toPage]]) do
    linksTo[g.key] = g.group
  end

  onSite, linked, madeFrom = { ["feed.xml"] = true }, {}, {}   -- pages can link to the feed
  for _, p in ipairs(pages) do onSite[p.name] = true end
  if not onSite["index"] then error("Publish a page named index: it is the home page") end
  for _, name in ipairs(site.files or {}) do
    if not space.fileExists(name) then error("The setting files names " .. name .. ", which doesn't exist") end
    linked[name] = true
  end
  for _, f in ipairs(space.listFiles()) do
    if f.name:match("^_site/") then space.deleteFile(f.name) end
  end
  for _, p in ipairs(pages) do
    local root = p.name:gsub("[^/]*/", "../"):gsub("[^/]*$", "")   -- "Posts/Hello" -> "../"
    local backlinks = ssg.pagesOf(linksTo[p.name] or {})
    publish(p.name, layout({
      site = site,
      page = p,
      root = root,
      title = ssg.escape(ssg.title(p)),
      description = ssg.escape(p.description or site.description),
      content = ssg.toHtml(space.readPage(p.name), p.name, root),
      backlinks = #backlinks > 0 and ssg.toHtml(ssg.links(backlinks), p.name, root) or nil,
    }))
  end
  for name in pairs(linked) do publish(name, space.readFile(name)) end
  publish("style.css", template.new(codeBlock("css"), false)({ site = site }))
  publish("feed.xml", feed(site))
end

command.define {
  name = "Site: Build",
  run = function()
    ssg.build()
    editor.flashNotification("Site built in _site/")
  end,
}
```

Tested with SilverBullet 3.0.1. MIT License, © 2026 Jason Locklin.
