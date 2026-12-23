---
description: How to write pages for this site, what the generator can't do, and why it works this way.
---
# Rules for pages
* **`published: 2026-01-31`** publishes a page once that date has come: the day it went on the website, or was last changed in a way that matters. A page without `published`, or with a future date, is a draft and is left out of the site. A future date works as a schedule: the page goes live with the first build on or after it. There is no other way to keep a page private: keep private notes in another space.
* **`published: true`** publishes a page without a date. It stays out of the feed, the home page's list, the Tags page and backlinks. Use it for index pages such as [[index]] and [[Tags]], and for other pages that aren't notes or posts, such as an About page.
* **Description**: every page needs a `description`, used for the page's meta description and in the feed. The editor warns when one is missing. The build doesn't stop: the page gets the site's description.
* **`mastodon`, `bluesky`**: the address of a post about the page. The page then ends with links to discuss it there.
* **Other fields** are welcome, such as a `shortTitle`. The templates don't use them, but Lua in your pages and templates can.
* **New pages**: `Site: New Page` makes one from [[Library/Site/New Page]], with every field above in its frontmatter.

# When the build stops
The build stops with an error that says what to fix, instead of publishing something broken:

* a `published` that is neither `true` nor starts with `YYYY-MM-DD`,
* two names that make the same file,
* a diagram Pele can't draw,
* a `${…}` with a Lua error, or a `![[transclusion]]` of something that isn't there,
* a `#tag` that no page with a publish date carries, because the Tags page has no section for it.

A bad date is found before the last build is deleted. After any other error `_site/` is incomplete, without a `feed.xml`, until you fix the page and build again.

# Diagrams
Write a diagram as a fenced ` ```mermaid ` block:

    ```mermaid
    flowchart LR
      accTitle: How a page is published
      Write --> Build --> Publish
    ```

In the editor, the [[Library/silverbulletmd/Pele]] library draws it. `Site: Build` asks the same Pele to draw it once, phone-narrow, into a picture file in `_site/diagrams/`, with the look of [[Library/Site/Diagrams]] inside the file, so it looks the same in feed readers. From 48rem (768 px) wide it sits on the right of the text. On a narrower screen it goes across the page. `accTitle:` gives the picture its alt text; without one it is "Diagram". The site gets no script.

This needs Pele, with its bundle downloaded for offline use (**Pele: Download bundle for offline use**). Without Pele, or for a diagram Pele can't read, the build stops and shows why.

# Limits
## Pages and dates
* **Write dates as `YYYY-MM-DD`.** The editor warns about any other format, and the build stops at it. A time after the date (`2026-12-10T08:00`) is fine.
* **"Today" is the date where the build runs.** A page dated today goes live with the first build of the day, in the time zone of the browser or server running the build.
* **A draft's pictures are still copied**, and links to a draft become dead links until it's published.
* **Two names can't make the same slug**, because they would publish to the same file and the build stops. Examples are `First frost` and `first-frost`, and names differing only in upper and lower case. Keep names distinct after lowercasing and turning spaces and punctuation into `-`.
* **A `#tag` needs a page with a publish date.** The Tags page lists only those, so the build stops at any other hashtag.

## Links and files
* **Write every local path from the space root.** `[[Garden/Composting]]` and `![A picture](Posts/frost.png)` work. Relative paths starting with `./` or `../` don't: the wiki link becomes a dead `#` link and the picture shows "Error loading image".
* **Link to pages and files with wiki links.** `[[Garden/Composting|text]]` and `[[Docs/report.pdf]]` work, and they are what SilverBullet inserts by default. A Markdown link to something in the space, `[text](Garden/Composting)`, is copied as it is and breaks. Keep Markdown links for the web: `[text](https://…)`.
* **Links to pages that don't exist yet become dead links** (a "not found" page). Workbench → Maintenance in SilverBullet lists them, and so does `tools/check_site.py` on the built site.
* **Keep pictures and other files outside `Library/`**, and don't start a top-level file or folder name with `.` or `_`. Those are not copied to the site.

## Lua in pages
* **A misspelled name shows nothing.** `${totl}` is not an error in Lua: it is `nil`, an empty text. A misspelled function, `${totl()}`, does stop the build.
* **Queries see drafts too.** `index.contentPages()` and `index.tag(…)` include pages that are not published. `ssg.recent()` has only published pages with a date.
* **Expressions run once, at build time.** A `${…}` query shows what was true when you ran `Site: Build`. Rebuild to refresh it.
* **Nothing interactive survives.** Buttons, `widgets.*` (tables, boards, calendars) and anything else that needs a click becomes dead HTML or disappears. Tasks show as checkboxes that do nothing.
* **Indent template lines by four spaces.** Inside `template.new[==[ … ]==]` in a page, a line starting with `*`, `#` or `>` ends the expression early, so the page shows Lua source instead of a list. `template.new` removes the four spaces again. See [[index]] and [[Tags]].
* **Don't nest `template.new` inside another template string.** It fails with a Lua error. Call a helper such as `ssg.links` from the outer template instead, as [[Tags]] does.
* **Helpers used by pages live under `Library/`.** Since SilverBullet 3, `space-lua` blocks run only there.

## Headers
* **Header links land on the first header with that text.** Ids are slugs of the header text (`## My Header` becomes `my-header`), and a repeated header, including one pulled in by a transclusion, gets `-2`, `-3` and so on.

## Looks
* **Comments in code blocks are found without rules per language.** `# ` and `//` start one, so Python's `7 // 2` is dimmed from the `//`. Lua's `--` and CSS's `/* */` aren't dimmed.
* **Admonitions** (`> **note** Note`) come out as plain block quotes, with no class to style them by.
* **The site doesn't use SilverBullet's own styles.** All the styling is in [[Library/Site/Templates]].

## The library
* **[[Library/JasonLocklin/Site Generator]] is shared with other people, so don't edit it here.** An update overwrites it. What is particular to this site goes in [[Library/Config]] (settings), [[Library/Site/Templates]] (HTML, CSS and feed) and [[Library/Site/Extras]] (Lua).

## The build
* **`_site/` lives inside this space.** SilverBullet shows its files as documents. Don't edit them: each build deletes them and writes everything again. Empty folders left behind when a page moves stay until you delete them.
* **No incremental builds.** Every build renders every page: about 30 seconds for 300 pages in testing, minutes for thousands.
* **Building from a shell** (`sb lua 'ssg.build()'`) needs the server's Runtime API, which needs Chrome or Chromium on the server. Without it, build from the command palette in a browser.

# Why it works this way
## Publishing
* **One field** decides whether a page is published, when, and whether it is in the lists. It can't be left empty to mean "no date": SilverBullet can't tell an empty field from a missing one, and a forgotten date would publish a draft.
* **One recent list.** The home page, the Tags page, the feed and backlinks all start from `ssg.recent()`, so `published: true` takes a page off all of them. Otherwise, index pages would list themselves and show up as backlinks everywhere.
* **An error, not a workaround.** For a bad date, two names for one file, a broken diagram or a tag without a section, the build stops and says what to fix. That is less code than handling each case, and you can't miss it.

## Names and links
* **One slug function** makes file names, header ids and `#anchors`, so they agree. It keeps letters such as Polish `ż`: without them, `Zażółć` would become `za`.
* **Links to missing pages stay dead links.** Turning them into text needs a check on every link. Workbench → Maintenance and `tools/check_site.py` both find them.

## Diagrams and code blocks
* **Diagrams are files, not inline SVG.** `markdownToHtml` escapes `&` again inside raw HTML, so inline SVG needs workarounds. Feed readers show the files too.
* **Code blocks have no rules per language**, which keeps `markCode` short.

# Lua you'll meet here
* **Tables** are Lua's only data structure. `{ title = "x" }` is a record, `{ "a", "b" }` a list (counted from 1), and `t.title` reads a field.
* **`for _, p in ipairs(list) do … end`** walks a list in order. `ipairs` gives the position and the item; `_` is the usual name for a value you don't need.
* **`a or b`** gives `a` unless it is `nil` or `false`, so `x = x or {}` means "use x, or a new table if there isn't one yet". `cond and a or b` is Lua's if-else expression.
* **A table as a set**: `seen[name] = true` adds a name, and `seen[name]` is `true` or `nil` when you look one up.
* **`..`** joins strings, **`#list`** counts a list, **`~=`** means "not equal".
* **String patterns**, Lua's small regular expressions: `%a` a letter, `%w` a letter or digit, `%s` space, `%p` punctuation, `.` any character, `[^/]` anything but `/`, `+` one or more, `-` as few as possible, `^` and `$` the start and end, `%` escapes a special character, and `( )` captures a part to return. `s:gsub(pattern, replacement)` replaces every match and returns the new string *and* a count; wrapping the call in parentheses, `(s:gsub(…))`, keeps just the string.
* **`query[[ … ]]`** is SilverBullet's own addition: a query over the index or over a list, with `from`, `where`, `order by`, `limit` and `group by`. `[[ … ]]` is a Lua long string, which can span lines.
