---
title: Pages
published: true
description: "Every page in the garden, newest first."
---
Every page in the garden, newest first. Topics are on [[Tags]].

${query[[
  from p = ssg.recent()
  select {Date = p.published, Page = ssg.link(p)}
]]}
