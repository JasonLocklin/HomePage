---
title: Tags
date: 2024-01-01
feed: false
description: "Every topic on the site, with its posts."
---
Posts by topic, newest first.

${table.concat(query[[from g = ssg.tags() select "#" .. g.key]], " · ")}

${template.each(ssg.tags(), template.new[==[
    ## ${key}
    ${ssg.links(ssg.pagesOf(group))}
]==])}
