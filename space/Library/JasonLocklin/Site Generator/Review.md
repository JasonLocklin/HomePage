---
description: Why the site generator looks the way it does, and how fast it builds.
---
# Why it works this way

The choices behind [[Library/JasonLocklin/Site Generator]]. What it leaves out is on [[Library/JasonLocklin/Site Generator/Unsupported]].

# Publishing
* **Drafts by date.** `YYYY-MM-DD` text sorts like dates, so one comparison decides what is published. A future date works as a schedule.
* **One recent list.** The home page, the Tags page, the feed and backlinks all start from `ssg.recent()`, so `feed: false` takes a page off all of them. Without it, index pages would list themselves and show up as backlinks everywhere.
* **An error, not a workaround.** For a bad date, two names for one file, a broken diagram or a tag without a section, the build stops and says what to fix. That is less code than handling each case, and you can't miss it.

# Names and links
* **One slug function** makes file names, header ids and `#anchors`, so they agree. It keeps letters such as Polish `ż`: without them, `Zażółć` would become `za`.
* **Links to missing pages stay dead links.** Turning them into text needs a check on every link. Workbench → Maintenance and `tools/check_site.py` both find them.

# Settings and templates
* **Settings live in [[Library/Config]]**, so the code is the same in every space.
* **The page schema is set field by field.** `tag.define` with a `schema` would replace SilverBullet's own fields (`tags`, `aliases`, …).
* **Feed and Feed Item are two pages**, because SilverBullet can't nest one template in another.
* **`ssg.page` exists** because `_CTX.currentPage` only carries the name during a build.

# Diagrams and code blocks
* **Diagrams are files, not inline SVG.** `markdownToHtml` escapes `&` again inside raw HTML, so inline SVG needs workarounds. Feed readers show the files too.
* **Code blocks have no rules per language**, which keeps `markCode` short.

# Speed
Measured with SilverBullet 3.0.1, headless Chromium and the space on a network mount:

| Space | Build time |
|---|---|
| 6 published pages | 2 to 3 seconds |
| 306 published pages, 4,563 links | 34 seconds |

Writing and deleting files takes the most time. Backlinks grow faster than the page count, because each page runs `ssg.recent()` again. If a build ever gets too slow, run it once per build and pass the result along. The code doesn't do that now, because every reader would have to follow the extra state.
