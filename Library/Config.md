Settings for this space. `space-lua` blocks here run at boot, before any other page.

# Site generator
Settings for [[Library/JasonLocklin/Site Generator]]. Anything left out keeps its default. How to write pages: [[Library/Site/Guide]].

```space-lua
config.set("ssg", {
  title = "Locklin.Science",
  templates = "Library/Site/Templates",
  files = {   -- published too, though no page links to them
    "feed.css", "fonts/licence.txt", "fonts/sono-regular.woff2", "fonts/sono-bold.woff2", "fonts/oxanium-semibold.woff2",
    "fonts/ia-writer-mono-regular.woff2", "fonts/ia-writer-mono-bold.woff2",
  },
  -- The owner of the content, in every page's footer and in the feed
  author = "Jason Locklin, PhD",
  description = "Research, data, and education.",
  baseUrl = "https://jason.locklin.science/",
  -- The menu on every page, in order: names of top-level pages
  menu = { "Pages", "About", "Now", "Uses", "Links", "Tags" },
  -- The licence of the site's content, in every page's footer and in the feed
  license = { name = "CC BY-NC 4.0", url = "https://creativecommons.org/licenses/by-nc/4.0/" },
})

-- A key for Site: Build
config.merge({"commands", "Site: Build"}, { key = "Ctrl-Alt-b", mac = "Cmd-Alt-b" })
```
