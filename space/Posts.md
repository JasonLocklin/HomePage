---
title: Posts
date: 2024-01-01
feed: false
description: "Every post on the site, newest first."
---
Every post, newest first. Topics are on [[Tags]].

${query[[
  from p = ssg.recent()
  select {Date = p.date, Post = ssg.link(p), Tags = table.concat(p.tags or {}, ", ")}
]]}
