---
name: Library/JasonLocklin/Site Generator
tags: meta/library
description: "Builds a static website with an RSS feed from this space. Run `Site: Build` to write the published pages to `_site/`."
files:
- Site Generator/Page.md
- Site Generator/Feed.md
- Site Generator/Feed Item.md
- Site Generator/Style.md
- Site Generator/Diagrams.md
- Site Generator/New Page.md
- Site Generator/Unsupported.md
- Site Generator/Review.md
- Themes/Amber CRT.md
---
# Site generator

Turns this space into a static website in `_site/`: one HTML file per published page, the pictures and other files they use, a picture for each diagram, `style.css` and `feed.xml`. Serve that folder directly or copy it to any static host.

# Reading the code
The code below is meant to be read top to bottom, in six parts:

1. **Settings and the page schema** (first block). Declares the `ssg` settings, and tells SilverBullet which frontmatter fields a page of this site has, so the editor warns about a missing `description` or a badly written `date`.
2. **Choosing what to publish**: `isPublished` decides which pages exist on the site, and `ssg.recent` which of them are listed as recent pages. Everything else starts from these two.
3. **Names and paths**: `ssg.slug`, `outPath` and `rootOf` turn page names into file names and relative links.
4. **Templates**: `render` fills in the template pages, and `ssg.escape` makes text safe for HTML.
5. **Markdown to HTML**: `toHtml` lets SilverBullet do the hard part (running `${…}`, transclusions, rendering), `ssg.diagram` draws the ` ```mermaid ` blocks, then `rewriteLinks` and `addHeaderIds` fix up the result for a static site, and `markCode` marks brackets and comments in code blocks for the stylesheet.
6. **The build**: `ssg.build` runs everything in five numbered steps, and `feed` writes the RSS feed.

Names starting with `ssg.` are the **public** part: pages, templates and your own scripts can call them. The rest are `local` helpers, visible only inside this block. That follows the conventions on SilverBullet's own documentation page `Reference/Space Lua/Conventions`: one namespace table per library, `local` for everything else, camelCase names, two-space indents, and `---` comments with `@param` and `@return` above each function, which SilverBullet reads as the function's documentation (try `spacelua.describe("ssg.recent")` in the Console).

The `Site: Build` command calls `ssg.build()`. From a shell, `sb lua 'ssg.build()'` does the same, if the server has Chrome or Chromium for its Runtime API.

## Lua you'll meet here
* **Tables** are Lua's only data structure. `{ title = "x" }` is a record, `{ "a", "b" }` a list (counted from 1), and `t.title` reads a field.
* **`for _, p in ipairs(list) do … end`** walks a list in order. `ipairs` gives the position and the item; `_` is the usual name for a value you don't need.
* **`a or b`** gives `a` unless it is `nil` or `false`, so `x = x or {}` means "use x, or a new table if there isn't one yet". `cond and a or b` is Lua's if-else expression.
* **A table as a set**: `seen[name] = true` adds a name, and `seen[name]` is `true` or `nil` when you look one up.
* **`..`** joins strings, **`#list`** counts a list, **`~=`** means "not equal".
* **String patterns**, Lua's small regular expressions: `%a` a letter, `%w` a letter or digit, `%s` space, `%p` punctuation, `.` any character, `[^/]` anything but `/`, `+` one or more, `-` as few as possible, `^` and `$` the start and end, `%` escapes a special character, and `( )` captures a part to return. `s:gsub(pattern, replacement)` replaces every match and returns the new string *and* a count; wrapping the call in parentheses, `(s:gsub(…))`, keeps just the string.
* **`query[[ … ]]`** is SilverBullet's own addition: a query over the index or over a list, with `from`, `where`, `order by`, `limit` and `group by`. `[[ … ]]` is a Lua long string, which can span lines.

# When the build stops
The build stops with an error that says what to fix, instead of publishing something broken:

* a `date` that doesn't start with `YYYY-MM-DD`,
* two names that make the same file,
* a diagram Pele can't draw,
* a `#tag` that only `feed: false` pages carry, because the Tags page has no section for it.

A bad date is found before the last build is deleted. After any other error `_site/` is incomplete, without a `feed.xml`, until you fix the page and build again.

# Rules for pages
* **Publish date**: every page has a `date` (`YYYY-MM-DD`) and is published once that date has come. A page with no `date`, or one in the future, is a draft and is left out of the site. A future date works as a scheduled page: it goes live with the first build on or after that date.
* **`feed: false`** keeps a published page off the recent lists: the feed, the home page's list, the Tags page and backlinks. Use it for index pages such as [[index]] and [[Tags]], and for other pages that aren't notes or posts, such as an About page.
* **Description**: every page needs a `description`, used for the page's meta description and in the feed.
* **`mastodon`, `bluesky`**: the address of a post about the page. The page then ends with links to discuss it there.
* **Other fields** are welcome, such as a `shortTitle`. The templates don't use them, but Lua in your pages and templates can.
* **New pages**: `Site: New Page` makes one from [[Library/JasonLocklin/Site Generator/New Page]], with every field above in its frontmatter.

# Diagrams
Write a diagram as a fenced ` ```mermaid ` block:

    ```mermaid
    flowchart LR
      accTitle: How a page is published
      Write --> Build --> Publish
    ```

In the editor, the [[Library/silverbulletmd/Pele]] library draws it. `Site: Build` asks the same Pele to draw it once, phone-narrow, into a picture file in `_site/diagrams/`, with the look of [[Library/JasonLocklin/Site Generator/Diagrams]] inside the file, so it looks the same in feed readers. From 48rem (768 px) wide it sits on the right of the text, or on the left with a line `%% float: left` (a Mermaid comment). On a narrower screen it goes across the page. `accTitle:` gives the picture its alt text; without one it is "Diagram". The site gets no script.

This needs Pele, with its bundle downloaded for offline use (**Pele: Download bundle for offline use**). Without Pele, or for a diagram Pele can't read, the build stops and shows why.

# Settings and templates
Change settings in a `space-lua` block on [[Library/Config]], not here, so updating this library never overwrites them:

```lua
config.set("ssg", {
  title = "My garden",
  description = "Notes that grow slowly.",
  baseUrl = "https://garden.example.org/",
})
```

The layout and CSS are ordinary pages next to this one: [[Library/JasonLocklin/Site Generator/Page]], [[Library/JasonLocklin/Site Generator/Feed]], [[Library/JasonLocklin/Site Generator/Feed Item]], [[Library/JasonLocklin/Site Generator/Style]] and [[Library/JasonLocklin/Site Generator/Diagrams]]. Edit them in place. [[Library/JasonLocklin/Themes/Amber CRT]] recolours SilverBullet's Classic Dark editor theme in the diagrams' colours.

See [[Library/JasonLocklin/Site Generator/Unsupported]] for what the generator leaves out on purpose, and [[Library/JasonLocklin/Site Generator/Review]] for why it looks the way it does.

# Code
## Settings and the page schema
`config.define` declares the `ssg` settings with their defaults, so `config.get("ssg")` always returns every setting, and Workbench → Configuration can show them.

SilverBullet checks every page against the schema of its built-in `page` tag, and shows problems as warnings in the editor. This block adds this site's fields to that schema, one by one with `config.set`, so the built-in fields (`tags`, `aliases`, …) stay as they are. (`tag.define` with a `schema` would replace them all.) Other fields are still allowed: the built-in schema accepts any extra field.

The `validate` function adds the one rule a schema can't express here: content pages need a description, Library pages don't. `boot: true` runs this before pages are indexed.

```space-lua
-- boot: true
config.define("ssg", {
  type = "object",
  properties = {
    title = { type = "string", default = "A web garden" },     -- site name
    description = { type = "string",                           -- used when a page has none
      default = "Notes, posts and things growing slowly." },
    baseUrl = { type = "string", default = "https://example.org/" }, -- with trailing /;
                                                               -- RSS readers need absolute links
    feedSize = { type = "number", default = 20 },              -- pages in feed.xml
  },
})

local fields = {
  title = schema.string(),        -- shown instead of the page name
  description = schema.string(),  -- one or two sentences, for meta tags and the feed
  date = schema.date(),           -- publish date; missing or in the future = draft
  feed = schema.boolean(),        -- false keeps a page off the feed and recent lists
  mastodon = schema.string(),     -- a Mastodon post to discuss the page on
  bluesky = schema.string(),      -- a Bluesky post to discuss the page on
}
for name, fieldSchema in pairs(fields) do
  config.set({"tags", "page", "schema", "properties", name}, fieldSchema)
end

tag.define {
  name = "page",
  validate = function(p)
    if p.name:sub(1, 8) ~= "Library/" and not p.description then
      return "This page needs a description to be published on the site"
    end
  end,
}
```

## The generator
```space-lua
-- One global table holds the public functions, so pages and templates can
-- call them, e.g. ${ssg.recent()} on the home page. `ssg or {}` keeps the
-- table if it already exists (see "Lua you'll meet here" above).
ssg = ssg or {}

-- The folder holding the templates (Page, Feed, Feed Item, Style, Diagrams):
-- the pages next to this one.
local templateFolder = "Library/JasonLocklin/Site Generator/"

--- Writes a text file into _site/. writeFile takes bytes, hence utf8Encode.
--- @param path string
--- @param text string
local function writeText(path, text)
  space.writeFile("_site/" .. path, encoding.utf8Encode(text))
end

---------------------------------------------------------------------------
-- Choosing what to publish
---------------------------------------------------------------------------

--- Whether a page is on the site: yes once its date has come. A missing or
--- future date makes a draft. Dates are "YYYY-MM-DD" text, which sorts like
--- the dates themselves, so `<=` compares them. "Today" is where the build runs.
--- @param p table a page object
--- @return boolean
local function isPublished(p)
  return p.date ~= nil and p.date <= os.date("%Y-%m-%d")
end

--- The recent pages: published pages without `feed: false`, newest first.
--- The feed, the home page's list, the Tags page and backlinks all start from
--- this one list, so they always agree. Callers cut it down in their own
--- query, e.g. `limit 10`. `index.contentPages()` leaves out Library pages.
--- @return table a list of page objects
function ssg.recent()
  return query[[
    from p = index.contentPages()
    where isPublished(p) and p.feed ~= false
    order by p.date desc
  ]]
end

--- The recent pages that some indexed objects (links, tags, …) sit on,
--- newest first. Every object in SilverBullet's index records its page in
--- `page`; a table used as a set collects them once each.
--- @param objects table a list of indexed objects
--- @return table a list of page objects
function ssg.pagesOf(objects)
  local onPage = {}
  for _, o in ipairs(objects) do onPage[o.page] = true end
  return query[[from p = ssg.recent() where onPage[p.name] ]]
end

--- Backlinks: the recent pages that link to page `name`. Every [[wiki link]]
--- is indexed as a "link" object with `page` (where it is) and `toPage`.
--- @param name string a page name
--- @return table a list of page objects
local function backlinks(name)
  return ssg.pagesOf(query[[
    from l = index.tag("link")
    where l.toPage == name and l.page ~= name
  ]])
end

--- The tags that some recent page carries, by name: one group per tag, with
--- `key` (the tag name) and `group` (its tag objects; `ssg.pagesOf(group)`
--- turns them into pages). Tags only drafts or Library pages carry are left out.
--- @return table a list of groups
function ssg.tags()
  return query[[
    from t = index.tag("tag")
    group by t.name
    having #ssg.pagesOf(group) > 0
    order by key
  ]]
end

--- The page object for a page name: name, date, tags and every frontmatter
--- field. Pages use it to read their own fields, e.g.
--- ${ssg.page(_CTX.currentPage.name).mastodon}, because during a build
--- _CTX.currentPage only carries the name.
--- @param name string a page name
--- @return table a page object
function ssg.page(name)
  return index.getObjectByRef(name, "page", name)
end

--- A page's display title: frontmatter `title`, else the last part of its
--- name ("Posts/First frost" -> "First frost").
--- @param p table a page object
--- @return string
function ssg.title(p)
  return p.title or p.name:match("[^/]+$")
end

--- A wiki link to a page, showing its title. Useful inside `query[[…]]`,
--- which can't contain "]]" itself, e.g. `select {Post = ssg.link(p)}`.
--- @param p table a page object
--- @return string Markdown
function ssg.link(p)
  return "[[" .. p.name .. "|" .. ssg.title(p) .. "]]"
end

--- A Markdown list linking to `pages`, with their dates. It's Markdown, so
--- its wiki links become site links like any others. Used for backlinks and
--- on the Tags page.
--- @param pages table a list of page objects
--- @return string Markdown
function ssg.links(pages)
  local lines = {}
  for _, p in ipairs(pages) do
    table.insert(lines, "* " .. ssg.link(p) .. " (" .. p.date .. ")")
  end
  return table.concat(lines, "\n")
end

---------------------------------------------------------------------------
-- Names and paths
---------------------------------------------------------------------------

--- A slug: "First frost!" becomes "first-frost". Spaces and ASCII
--- punctuation become "-", letters stay ("Gęś" becomes "gęś"). The same
--- function makes file names and header ids, so links and the headers they
--- point at always agree. Templates use it to link to a heading, e.g. a tag
--- on the Tags page.
--- @param s string
--- @return string
function ssg.slug(s)
  -- Text from HTML can have tags, and "&amp;" for "&": punctuation, like the "&".
  s = s:lower():gsub("<[^>]*>", ""):gsub("&%a+;", "-")
  return (s:gsub("[%s%p]+", "-"):gsub("^%-+", ""):gsub("%-+$", ""))
end

--- A link with an icon before its name, on one line: the icon is the picture
--- images/icons/<name as a slug>.svg ("Google Scholar" -> google-scholar.svg).
--- In a page: ${ssg.iconLink("GitHub", "https://github.com/me")}. (Markdown
--- can't do it: SilverBullet gives a picture inside a link the picture's href.)
--- @param name string
--- @param url string
--- @return string HTML
function ssg.iconLink(name, url)
  return '<a href="' .. ssg.escape(url) .. '"><img src=".fs/images/icons/' .. ssg.slug(name)
    .. '.svg" alt="">' .. ssg.escape(name) .. '</a>'
end

--- Where a page or file goes in the site, relative to its root, every part
--- slugged: "Posts/First frost" -> "posts/first-frost.html" (a page), and
--- "Posts/Frost Pic.png" -> "posts/frost-pic.png" (a file keeps its extension).
--- @param path string a page name or file path
--- @return string
local function outPath(path)
  -- Split off a file's extension, such as ".png". A page's name can end in
  -- one too ("Release 2.0"), so a page always gets ".html".
  local base, ext = path:match("^(.-)(%.%w+)$")
  if not base or space.pageExists(path) then base, ext = path, ".html" end
  local parts = {}
  for part in base:gmatch("[^/]+") do table.insert(parts, ssg.slug(part)) end
  return table.concat(parts, "/") .. ext
end

--- The way back up from a page's file to the site root: "Posts/Hello" -> "../".
--- Links are relative, so the site works from any folder or host.
--- @param pageName string
--- @return string
local function rootOf(pageName)
  local _, depth = pageName:gsub("/", "")   -- gsub's second result counts the "/"
  return string.rep("../", depth)
end

---------------------------------------------------------------------------
-- Templates
---------------------------------------------------------------------------

--- The text of the first fenced code block on a page. Templates are kept in
--- code blocks so SilverBullet shows them as code and never runs them.
--- @param pageName string
--- @return string
local function codeBlock(pageName)
  local code = space.readPage(pageName):match("```[^\n]*\n(.-)\n```")
  if not code then error("No code block on " .. pageName) end
  return code
end

--- Fills in a template page with the values in `vars`, plus `site`: the
--- settings. Inside the template, `${…}` can use those values and any global,
--- such as ssg. `false` keeps leading spaces, which template.new would strip.
--- @param name string the template's name, such as "Page"
--- @param vars table values for the template
--- @return string
local function render(name, vars)
  vars.site = config.get("ssg")
  return template.new(codeBlock(templateFolder .. name), false)(vars)
end

--- Escapes text for HTML and XML: titles, descriptions, and page HTML
--- inside the feed.
--- @param s string
--- @return string
function ssg.escape(s)
  return (tostring(s):gsub("&", "&amp;"):gsub("<", "&lt;")
    :gsub(">", "&gt;"):gsub('"', "&quot;"))
end

---------------------------------------------------------------------------
-- Markdown to HTML
---------------------------------------------------------------------------

--- Points local links at the generated files. SilverBullet writes them as
--- paths from the space root, the way its own server serves them:
--- [[Posts/Hello#Intro]] becomes href="/Posts/Hello%23Intro", #garden becomes
--- href="/tag%3Agarden", and a picture becomes src=".fs/Posts/pic.png". Each
--- one gets `root` in front: "../" style for pages, the full baseUrl for the
--- feed. A link to a header on the same page names the page too, because a
--- feed reader shows it somewhere else. External links (https://…, or //host/… without the https:) stay.
--- @param html string
--- @param root string
--- @param pageName string the page the HTML comes from
--- @return string
local function rewriteLinks(html, root, pageName)
  html = html:gsub('="%.fs/', '="/')          -- pictures: same root paths
  return (html:gsub('(%a+)="/([^"]*)"', function(attr, target)
    if target:sub(1, 1) == "/" then return nil end   -- //host/…: nil keeps it
    -- Split "Page#Header" into the page and the header.
    local path, anchor = encoding.urlDecode(target):match("^([^#]*)#?(.*)$")
    local hash = anchor ~= "" and ("#" .. ssg.slug(anchor)) or ""
    local tag = path:match("^tag:(.+)")
    if tag then                               -- hashtag: its section on Tags
      if #ssg.pagesOf(query[[from t = index.tag("tag") where t.name == tag]]) == 0 then
        error("#" .. tag .. " on " .. pageName .. " has no section on Tags: only pages with feed: false carry it")
      end
      path, hash = "Tags", "#" .. ssg.slug(tag)
    elseif path == "" then                    -- header on the same page
      path = pageName
    end
    return attr .. '="' .. root .. outPath(path) .. hash .. '"'
  end))
end

--- Gives headers ids, so [[Page#Header]] links have something to land on.
--- SilverBullet's HTML has none, because its editor doesn't need them. A
--- repeated header gets "-2", "-3", …: links reach the first, ids stay unique.
--- @param html string
--- @return string
local function addHeaderIds(html)
  local used = {}
  return (html:gsub("<h(%d)>(.-)</h%1>", function(level, inner)
    local id, n = ssg.slug(inner), 1
    while used[id] do n = n + 1; id = ssg.slug(inner) .. "-" .. n end
    used[id] = true
    return "<h" .. level .. ' id="' .. id .. '">' .. inner .. "</h" .. level .. ">"
  end))
end

--- Marks code blocks the same way in every language, for Style's `pre .b`
--- and `pre .c`: brackets, and a comment: from "# " (so a CSS #fff isn't
--- one) or "//", at a line's start or after a space, to the line's end. With
--- no rules per language, a " # " inside a string reads as a comment too, and
--- so does Python's 7 // 2.
--- A <pre> written as HTML, with tags of its own, stays as it is.
--- @param html string
--- @return string
local function markCode(html)
  return (html:gsub("(<pre[^>]*>)(.-)</pre>", function(open, body)
    if body:gsub("<br/>", ""):find("<") then return nil end   -- nil keeps it
    local lines = {}
    -- SilverBullet ends lines with <br/> and writes some spaces as &nbsp;
    for line in (body:gsub("&nbsp;", " ") .. "<br/>"):gmatch("(.-)<br/>") do
      local s = " " .. line
      local at = math.min(s:find("%s#%s") or #s + 1, s:find("%s//") or #s + 1)
      local code = s:sub(2, at):gsub("[%(%)%[%]{}]", '<span class="b">%0</span>')
      local comment = s:sub(at + 1)
      if comment ~= "" then comment = '<span class="c">' .. comment .. "</span>" end
      table.insert(lines, code .. comment)
    end
    return open .. table.concat(lines, "<br/>") .. "</pre>"
  end))
end

--- Draws a Mermaid diagram with Pele into _site/diagrams/ as an SVG file,
--- with the Diagrams page's CSS inside it, and returns Markdown showing it.
--- The file is named by the diagram's text, so an unchanged diagram keeps its name.
--- toHtml calls it during a build. Called from a page, it writes into _site/ too.
--- @param source string Mermaid text
--- @return string Markdown
function ssg.diagram(source)
  local ok, drawn = pcall(function()
    -- 340 px fits a 360 px phone; Pele turns wide flowcharts vertical. It sizes
    -- the boxes to the labels in this font, and the picture shows them in
    -- --pele-font, a monospace too. The padding leaves room for the glow.
    return pele.load().render(source, { fontFamily = "monospace", maxWidth = 340, padding = 16 })
  end)
  if not ok then
    error("Can't draw this diagram: " .. tostring(drawn) .. "\n" .. source)
  end
  local svg = drawn.svg:gsub("^<svg[^>]*>", function(tag)
    return tag .. "<style><![CDATA[" .. codeBlock(templateFolder .. "Diagrams") .. "]]></style>"
  end)
  local side = source:match("%%%%%s*float:%s*left") and "-left" or ""  -- Diagrams floats *-left.svg left
  local path = "diagrams/" .. crypto.sha256(source):sub(1, 12) .. side .. ".svg"
  writeText(path, svg)
  local alt = (source:match("accTitle:%s*([^\n]+)") or "Diagram"):gsub("[%[%]]", "")
  return "![" .. alt .. "](" .. path .. ")"
end

--- Markdown to HTML, as page `pageName` would show it. expandMarkdown runs
--- its `${…}` and transclusions as that page, leaving plain Markdown and HTML,
--- and markdownToHtml renders that, dropping frontmatter. (markdownToHtml's
--- own `expand` option would run them as the page open in the editor.)
--- @param md string Markdown
--- @param pageName string the page it comes from
--- @param root string? what local links start with (default: the way back up)
--- @return string HTML
local function toHtml(md, pageName, root)
  local expanded = markdown.expandMarkdown(md, { pageName = pageName })
  -- Each ```mermaid block becomes a picture. The "\n" in front matches only
  -- fences at the start of a line: an indented example stays text.
  expanded = ("\n" .. expanded):gsub("\n```mermaid\n(.-)\n```", function(source)
    return "\n" .. ssg.diagram(source)
  end):sub(2)
  local html = markdown.markdownToHtml(expanded)
  return markCode(addHeaderIds(rewriteLinks(html, root or rootOf(pageName), pageName)))
end

---------------------------------------------------------------------------
-- The build
---------------------------------------------------------------------------

--- An RFC 822 date, as RSS wants it, from a "YYYY-MM-DD" date.
--- @param d string
--- @return string
local function rssDate(d)
  local y, m, day = d:match("^(%d+)-(%d+)-(%d+)")
  return os.date("!%a, %d %b %Y 12:00:00 GMT",
    os.time({ year = tonumber(y), month = tonumber(m), day = tonumber(day), hour = 12 }))
end

--- The RSS feed: one item per recent page, with its description and full
--- HTML. Feed readers need absolute links, so local links start with baseUrl,
--- and RSS carries the HTML as escaped text.
--- @param site table the settings
--- @return string XML
local function feed(site)
  local items = {}
  for _, p in ipairs(query[[from p = ssg.recent() limit site.feedSize]]) do
    table.insert(items, render("Feed Item", {
      title = ssg.escape(ssg.title(p)),
      description = ssg.escape(p.description or ""),
      link = site.baseUrl .. outPath(p.name),
      date = rssDate(p.date),
      content = ssg.escape(toHtml(space.readPage(p.name), p.name, site.baseUrl)),
    }))
  end
  return render("Feed", { items = table.concat(items, "\n") })
end

--- Builds the whole site into _site/, from scratch every time. It stops with
--- an error at a problem only you can fix.
function ssg.build()
  local site = config.get("ssg")
  -- Two names can make one file ("Hello World", "hello world"): the second
  -- would overwrite the first, so stop. Each output path -> its source.
  local made = {}
  local function claim(name)
    local path = outPath(name)
    if made[path] then error(made[path] .. " and " .. name .. " both become " .. path .. "; rename one") end
    made[path] = name
    return path
  end
  -- 1. Check the dates, while the last build is still there.
  for _, p in ipairs(query[[from p = index.contentPages() where p.date]]) do
    if not tostring(p.date):match("^%d%d%d%d%-%d%d%-%d%d") then
      error("The date of " .. p.name .. " must be YYYY-MM-DD, not " .. tostring(p.date))
    end
  end
  -- 2. Delete the last build, so renamed pages and new drafts leave nothing behind.
  for _, f in ipairs(space.listFiles()) do
    if f.name:match("^_site/") then space.deleteFile(f.name) end
  end
  -- 3. Every published page, wrapped in the Page layout.
  for _, p in ipairs(query[[from p = index.contentPages() where isPublished(p)]]) do
    local links = backlinks(p.name)
    writeText(claim(p.name), render("Page", {
      page = p,                       -- the page object: name, date, tags, every field
      title = ssg.escape(ssg.title(p)),
      description = ssg.escape(p.description or site.description),
      content = toHtml(space.readPage(p.name), p.name),
      backlinks = #links > 0 and toHtml(ssg.links(links), p.name) or nil,
      root = rootOf(p.name),          -- "../" prefix back to the site root
    }))
  end
  -- 4. Every other file (pictures, PDFs, …), copied as bytes, except Library
  --    files and top-level names starting with "." or "_" (such as _site).
  for _, f in ipairs(space.listFiles()) do
    if not f.name:match("%.md$") and not f.name:match("^Library/")
       and not f.name:match("^[%._]") then
      space.writeFile("_site/" .. claim(f.name), space.readFile(f.name))
    end
  end
  -- 5. The stylesheet (Style, then Diagrams) and the feed.
  writeText("style.css", codeBlock(templateFolder .. "Style") .. "\n" .. codeBlock(templateFolder .. "Diagrams"))
  writeText("feed.xml", feed(site))
end

command.define {
  name = "Site: Build",
  run = function()
    ssg.build()
    editor.flashNotification("Site built in _site/")
  end,
}
```
