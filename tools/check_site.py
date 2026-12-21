"""Check a built _site folder: every local href/src points at a file that
exists, every #anchor exists on its target page, and feed.xml parses.
Usage: python3 check_site.py path/to/_site"""
import os, re, sys, urllib.parse, xml.dom.minidom

site = sys.argv[1]
feed = xml.dom.minidom.parse(os.path.join(site, "feed.xml"))
print("feed items:", len(feed.getElementsByTagName("item")))
checked = broken = 0
for root, _, files in os.walk(site):
    for f in files:
        if not f.endswith(".html"):
            continue
        page = os.path.join(root, f)
        for attr, url in re.findall(r'(href|src)="([^"]*)"', open(page).read()):
            if re.match(r"^([a-z]+:|//)", url):
                continue  # external link: https:, mailto:, //host/
            checked += 1
            path, _, frag = url.partition("#")
            target = os.path.normpath(os.path.join(root, urllib.parse.unquote(path))) if path else page
            if not os.path.exists(target):
                print("MISSING", page, url); broken += 1
            elif frag and frag not in re.findall(r' id="([^"]+)"', open(target).read()):
                print("NO ANCHOR", page, url); broken += 1
print("local links checked:", checked, "broken:", broken)
sys.exit(1 if broken else 0)
