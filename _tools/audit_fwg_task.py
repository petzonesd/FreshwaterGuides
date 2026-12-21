#!/usr/bin/env python3
"""Scoped audit for the freshwaterguides.com daily-improvement task.
Covers: index.html, guides/, fish/, aquascaping/, shrimp/, san-diego/, glossary/, labels/
Excludes: care/ (owned by the sibling task)
Checks: internal links resolve, JSON-LD parses, sitemap entries exist on disk,
footer sites-row present, meta description length, title length.
"""
import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCOPE_DIRS = ["guides", "fish", "aquascaping", "shrimp", "san-diego", "glossary", "labels"]
SCOPE_FILES = ["index.html"]

errors = []
warnings = []

def all_html_files():
    files = []
    for f in SCOPE_FILES:
        p = os.path.join(ROOT, f)
        if os.path.isfile(p):
            files.append(p)
    for d in SCOPE_DIRS:
        base = os.path.join(ROOT, d)
        for dirpath, _, filenames in os.walk(base):
            for fn in filenames:
                if fn.endswith(".html"):
                    files.append(os.path.join(dirpath, fn))
    return sorted(set(files))

files = all_html_files()
print(f"Scanning {len(files)} files...")

sitemap_path = os.path.join(ROOT, "sitemap.xml")
sitemap_urls = set(re.findall(r"<loc>https://freshwaterguides\.com(/[^<]*)</loc>", open(sitemap_path, encoding="utf-8").read()))

for fp in files:
    rel = os.path.relpath(fp, ROOT)
    content = open(fp, encoding="utf-8").read()

    # JSON-LD validity
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', content, re.S):
        raw = m.group(1)
        try:
            json.loads(raw)
        except Exception as e:
            errors.append(f"{rel}: invalid JSON-LD: {e}")

    # internal links
    for href in re.findall(r'href="(/[^"#]*)"', content):
        if href.startswith("//") or href.startswith("/cdn-cgi"):
            continue
        target = href.split("?")[0]
        if target.endswith("/"):
            candidate = os.path.join(ROOT, target.lstrip("/"), "index.html")
        else:
            candidate = os.path.join(ROOT, target.lstrip("/"))
        if not os.path.exists(candidate):
            errors.append(f"{rel}: broken internal link {href}")

    # footer sites-row present (only for scope pages that have a footer)
    if "<footer" in content and "sites-row" not in content:
        errors.append(f"{rel}: missing sites-row footer")

    # meta description length
    md = re.search(r'<meta name="description" content="([^"]*)"', content)
    if md:
        dlen = len(html.unescape(md.group(1)))
        if dlen > 165:
            warnings.append(f"{rel}: meta description {dlen} chars (>165)")
    elif fp.endswith("index.html"):
        warnings.append(f"{rel}: no meta description")

    # title length (decode HTML entities first, e.g. "&amp;" is 1 real char, not 5)
    t = re.search(r"<title>([^<]*)</title>", content)
    if t:
        title_text = html.unescape(t.group(1))
        tlen = len(title_text)
        if tlen > 65:
            warnings.append(f"{rel}: title {tlen} chars (>65): {title_text}")

    # sitemap presence for guide/content pages (skip labels, which is a tool, not content)
    if rel.startswith("guides/") or rel.startswith("fish/") or rel.startswith("aquascaping/") or rel.startswith("shrimp/") or rel.startswith("san-diego/") or rel == "glossary/index.html" or rel == "index.html":
        url_path = "/" + os.path.dirname(rel) + "/" if os.path.basename(rel) == "index.html" and os.path.dirname(rel) else ("/" if rel == "index.html" else "/" + rel)
        if rel == "index.html":
            url_path = "/"
        if url_path not in sitemap_urls:
            errors.append(f"{rel}: not in sitemap.xml (expected {url_path})")

print(f"\n{len(errors)} errors, {len(warnings)} warnings\n")
for e in errors:
    print("ERROR:", e)
for w in warnings:
    print("WARN:", w)

sys.exit(1 if errors else 0)
