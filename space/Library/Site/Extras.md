---
description: What this site adds to the site generator.
---
What this site adds to the [[Library/JasonLocklin/Site Generator]]: editor warnings for page fields, `ssg.page`, `ssg.link`, `ssg.iconLink`, marked code blocks, and diagrams with the look of [[Library/Site/Diagrams]].

# Page fields
SilverBullet checks each page against the schema of its built-in `page` tag, and shows problems in the editor. The fields are set one by one, because `tag.define` with a `schema` would replace the built-in ones (`tags`, `aliases`, …).

```space-lua
-- boot: true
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

# Functions
`-- priority: -1` makes this run after the generator, whose `ssg.toHtml` and `ssg.diagram` it replaces.

```space-lua
-- priority: -1
--- The page object for a page name: name, date, tags and every frontmatter
--- field. Pages use it to read their own fields, e.g.
--- ${ssg.page(_CTX.currentPage.name).mastodon}, because during a build
--- _CTX.currentPage only carries the name.
--- @param name string a page name
--- @return table a page object
function ssg.page(name)
  return index.getObjectByRef(name, "page", name)
end

--- A wiki link to a page, showing its title. Useful inside `query[[…]]`,
--- which can't contain "]]" itself, e.g. `select {Post = ssg.link(p)}`.
--- @param p table a page object
--- @return string Markdown
function ssg.link(p)
  return "[[" .. p.name .. "|" .. ssg.title(p) .. "]]"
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

--- Marks code blocks the same way in every language, for the CSS's `pre .b`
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

local toHtml = ssg.toHtml
--- The generator's HTML, with its code blocks marked.
function ssg.toHtml(md, pageName, root)
  return markCode(toHtml(md, pageName, root))
end

--- Draws a Mermaid diagram with Pele into _site/diagrams/ as an SVG file,
--- with the Diagrams page's CSS inside it, and returns Markdown showing it.
--- The file is named by the diagram's text, so an unchanged diagram keeps its name.
--- Replaces the generator's own ssg.diagram, which has no look and no float.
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
  local look = space.readPage("Library/Site/Diagrams"):match("```space%-style\n(.-)\n```")
  local svg = drawn.svg:gsub("^<svg[^>]*>", function(tag)
    return tag .. "<style><![CDATA[" .. look .. "]]></style>"
  end)
  local side = source:match("%%%%%s*float:%s*left") and "-left" or ""  -- the CSS floats *-left.svg left
  local path = "diagrams/" .. crypto.sha256(source):sub(1, 12) .. side .. ".svg"
  space.writeFile("_site/" .. path, encoding.utf8Encode(svg))
  local alt = (source:match("accTitle:%s*([^\n]+)") or "Diagram"):gsub("[%[%]]", "")
  return "![" .. alt .. "](" .. path .. ")"
end
```
