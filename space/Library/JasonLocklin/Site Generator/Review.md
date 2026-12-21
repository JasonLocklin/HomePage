---
description: Why the site generator looks the way it does. A feature-by-feature review for simplicity, and a check of what a garden-first site needs.
---
# Review of the site generator

Passes over [[Library/JasonLocklin/Site Generator]] on 2026-12-20, each retested in a live SilverBullet 3.0.1 with `sb lua 'ssg.build()'`, a link check and Caddy.

**Size:** 179 lines of code and 21 functions before, 139 lines and 19 functions after, with 65 lines of comments.

# Pass 1: each feature, simplest form

For each feature: is it the simplest form, can lines go, is it explained, and would sharing code with another feature help?

* **Settings** (`ssg.config`). Dropped `outDir`. The output folder is always `_site`, and a configurable one needed prefix arithmetic in two places; a fixed `^_site/` pattern needs none.
* **Recent pages** (`ssg.recent`). Dropped its `limit` parameter, which needed a made-up default. Callers cut the list in their own query (`limit 10` on [[index]], `limit ssg.config.feedSize` in the feed). It's the one list that [[index]], [[Tags]], the feed and backlinks all start from.
* **Tags page**. Removed `ssg.tags()` (15 lines): [[Tags]] now groups tags itself with `group by` in its own query, which also shows how a Lua chunk builds an index page.
* **Backlinks and tag lists share code.** Two small helpers serve both: `ssg.pageSet` turns any indexed objects (links, tags) into the set of pages they sit on, and `ssg.pagesIn` turns that set into dated pages. Sharing made both features shorter, so it stays.
* **Link lists** (`ssg.links`). Dropped the case for pages without a date: every listed page has one now.
* **Slugs** (`ssg.slug`, `ssg.outPath`, `ssg.root`). The slug now replaces spaces and punctuation, rather than everything that isn't an ASCII letter or digit. The pattern is shorter and letters such as Polish `ż` survive. One slug function serves file names, header ids and `#anchor` links, so they always agree.
* **Templates** (`ssg.block`, `ssg.render`, `ssg.escape`). Unchanged. Merging the Feed and Feed Item templates into one page would need a nested template, which SilverBullet can't do, or a second code block to pick, which is more code.
* **Link rewriting** (`ssg.rewriteLinks`). One pass for any attribute starting with `/`, instead of a loop over `href` and `src`.
* **Header ids** (`ssg.addHeaderIds`). Unchanged. Folding it into link rewriting saves nothing and mixes two jobs.
* **Markdown to HTML** (`ssg.toHtml`). Removed `ssg.pageHtml` and the frontmatter stripping: the live test showed `markdown.markdownToHtml` already leaves frontmatter out.
* **Clean and copy files.** Moved into `ssg.build` as numbered steps, one short loop each, and dropped the counting that only fed a notification.
* **Feed** (`ssg.feed`, `ssg.rssDate`). Uses the shared recent list with a query `limit`. Unchanged otherwise.

# Pass 2: what a garden-first personal site needs

The site is more garden than blog: notes linked to each other, a recent list and a feed in place of a blog index, everything published.

**Needed, and supported:** wiki links (with aliases and `#Header`), external links, pictures, backlinks, tags, the recent list, RSS, slugs, editable templates and CSS. Transclusions, inline Lua, Lua chunks and page variables come for free from SilverBullet's own `markdown.expandMarkdown`.

**Moved to supported**, because a garden needs them and the live test showed they broke:
* **Inline hashtags.** A page's `tags` only holds frontmatter tags, so a `#tag` written in the text linked to a Tags section that didn't exist. [[Tags]] now reads every tag object, from frontmatter and text.
* **Non-English page names.** `Zażółć` used to become the slug `za`, which loses meaning and can collide with other names. Letters now stay. See [[Garden/Edge cases]].

**Rightly unsupported**, because a garden doesn't need them or SilverBullet's defaults avoid them: relative `./` paths and Markdown-style links to local pages (SilverBullet inserts wiki links from the space root by default, uploads included), interactive widgets, drafts (everything is published by design), incremental builds, styled admonitions.

**Newly listed as unsupported**, see [[Library/JasonLocklin/Site Generator/Unsupported]]:
* **Links to pages that don't exist yet.** They become dead links. A garden has many, so this matters, but turning them into plain text needs a page-exists check on every link, which would grow the link rewriting a lot. SilverBullet's Workbench → Maintenance and `tools/check_site.py` both find them.
* ~~**A page without a `date`** is published but treated as an index page.~~ Replaced in pass 4: a page without a date is now a draft.
* **Empty folders** stay in `_site/` after a page moves away.
* **Slug collisions**: `First frost` and `first-frost` publish to the same file.

**Considered and left out:** tags shown on each page, a sitemap, a 404 page (Caddy serves its own), code highlighting.

# Pass 3: similar work in zefhemel/silverbullet-libraries

Read on 2026-12-20 at commit `87ae830` (8 January 2026, before SilverBullet 3). It holds four libraries: Git, Ghost, WriteFreely and Assistant. None builds a static site, an RSS feed or backlinks.

The closest are **Ghost** and **WriteFreely**. Each is a share provider (`service.define` with `share:onboard` and `net.writeURI:…`) that pushes one page's Markdown to a hosted blog, which then does the HTML, slugs and feed itself. That is the opposite trade-off: no generator code, but a hosted CMS and one page at a time, with no wiki links between pages.

What was worth weighing, and why none of it is borrowed:
* **Settings through `config.define` and `config.get`**, so they live in `Library/Config` rather than in the library page. Worth it for a library installed from a repository and updated later. Here you copy the page and edit it, so a plain table is simpler.
* **Running commands with `shell.run`** (the Git library). The build could call `rsync` itself after writing `_site/`. You plan to schedule rsync separately, and the shell needs to be turned on for the space, so it stays out.
* **Title from the last part of the page name**, as Ghost does. `ssg.title` already does this, after checking frontmatter `title` first.

# Pass 4: drafts, descriptions, a page schema, speed

**Size now:** 164 lines of code, 89 lines of comments, 21 functions. The new lines are the page schema (about 15), publishing by date, `description` and `ssg.page`.

* **Drafts by date.** A page is published once its `date` has come; a missing or future date makes a draft. It's one comparison in `ssg.isPublished`, because `YYYY-MM-DD` strings sort like dates. A future date doubles as scheduling, but only goes live at the first build on or after that day.
* **`feed: false` instead of index pages.** Every page has a date, so you can sort by age. `feed: false` keeps a page off the feed and every recent list (home page, Tags page, backlinks), all of which come from `ssg.recent()`, so one field changes them together. That keeps index pages from listing themselves and from showing up as a backlink on every page they list.
* **Description.** Used for the page's `<meta name="description">` and the feed item's `<description>`. The full page HTML moved to `<content:encoded>`, where feed readers expect it.
* **Page schema.** Adds `title`, `description`, `date` and `feed` to the schema of SilverBullet's built-in `page` tag. Found live: `tag.define { name = "page", schema = … }` *replaces* the built-in properties (`tags`, `aliases`, …), so the code sets each property on its own with `config.set`. Any other field is allowed. The editor then warns about a badly written date, and `validate` warns about a missing description, everywhere outside `Library/`.
* **Extra fields** such as `shortTitle` or `mastodon` need no code: every template gets the whole `page` object. Found live: during a build, `_CTX.currentPage` only carries the page's name, so a page reads its own fields with `ssg.page(_CTX.currentPage.name)`, a three-line helper ([[Posts/Lua in a post]] shows it).

## Is the build slow?
Measured in this test setup (SilverBullet 3.0.1, headless Chromium, the space on a network mount):

| Space | Build time |
|---|---|
| 6 published pages | 2 to 3 seconds |
| 306 published pages, 4,563 links | 34 seconds |

That's about 0.1 seconds a page. Profiling 30 to 50 pages at a time, each page costs roughly:
* 27 ms to write its file and 13 ms to delete last build's copy,
* 9 ms for backlinks (most of it is running the `ssg.recent()` query again),
* 7 ms each to render the page and its backlinks list, and 6 ms to fill the template.

**Verdict:** fine for a garden of a few hundred pages, bound to a key and run now and then. A few thousand pages would take several minutes, and backlinks would grow faster than the page count, because each page runs the recent-pages query again. The first fix, if it's ever needed, is to run `ssg.recent()` once per build and pass the result along. It isn't done now because it adds state that every reader has to follow. A local disk will make writing files faster than here.

# Pass 5: packaging as a library

**Question:** can this be one easily installable library, and what is simplest to maintain?

What SilverBullet 3.0.1 does (from its own documentation and the Library Manager's code, checked 2026-12-20):
* **A library is one page** under `Library/`, with `name` (its own page name) and `tags: meta/library` in its frontmatter. By convention the path includes your GitHub user name: `Library/JasonLocklin/Site Generator`.
* **It can bring other files** listed under `files`, kept next to the library page. Installing fetches them from next to the library's address and writes them next to the installed page.
* **Updating** compares the library page with the published one. If you changed the page locally, it asks before overwriting. **The listed files are rewritten without asking.**
* **Settings belong in [[Library/Config]]**, through `config.define` (in the library) and `config.set` (in your config), as the built-in Journal library does. Updates never touch them.
* Libraries are installed from a web address (`https://…` or a GitHub file) with `Library: Install`, or from a repository page added with `Library: Add Repository`.

What changed:
* **One library page plus four template files and two documentation files**, all under `Library/JasonLocklin/`. Installing is one command.
* **Settings moved out of the code** into `config.define("ssg", …)` with defaults, so you set only what you change, in [[Library/Config]]. Templates read them as `site.title`, `site.baseUrl` and so on.
* **Templates you edit live outside the library.** The bundled templates are rewritten on every update, so they're examples. Copy the four pages to your own folder, such as `Library/Site/`, and set `templates = "Library/Site/"`. This is the Journal library's pattern too (its `journal.template` setting). Putting the templates inside the library page instead would make an update ask about overwriting your CSS every time, so that was rejected.

**Tested** in the live server with a stand-in address, since the library isn't on GitHub yet: the install steps (`share.install`, then writing each listed file) put the page and files in place, the build used the settings from [[Library/Config]], a copy of the templates in `Library/Site/` overrode the bundled ones, and an update rewrote the library page and bundled templates while the copies in `Library/Site/` stayed as they were. The Library Manager's own screen wasn't clicked through.

# Pass 6: SilverBullet's style, and reading it as a newcomer to Lua

**Where the style comes from.** SilverBullet's repository points Lua code at one documentation page, `Reference/Space Lua/Conventions` (marked work in progress). It asks for:
* two-space indents and camelCase names,
* one namespace table per library, created with `name = name or {}`,
* `local` for everything that doesn't need to be seen outside its block,
* `*.define` for things that register themselves (commands, config, tags).

The `Reference/Space Lua` page adds `---` documentation comments with `@param` and `@return` above functions, which SilverBullet turns into the function's documentation (`spacelua.describe`). The built-in Library pages write them that way. Zef Hemel's own libraries (written before version 3) use the namespace table and `local function`, without the doc comments. Nothing covers how to lay out a library page beyond frontmatter, so the page keeps the shape his libraries use: what it does, how to configure it, then the implementation.

**What changed:**
* **Public versus private.** Only seven functions are public now: `ssg.recent`, `ssg.pagesOf`, `ssg.page`, `ssg.title`, `ssg.links` and `ssg.escape` (used by pages and templates), and `ssg.build`. The other thirteen are `local`, so a reader knows at a glance what pages can rely on. One cost: you can't call a local helper from the Console to try it out.
* **Doc comments** in the `---` form, with `@param` and `@return`, on every function. They now show up in `spacelua.describe("ssg.recent")`.
* **Two helpers became one.** `ssg.pagesOf(objects)` replaces `ssg.pageSet` plus `ssg.pagesIn`. Backlinks leave out a page's links to itself in their own query instead of deleting it from a set afterwards. The Tags page reads `ssg.links(ssg.pagesOf(group))`.
* **Names that say what they are:** `rootOf(page)` for the way back up from a page, `codeBlock(page)` for reading a template, `writeText` for writing text (the file copy writes bytes directly). `feed(site)` takes the settings instead of reading them a second time.
* **A primer for Lua newcomers** at the top of the page ("Lua you'll meet here"): tables, `ipairs`, `or` defaults, tables as sets, `..` and `#`, string patterns and why `(s:gsub(…))` has parentheses, and `query[[ … ]]`. The code then explains only what is particular to each spot.

**Size:** 169 lines of code (was 172), 123 comment lines (was 89, the doc annotations account for most of the rise), 20 functions (was 21), of which 7 public (was 21). Retested live: 68 local links, 0 broken, 4 feed items, the same pages published.

# Pass 7: kept in the space, not installed

You'll keep the library in your own space and website repo, not install it from GitHub. Nothing will update over the templates, so the override from pass 5 had no job left:
* **Dropped the `templates` setting** and the copy-to-`Library/Site/` step. The templates are the pages next to the library page, edited in place, and the code finds them through one `local templateFolder`.
* **Kept the library shape** (`name`, `tags: meta/library`, `files`). It costs nothing, and publishing it later stays possible.
* **Kept settings in [[Library/Config]]**, so the code is the same in every space and only the settings differ.

# Pass 8: diagrams (2026-12-21)

` ```mermaid ` blocks become SVG pictures, drawn by the Pele library at build time (see Diagrams on [[Library/JasonLocklin/Site Generator]]).
* **Files, not inline SVG.** `markdownToHtml` escapes `&` again inside raw HTML, so inline SVG needed workarounds. A picture file needs none, and feed readers show it too.
* **In the generator, not an add-on library.** A separate library needed two hooks in the generator, for code blocks and for CSS. Diagrams were their only user, so the code moved here, about 58 lines shorter. The look stays its own page, [[Library/JasonLocklin/Site Generator/Diagrams]].
* **Only fences at the start of a line** become pictures, so an indented example of a fence stays text.
* **A diagram that can't be drawn** stays as code, and the build shows a notification, so it can't go live unnoticed.

# Pass 9: code blocks and an audit (2026-12-21)

* **Code blocks** are marked the same way in every language: brackets, and comments from `# ` or `//` to the line's end (`markCode`). No rules per language, so the code stays short and a few comments (Lua's `--`, CSS's `/* */`) stay unmarked.
* **A page name with a dot** ("Release 2.0") was written without `.html`. Now a page always gets `.html`; only other names keep their extension.
* **A repeated header** ("Notes" twice) gave two equal ids. The second now gets `-2`.
* **`//host/…` links** were taken for local pages. They stay as written.
* **A `<pre>` written as HTML** inside a paragraph stays as written.
* **Two names that make one file** ("Hello World" and "hello world") lost one page without a word. Here a warning was simpler than a fix: the build says which two, and you rename one. `warn` prints it for `sb lua` and shows it in the editor; a diagram that can't be drawn uses it too.
* **The site title** is escaped in the Page template.
