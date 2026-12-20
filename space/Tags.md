---
date: 2024-01-01
feed: false
title: Tags
description: "Every topic on the site, with its posts."
---
Posts by topic, newest first.

${table.concat(query[[
    from t = index.tag("tag")
    where t.page:sub(1, 8) ~= "Library/"
    group by t.name
    having #ssg.pagesOf(group) > 0
    order by key
    select "#" .. key
]], " · ")}

${template.each(query[[
    from t = index.tag("tag")
    where t.page:sub(1, 8) ~= "Library/"
    group by t.name
    having #ssg.pagesOf(group) > 0
    order by key
]], template.new[==[
    ## ${key}
    ${ssg.links(ssg.pagesOf(group))}
]==])}
