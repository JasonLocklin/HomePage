---
title: Five Thousand Pages of Quarto
description: Using Quarto to Create a Website Documenting all Public Schools in Ontario
# date: 2026-12-20   # remove the # to publish; no date = a draft
tags:
  - R
# mastodon: https://…     # a post about this page, for "Discuss this page"
# bluesky: https://bsky.app/profile/…/post/…
---
The province of Ontario publishes open  achievement, demographic, and survey data from the nearly five thousand publicly funded schools in the province via it’s Ministry website and that of it’s agency for standardized testing, 

## A survey of the School-Related Open Data

* School data across 2 websites, all the files identified, how many rows and columns across that many tables.
* What types/categories they measure.
* licenses, formats, data shapes and tye column naming schemes and data types.

## Toward a Tidy Dataset

* EXplain tidy data.
* Approach to catologue all the open data and create a matching catologue based on a tidy data specification.
* The final product

## The R package of Ontario Schools Open Data

* The OnSchools package
* Demonstrating how easy it is to install, download, and complete simple calculations.

## A Quarto Website providing data for every school in the Province

* The first application of the OnSchools package is to replicate the Ministry of Ontario’s “School information finder” and EQAO’s simmilar “School results” school-level websites.
* These are large, high budget websites. Can a researcher replicate them on a tiny budget with Quart9 and provide a stable, performant alternative?
* Can ggplot graphics provide improved data visualizations at this scale?
* Describing the index and board pages and maps.
* Describe the school pages layout and design.
* Notes on hosting:
  * Quarto websites are static html, so only a basic webserver is required. Every page is generated once, and simply served as complete files as users browse the website
  * This allows a very minimal host. For this project, a very small VPS was selected (approximate cost $7CAD/month). In this case, the operating system is OpenBSD and the webserver is Caddy. Neither choice was made for performance, and the effect would be simmilar with other operating systems and webservers.
  * To further minimize bandwidth and CPU consumption, all pages were pre-compressed with gzip and bottle and the server configured to serve only those.
  * The html pages compress well, and ggplot2 was configured to render all figures and maps as SVG images, which also compress well.
  * Some basic performance and load testing.

  


