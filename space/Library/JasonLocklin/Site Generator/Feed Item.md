---
description: One post in feed.xml.
---
One `<item>` of the feed. Filled in with `title`, `description` (the page's summary), `link` (absolute), `date` (RFC 822) and `content` (the page's full HTML, escaped), all escaped where needed.

```xml
  <item>
    <title>${title}</title>
    <link>${link}</link>
    <guid>${link}</guid>
    <pubDate>${date}</pubDate>
    <description>${description}</description>
    <content:encoded>${content}</content:encoded>
  </item>
```
