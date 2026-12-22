---
description: Features and edge cases the site generator leaves out on purpose, and how to write pages so they publish cleanly.
---
# Unsupported on purpose

[[Library/JasonLocklin/Site Generator]] is kept small enough to read in one sitting. Anything that would make it much longer is left out and listed here instead; [[Library/JasonLocklin/Site Generator/Review]] explains each choice. Write pages in this space with these rules in mind.

# Pages and dates
* **Every page with a `date` that has come is published.** A page with no `date`, or a future one, is a draft. There is no other way to keep a page private: keep private notes in another space.
* **Write dates as `YYYY-MM-DD`.** The editor warns about any other format, and the build stops at it. A time after the date (`2026-12-10T08:00`) is fine.
* **"Today" is the date where the build runs.** A page dated today goes live with the first build of the day, in the time zone of the browser or server running the build.
* **A draft's pictures are still copied**, and links to a draft become dead links until it's published.
* **Every page needs a `description`.** The editor warns when one is missing, but the build doesn't stop: the page gets the site's description instead.
* **During a build, `_CTX.currentPage` only carries the page name.** To read a page's own fields from inside it, use `ssg.page(_CTX.currentPage.name)`.
* **Two names can't make the same slug**, because they would publish to the same file and the build stops. Examples are `First frost` and `first-frost`, and names differing only in upper and lower case. Keep names distinct after lowercasing and turning spaces and punctuation into `-`.
* **A `#tag` needs a page without `feed: false`.** The Tags page lists only recent pages, so the build stops at a hashtag that no recent page carries.

# Links and files
* **Write every local path from the space root.** `[[Garden/Composting]]` and `![A picture](Posts/frost.png)` work. Relative paths starting with `./` or `../` don't: the wiki link becomes a dead `#` link and the picture shows "Error loading image".
* **Link to pages and files with wiki links.** `[[Garden/Composting|text]]` and `[[Docs/report.pdf]]` work, and they are what SilverBullet inserts by default. A Markdown link to something in the space, `[text](Garden/Composting)`, is copied as it is and breaks. Keep Markdown links for the web: `[text](https://…)`.
* **Links to pages that don't exist yet become dead links** (a "not found" page). Workbench → Maintenance in SilverBullet lists them, and so does `tools/check_site.py` on the built site.
* **Keep pictures and other files outside `Library/`**, and don't start a top-level file or folder name with `.` or `_`. Those are not copied to the site.

# Lua in pages
* **Expressions run once, at build time.** A `${…}` query shows what was true when you ran `Site: Build`. Rebuild to refresh it.
* **Nothing interactive survives.** Buttons, `widgets.*` (tables, boards, calendars) and anything else that needs a click becomes dead HTML or disappears. Tasks show as checkboxes that do nothing.
* **Indent template lines by four spaces.** Inside `template.new[==[ … ]==]` in a page, a line starting with `*`, `#` or `>` ends the expression early, so the page shows Lua source instead of a list. `template.new` removes the four spaces again. See [[index]] and [[Tags]].
* **Don't nest `template.new` inside another template string.** It fails with a Lua error. Call a helper such as `ssg.links` from the outer template instead, as [[Tags]] does.
* **Helpers used by pages live under `Library/`.** Since SilverBullet 3, `space-lua` blocks run only there.

# Headers
* **Header links land on the first header with that text.** Ids are slugs of the header text (`## My Header` becomes `my-header`), and a repeated header, including one pulled in by a transclusion, gets `-2`, `-3` and so on.

# Looks
* **Comments in code blocks are found without rules per language.** `# ` and `//` start one, so Python's `7 // 2` is dimmed from the `//`. Lua's `--` and CSS's `/* */` aren't dimmed.
* **Admonitions** (`> **note** Note`) come out as plain block quotes, with no class to style them by.
* **The site doesn't use SilverBullet's own styles.** All the styling is in [[Library/JasonLocklin/Site Generator/Style]].
* **Pages don't show their tags**, to keep [[Library/JasonLocklin/Site Generator/Page]] short.

# The library
* **It is kept in this space, not installed.** The templates and the code are yours to edit in place. If you ever install it from GitHub with `Library: Install` instead, an update would rewrite the templates without asking, so keep edits in the copy you publish from.
* **Settings go in [[Library/Config]]**, not in the library page, so the code stays the same in every space.

# The build
* **`_site/` lives inside this space.** SilverBullet shows its files as documents. Don't edit them: each build deletes them and writes everything again. Empty folders left behind when a page moves stay until you delete them.
* **No incremental builds.** Every build renders every page: about 30 seconds for 300 pages in testing, minutes for thousands. See [[Library/JasonLocklin/Site Generator/Review]].
* **Building from a shell** (`sb lua 'ssg.build()'`) needs the server's Runtime API, which needs Chrome or Chromium on the server. Without it, build from the command palette in a browser.
