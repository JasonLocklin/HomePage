# jason.locklin.science

My personal website. I write it in [SilverBullet](https://silverbullet.md), and a small Space Lua
[site generator](https://github.com/JasonLocklin/silverbullet-site-generator) turns the pages into a static site. The site has
no JavaScript, no web fonts and no requests to other sites.

## What is where

| Path | What it is |
|---|---|
| `space/` | The SilverBullet space. Every page of the site is a Markdown page here |
| `space/index.md`, `Pages.md`, `Tags.md` | Index pages. Lua chunks (`${…}`) make their lists and tables at build time |
| `space/About.md`, `Now.md`, `Uses.md`, `Links.md` | Ordinary pages |
| `space/Pages/` | The garden's pages |
| `space/images/`, `space/Jason_Locklin_Resume.pdf` | Files that pages use |
| `space/Library/Config.md` | Site settings: title, description, address |
| `space/Library/JasonLocklin/Site Generator.md` | The generator, a shared library. Don't edit it here |
| `space/Library/Site/Templates.md` | The HTML layout, the CSS (light text on warm grey with an amber accent, like an old terminal) and the outside of the feed |
| `space/Library/Site/Extras.md`, `Diagrams.md` | What this site adds to the generator: icon links, marked code blocks, the look of diagrams |
| `space/Library/Site/Guide.md` | How to write pages, and what the generator can't do |
| `space/Library/Site/New Page.md` | The template for a new page, with every frontmatter field |
| `space/Library/Site/Amber CRT.md` | The editor's colours |
| `space/_site/` | The built site (not in git) |
| `Caddyfile` | A preview server for the built site |
| `tools/check_site.py` | Checks the built site for broken links and a broken feed |
| `tools/crt_image.py`, `portraits/` | Gives a picture the CRT look (tint, curved corners, scan lines); the portraits' originals |
| `tools/deploy.sh` | Copies the built site to the web server, if `.env` says where; run hourly by cron |

## Writing a page

Run **Site: New Page** in SilverBullet (or `Page: From Template`, then `New Page`). It asks for a name under
`Pages/` and fills in the frontmatter. A finished page looks like this:

```yaml
---
title: "Use a Real Calculator"
published: 2026-06-05
description: "One or two sentences for search results and the feed."
tags:
- computing
- soapbox
mastodon: https://mastodon.social/@example/1234567890
---
```

- **`published`** publishes the page on that day. Change it when the page changes in a way that matters. A page without it, or
  with a future date, is a draft and is not on the site.
- **`description`** is necessary. SilverBullet warns when it is missing.
- **`published: true`** publishes a page without a date, and keeps it off the feed and the page lists. Use it for pages such as About.
- **`mastodon`, `bluesky`**: the address of a post about the page. The page then ends with "Discuss this page" links.
- **`smallweb_ignore: true`** marks a post to leave out of a plain-text small-web copy of the site, if one comes back.
- **Links** to pages and files are wiki links: `[[Pages/R language|R]]`, `[[Jason_Locklin_Resume.pdf|résumé]]`. Use
  Markdown links only for other sites. Pictures: `![Alt text](images/name.png)`.
- The file name becomes the address: `Pages/R language` is `/pages/r-language.html`.
- **A link with an icon**, on any page: `${ssg.iconLink("GitHub", "https://github.com/JasonLocklin")}`. The icon is
  `space/images/icons/<name>.svg` (lower case, spaces as `-`: `google-scholar.svg`). A new icon: an SVG with `fill="#ffb000"`.

`space/Library/Site/Guide.md` lists the other rules.

## Pictures with the CRT look

The portraits' CRT look is in the picture files, not in the CSS. To give another picture the same look:

```sh
uv run --no-project --with pillow --with numpy python tools/crt_image.py original.jpg space/images/name.webp 240
```

The last number is the height the page shows the picture at, in CSS pixels; leave it out if the page shows it at its own
size. Keep the original outside `space/` (like `portraits/`), so it is not published.

## Building

1. Run SilverBullet with `space/` as a space, and open it in a browser.
2. Run **Site: Build** (Ctrl-Alt-b). It writes `space/_site/` in about a second.

From a shell, `sb lua 'ssg.build()'` does the same. It needs Chrome or Chromium on the SilverBullet server.

Check the result: `python3 tools/check_site.py space/_site`

## Preview

From this folder: `caddy run --config Caddyfile`. Then open `http://<this machine>:8081/` from any computer on the
network.

## Publishing

`tools/deploy.sh` copies the last build (`space/_site/`) to the web server with rsync over SSH. It reads `.env` (not in
git; see `.env.example`): the SSH key, the server and the folder. It refuses to copy when there is no complete build.

On the machine that builds:

1. `.env` from `.env.example`, and a key only for this: `ssh-keygen -t ed25519 -N '' -f ~/.ssh/website_deploy`.
2. Connect once by hand, so `known_hosts` holds the server's host key. The script then refuses any other host key.
3. Run it hourly from cron (`crontab -e`): `0 * * * * /opt/silverbullet/spaces/homepage/tools/deploy.sh`

On the server (OpenBSD: its base `openrsync` receives the copy, nothing to install), pin the key in the deploy user's
`~/.ssh/authorized_keys` to that one command, from that one address:

```
restrict,from="<home IP>",command="<the command>" ssh-ed25519 AAAA… website_deploy
```

To find `<the command>`, set `command="echo $SSH_ORIGINAL_COMMAND >/tmp/deploy-command"` first, run `tools/deploy.sh`
once (it fails), and copy the line from `/tmp/deploy-command`. It stays the same while the script's options do.

## License

The site's content (its pages and pictures) is licensed under
[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): share and adapt it, with credit, for non-commercial purposes.
