---
name: Library/JasonLocklin/Site Generator
tags: meta/library
description: A minimal static site generator in Space Lua.
---
**Site: Build** writes every page with a `published` field in its frontmatter to `_site/`:

* `published: 2026-01-31` publishes the page from that day on. It is in the feed, the backlinks, the tags and `ssg.recent()`, newest first.
* `published: true` publishes the page without a date, and keeps it out of those lists. Use it for the home page and the like.
* A page without `published` is a draft.

Nothing else in the space is published, except the pictures and files that published pages link to. A space of its own for the website is recommended, but not required.

* `title` and `description` are optional.
* The home page is `index`. Hashtags link to a page named `Tags`, which you make.
* ` ```mermaid ` blocks become pictures. They need [[Library/silverbulletmd/Pele]].

Settings go in a `space-lua` block on [[Library/Config]]:

```lua
config.set("ssg", {
  title = "My site",
  description = "What it is about.",
  baseUrl = "https://example.org/",
})
```

These three blocks are the HTML and CSS of every page, and the outside of the feed. To change them, copy all three to a page of your own and add it to the settings: `templates = "Library/My Site"`. In the HTML, `page` has all the frontmatter fields and `site` the settings.

To change what the build does, define `ssg.toHtml` or `ssg.draw` again in a `space-lua` block of your own that starts with `-- priority: -1`, so it runs after this one.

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
${page.published ~= true and "<p><time>" .. page.published .. "</time></p>" or ""}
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

```space-lua
-- boot: true
config.define("ssg", {
  type = "object",
  properties = {
    title = { type = "string", default = "My site" },
    description = { type = "string", default = "" },
    baseUrl = { type = "string", default = "https://example.org/" },  -- with the trailing /
    files = { type = "array", items = { type = "string" } },  -- more to publish, such as robots.txt
    feedSize = { type = "number", default = 20 },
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
  return p.published == true or (p.published and p.published <= os.date("%Y-%m-%d"))
end

--- The published pages with a date, newest first.
function ssg.recent()
  return query[[
    from p = index.contentPages()
    where isPublished(p) and p.published ~= true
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

local function writeText(path, text)
  space.writeFile("_site/" .. path, encoding.utf8Encode(text))
end

--- "Posts/First frost" -> "posts/first-frost.html". Files keep their extension.
local function outPath(path)
  local base, ext = path:match("^(.-)(%.%w+)$")
  if not base or space.pageExists(path) then base, ext = path, ".html" end   -- "Release 2.0" is a page
  local parts = {}
  for part in base:gmatch("[^/]+") do table.insert(parts, ssg.slug(part)) end
  return table.concat(parts, "/") .. ext
end

--- The way up to the site's root: "Posts/Hello" -> "../".
local function rootOf(pageName)
  local _, depth = pageName:gsub("/", "")
  return string.rep("../", depth)
end

--- The first `html`, `css` or `xml` block on the templates page.
local function codeBlock(language)
  local page = config.get("ssg").templates
  return space.readPage(page):match("```" .. language .. "\n(.-)\n```")
    or error("No " .. language .. " block on " .. page)
end

local linked   -- the paths that the pages of this build link to

--- Points local links at the built files. SilverBullet writes them as
--- "/Page%23Header", "/tag%3Aname" and ".fs/picture.png".
local function rewriteLinks(html, root, pageName)
  html = html:gsub('="%.fs/', '="/')
  return (html:gsub('(%a+)="/([^"]*)"', function(attr, target)
    if target:sub(1, 1) == "/" then return nil end   -- //host/… stays
    local path, anchor = encoding.urlDecode((target:gsub("&amp;", "&"))):match("^([^#]*)#?(.*)$")
    local hash = anchor ~= "" and "#" .. ssg.slug(anchor) or ""
    local tag = path:match("^tag:(.+)")
    if tag then
      if #ssg.pagesOf(query[[from t = index.tag("tag") where t.name == tag]]) == 0 then
        error("#" .. tag .. " on " .. pageName .. " needs a page with a publish date, to be on Tags")
      end
      path, hash = "Tags", "#" .. ssg.slug(tag)
    elseif path == "" then
      path = pageName
    end
    linked[path] = true
    return attr .. '="' .. root .. outPath(path) .. hash .. '"'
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
  local ok, svg = pcall(ssg.draw, source)
  if not ok then error("Can't draw this diagram (is Pele installed?): " .. tostring(svg) .. "\n" .. source) end
  local path = "diagrams/" .. crypto.sha256(source):sub(1, 12) .. ".svg"
  writeText(path, svg)
  local alt = (source:match("accTitle:%s*([^\n]+)") or "Diagram"):gsub("[%[%]]", "")
  return "\n![" .. alt .. "](" .. path .. ")"
end

--- Markdown to HTML, as page `pageName` shows it. Local links start with `root`.
function ssg.toHtml(md, pageName, root)
  local expanded = markdown.expandMarkdown(md, { pageName = pageName })
  expanded = ("\n" .. expanded):gsub("\n```mermaid\n(.-)\n```", diagram):sub(2)
  local html = markdown.markdownToHtml(expanded)
  -- SilverBullet shows a failed ${…} or ![[transclusion]] as text: stop instead of publishing it
  local failed = html:match("<strong>Lua error:</strong>[^<]*")
    or html:match("<strong>Error:</strong> Empty Lua[^<]*")
    or html:match("<strong>Error:</strong> [%a ]*[Nn]ot found[^<]*")
  if failed then error(pageName .. ": " .. failed:gsub("</?strong>", "")) end
  return addHeaderIds(rewriteLinks(html, root, pageName))
end

local function feed(site)
  local items = {}
  for _, p in ipairs(query[[from p = ssg.recent() limit site.feedSize]]) do
    local y, m, d = p.published:match("^(%d+)-(%d+)-(%d+)")
    local noon = os.time({ year = tonumber(y), month = tonumber(m), day = tonumber(d), hour = 12 })
    local link = site.baseUrl .. outPath(p.name)
    table.insert(items, "<item><title>" .. ssg.escape(ssg.title(p)) .. "</title>"
      .. "<link>" .. link .. "</link><guid>" .. link .. "</guid>"
      .. "<pubDate>" .. os.date("!%a, %d %b %Y 12:00:00 GMT", noon) .. "</pubDate>"
      .. "<description>" .. ssg.escape(p.description or "") .. "</description>"
      .. "<content:encoded>" .. ssg.escape(ssg.toHtml(space.readPage(p.name), p.name, site.baseUrl))
      .. "</content:encoded></item>")
  end
  return template.new(codeBlock("xml"), false)({ site = site, items = table.concat(items, "\n") })
end

--- Builds the site into _site/, from scratch. Stops with an error at a problem in a page.
function ssg.build()
  local site = config.get("ssg")
  local layout, style = template.new(codeBlock("html"), false), codeBlock("css")
  if site.baseUrl:sub(-1) ~= "/" then error("The setting baseUrl must end with /") end
  for _, p in ipairs(query[[from p = index.contentPages() where p.published]]) do
    if p.published ~= true and not tostring(p.published):match("^%d%d%d%d%-%d%d%-%d%d") then
      error("published on " .. p.name .. " must be YYYY-MM-DD or true, not " .. tostring(p.published))
    end
  end
  local made = {}   -- output path -> its source
  local function claim(name)
    local path = outPath(name)
    if made[path] then error(made[path] .. " and " .. name .. " both become " .. path .. "; rename one") end
    made[path] = name
    return path
  end

  linked = {}
  for _, name in ipairs(site.files or {}) do linked[name] = true end
  for _, f in ipairs(space.listFiles()) do
    if f.name:match("^_site/") then space.deleteFile(f.name) end
  end
  for _, p in ipairs(query[[from p = index.contentPages() where isPublished(p)]]) do
    local root = rootOf(p.name)
    local backlinks = ssg.pagesOf(query[[
      from l = index.tag("link") where l.toPage == p.name and l.page ~= p.name
    ]])
    writeText(claim(p.name), layout({
      site = site,
      page = p,
      root = root,
      title = ssg.escape(ssg.title(p)),
      description = ssg.escape(p.description or site.description),
      content = ssg.toHtml(space.readPage(p.name), p.name, root),
      backlinks = #backlinks > 0 and ssg.toHtml(ssg.links(backlinks), p.name, root) or nil,
    }))
  end
  for _, f in ipairs(space.listFiles()) do
    if linked[f.name] then
      space.writeFile("_site/" .. claim(f.name), space.readFile(f.name))
    end
  end
  writeText(claim("style.css"), style)
  writeText(claim("feed.xml"), feed(site))
end

command.define {
  name = "Site: Build",
  run = function()
    ssg.build()
    editor.flashNotification("Site built in _site/")
  end,
}
```
