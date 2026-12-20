---
title: Pages
date: 2024-01-01
feed: false
description: "Every page in the garden, newest first."
---
Every page in the garden, newest first. Topics are on [[Tags]].

${query[[
  from p = ssg.recent()
  select {Date = p.date, Page = ssg.link(p), Tags = table.concat(p.tags or {}, ", ")}
]]}
