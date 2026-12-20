Settings for this space. `space-lua` blocks here run at boot, before any other page.

# Site generator
Settings for [[Library/JasonLocklin/Site Generator]]. Anything left out keeps its default.

```space-lua
config.set("ssg", {
  title = "Jason Locklin",
  description = "Research, data, and education.",
  baseUrl = "https://jason.locklin.science/",
})

-- A key for Site: Build
config.merge({"commands", "Site: Build"}, { key = "Ctrl-Alt-b", mac = "Cmd-Alt-b" })
```
