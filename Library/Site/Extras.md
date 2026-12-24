---
description: What this site adds to the site generator.
---
What this site adds to the [[Library/JasonLocklin/Site Generator]]: editor warnings for page fields, `ssg.link`, `ssg.iconLink`, marked code blocks, and diagrams with the look of [[Library/Site/Diagrams]].

# Page fields
SilverBullet checks each page against the schema of its built-in `page` tag, and shows problems in the editor. The fields are set one by one, because `tag.define` with a `schema` would replace the built-in ones (`tags`, `aliases`, …).

```space-lua
-- boot: true
local fields = {
  title = schema.string(),        -- shown instead of the page name
  description = schema.string(),  -- one or two sentences, for meta tags and the feed
  published = { anyOf = { schema.date(), schema.boolean() } },  -- publish date, or true: published, but not in lists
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
`-- priority: -1` makes this run after the generator, whose `ssg.toHtml` and `ssg.draw` it replaces.

```space-lua
-- priority: -1
--- A wiki link to a page, showing its title. Useful inside `query[[…]]`,
--- which can't contain "]]" itself, e.g. `select {Post = ssg.link(p)}`.
--- @param p table a page object
--- @return string Markdown
function ssg.link(p)
  return "[[" .. p.name .. "|" .. ssg.title(p) .. "]]"
end

--- A link with an icon before its name, on one line: the icon is the file
--- images/icons/<name as a slug>.svg ("Google Scholar" -> google-scholar.svg).
--- In a page: ${ssg.iconLink("GitHub", "https://github.com/me")}. The SVG goes
--- into the page itself, so that it takes the link's colour.
--- @param name string
--- @param url string
--- @return string HTML
function ssg.iconLink(name, url)
  local svg = encoding.utf8Decode(space.readFile("images/icons/" .. ssg.slug(name) .. ".svg")):match("<svg.*</svg>")
  return '<a class="icon" href="' .. ssg.escape(url) .. '">' .. svg .. ssg.escape(name) .. "</a>"
end

--- The CSS in the `space-style` block of a page.
--- @param page string
--- @return string
function ssg.style(page)
  return space.readPage(page):match("```space%-style\n(.-)\n```")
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

--- Draws a Mermaid diagram with Pele, with the CSS of Library/Site/Palette and Diagrams and the headings' font, in a thin weight, inside the picture:
--- a picture can't use the page's fonts.
--- @param source string Mermaid text
--- @return string SVG
function ssg.draw(source)
  -- 340 px fits a 360 px phone; Pele turns wide flowcharts vertical. It sizes
  -- the boxes to the labels in this font, which is wider than Oxanium, so
  -- they fit with either. The padding leaves room for the glow.
  local svg = pele.load().render(source, { fontFamily = "monospace", maxWidth = 340, padding = 16 }).svg
  local look = ssg.style("Library/Site/Palette") .. "\n" .. ssg.style("Library/Site/Diagrams")
  local font = "@font-face { font-family: Oxanium; font-weight: 300; src: url(data:font/woff2;base64,"
    .. encoding.base64Encode(space.readFile("fonts/oxanium-light.woff2")) .. "); }\n"
  return (svg:gsub("^<svg[^>]*>", function(tag)
    return tag .. "<style><![CDATA[" .. font .. look .. "]]></style>"
  end))
end
```
