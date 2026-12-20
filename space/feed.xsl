<?xml version="1.0" encoding="utf-8"?>
<!--
  Shows feed.xml as a page when someone opens it in a browser; feed readers ignore it.
  It uses the site's own style.css, so the feed looks like the rest of the site.
  The build copies this file to _site/ as it is. Browsers without XSLT show the raw XML.
-->
<xsl:stylesheet version="1.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform">
  <xsl:output method="html" encoding="UTF-8" indent="yes"/>

  <xsl:template match="/rss/channel">
    <html lang="en">
      <head>
        <meta charset="utf-8"/>
        <meta name="viewport" content="width=device-width, initial-scale=1"/>
        <title>Feed · <xsl:value-of select="title"/></title>
        <link rel="stylesheet" href="style.css"/>
      </head>
      <body>
        <header>
          <a class="site" href="index.html"><xsl:value-of select="title"/></a>
          <nav aria-label="Site">
            <a href="posts.html">Posts</a>
            <a href="about.html">About</a>
            <a href="now.html">Now</a>
            <a href="uses.html">Uses</a>
            <a href="links.html">Links</a>
            <a href="tags.html">Tags</a>
          </nav>
        </header>
        <main id="main">
          <h1>RSS feed</h1>
          <p class="date">This is a web feed. To follow new posts, copy this page's address into your feed reader.</p>
          <table>
            <thead><tr><th>Date</th><th>Post</th></tr></thead>
            <tbody>
              <xsl:for-each select="item">
                <tr>
                  <!-- pubDate is "Fri, 05 Jun 2026 12:00:00 GMT": show "05 Jun 2026" -->
                  <td><xsl:value-of select="substring(pubDate, 6, 11)"/></td>
                  <td>
                    <a href="{link}"><xsl:value-of select="title"/></a><br/>
                    <xsl:value-of select="description"/>
                  </td>
                </tr>
              </xsl:for-each>
            </tbody>
          </table>
        </main>
      </body>
    </html>
  </xsl:template>
</xsl:stylesheet>
