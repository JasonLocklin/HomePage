---
date: 2024-01-01
feed: false
title: Tags
description: "Every topic on the site, with its posts."
---
Every tag used on a page, with the pages that carry it. The query groups the index's tag objects (from frontmatter `tags` and from `#hashtags` in the text) by name, and `ssg.pagesOf` turns each group into the recent pages (published, without `feed: false`) that carry it.

${template.each(query[[
    from t = index.tag("tag")
    where t.page:sub(1, 8) ~= "Library/"
    group by t.name
    order by key
]], template.new[==[
    ## ${key}
    ${ssg.links(ssg.pagesOf(group))}
]==])}
