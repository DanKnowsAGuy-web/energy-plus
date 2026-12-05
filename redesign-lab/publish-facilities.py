#!/usr/bin/env python3
"""Copy the v8 facility pages to their live addresses.

Energy Plus: slashyourenergycost.com/<type>/   (root site repo; hotels -> hotels repo)
CPL:         slashyourenergycost.com/cpl/<type>/ (cpl repo)

Usage: publish-facilities.py <energy-plus repo> <root site repo> <hotels repo> <cpl repo>
Run after build-v8-facilities.py and build-cpl-v8.py.
"""
import os, re, sys

EP, SITE, HOTELS, CPL = sys.argv[1:5]
LAB = os.path.join(EP, "redesign-lab", "lab")
SLUGS = ["grocery", "cold-storage", "hotels", "restaurants", "healthcare", "convenience",
         "manufacturing", "fitness", "data-centers", "multifamily", "office", "retail-centers"]

def rewrite(html, cpl):
    html = html.replace('"../redesign-v8/', '"/energy-plus/redesign-lab/lab/redesign-v8/')
    html = html.replace('"../cpl-v8/', '"/energy-plus/redesign-lab/lab/cpl-v8/')
    html = html.replace('"../../../walkthrough/', '"/energy-plus/walkthrough/')
    html = html.replace('"../../how-it-works.html', '"/cpl/how-it-works.html' if cpl else '"/how-it-works.html')
    html = html.replace('"../../assets/', '"/energy-plus/redesign-lab/assets/')
    html = html.replace("'../../assets/", "'/energy-plus/redesign-lab/assets/")
    if not cpl:
        html = re.sub(r'\s*<meta name="robots" content="noindex, nofollow">', '', html)
    left = re.findall(r'["\'(]\.\./[^"\')]*', html)
    if left:
        raise SystemExit("unrewritten relative paths: %s" % sorted(set(left)))
    return html

def put(path, html):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)

for s in SLUGS:
    ep_src = open(os.path.join(LAB, "redesign-v8-" + s, "index.html"), encoding="utf-8").read()
    cpl_src = open(os.path.join(LAB, "cpl-v8-" + s, "index.html"), encoding="utf-8").read()
    ep_dest = os.path.join(HOTELS, "index.html") if s == "hotels" else os.path.join(SITE, s, "index.html")
    put(ep_dest, rewrite(ep_src, False))
    put(os.path.join(CPL, s, "index.html"), rewrite(cpl_src, True))
    print("ok", s)
