---
description: The RSS 2.0 wrapper for feed.xml. Each post goes in as a Feed Item.
---
The outside of `feed.xml`. `${items}` is all the [[Library/JasonLocklin/Site Generator/Feed Item]] blocks, newest post first. The two `xml-stylesheet` lines make browsers show the feed as a page: through `feed.xsl` where the browser has XSLT (Firefox, Safari), else styled by `feed.css` (Chrome). Both are plain files at the top of the space; feed readers ignore them. Settings (`site`) come from the `ssg` configuration, see [[Library/JasonLocklin/Site Generator]].

```xml
<?xml version="1.0" encoding="UTF-8"?>
<?xml-stylesheet type="text/xsl" href="feed.xsl"?>
<?xml-stylesheet type="text/css" href="feed.css"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:content="http://purl.org/rss/1.0/modules/content/">
<channel>
  <title>${ssg.escape(site.title)}</title>
  <link>${site.baseUrl}</link>
  <description>${ssg.escape(site.description)}</description>
  <copyright>© ${os.date("%Y")} ${ssg.escape(site.title)}, CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/</copyright>
  <atom:link href="${site.baseUrl}feed.xml" rel="self" type="application/rss+xml"/>
${items}
</channel>
</rss>
```
