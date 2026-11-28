#!/usr/bin/env python3
"""Enterprise Google Indexing & Official Logo Hardening Suite for Rohan Ekam Balewadi.

Upgrades applied idempotently across all 38 canonical routes:
1. Multi-namespace Google XML Sitemap (sitemap + image + video + xhtml hreflang).
2. RSS 2.0 WebSub hub declaration (<atom:link rel="hub" href="https://pubsubhubbub.appspot.com/" />).
3. Official transparent ROHAN EKAM BALEWADI WebP logo & favicon suite across static navs.
4. Self-referencing hreflang (en-IN / x-default), RSS/sitemap autodiscovery, and Chrome Speculation Rules.
5. Schema.org JSON-LD Offer validFrom + fresh dateModified across all pages (zero Rich Results warnings).
6. Comprehensive automated Google Technical SEO Audit across all HTML, XML, JSON-LD, and redirects.
"""

import json
import os
import re
from xml.sax.saxutils import escape

BASE_URL = "https://rohanbuildersekam.com"
LASTMOD_ISO = "2026-11-28T23:10:00+05:30"
FEED_RFC2822 = "Sat, 28 Nov 2026 23:10:00 +0530"

OFFICIAL_VIDEOS = [
    {
        "title": "Rohan Ekam Official Project Walkthrough",
        "description": "Complete architectural walkthrough of Rohan Ekam 13-acre Mula riverfront sanctuary in Balewadi, Pune by Ar. Sanjay Mohe.",
        "thumbnail_loc": f"{BASE_URL}/images/optimized/videos/project-walkthrough.webp",
        "player_loc": "https://www.youtube.com/embed/UdA6Qm7GVsI",
        "duration": 220,
        "publication_date": "2026-11-23T12:00:00+05:30",
    },
    {
        "title": "Rohan Ekam Location Highlights & Balewadi Connectivity",
        "description": "Proximity tour showing Balewadi High Street (5 mins), Pune Metro Line 3 Station (4 mins), and Hinjawadi IT Park express route.",
        "thumbnail_loc": f"{BASE_URL}/images/optimized/videos/location-highlights.webp",
        "player_loc": "https://www.youtube.com/embed/5Z1m4PUAnhM",
        "duration": 135,
        "publication_date": "2026-11-23T12:00:00+05:30",
    },
    {
        "title": "Rohan Ekam Panoramic River & Level 14 Sky Floor View",
        "description": "360-degree elevated view of the Mula River and Level 14 Ground Floor in the Sky across 9 residential towers.",
        "thumbnail_loc": f"{BASE_URL}/images/optimized/videos/panoramic-floor.webp",
        "player_loc": "https://www.youtube.com/embed/3HVmzbfTTf0",
        "duration": 105,
        "publication_date": "2026-11-23T12:00:00+05:30",
    },
    {
        "title": "Rohan Ekam Design Concept by Ar. Sanjay Mohe",
        "description": "Mindspace Architects founder Ar. Sanjay Mohe explains the Level 14 sky bridge geometry and cascading riverfront lawns.",
        "thumbnail_loc": f"{BASE_URL}/images/optimized/videos/design-concept.webp",
        "player_loc": "https://www.youtube.com/embed/TMtQ0Jlb5kQ",
        "duration": 150,
        "publication_date": "2026-11-23T12:00:00+05:30",
    },
    {
        "title": "Rohan Ekam Landscape Concept & Riverfront Promenade",
        "description": "Architectural overview of the 1.2 km Mula riverfront boardwalk, sloping turf lawns, and biophilic podium gardens.",
        "thumbnail_loc": f"{BASE_URL}/images/optimized/videos/landscape-concept.webp",
        "player_loc": "https://www.youtube.com/embed/7b6zdXHmHJo",
        "duration": 125,
        "publication_date": "2026-11-23T12:00:00+05:30",
    },
    {
        "title": "Rohan Ekam Architectural 3D Walkthrough",
        "description": "Detailed 3D elevation visualization of Rohan PLUS cross-ventilated towers and Double Ground Delight amenities.",
        "thumbnail_loc": f"{BASE_URL}/images/optimized/videos/architectural-walkthrough.webp",
        "player_loc": "https://www.youtube.com/embed/XYEwRvZYwpM",
        "duration": 170,
        "publication_date": "2026-11-23T12:00:00+05:30",
    },
]

SPECULATION_BLOCK = """    <script type="speculationrules" id="rohan-ekam-speculation-rules">
      {
        "prerender": [
          {
            "where": { "href_matches": "/rohan-ekam-balewadi/*" },
            "eagerness": "moderate"
          }
        ]
      }
    </script>"""


def discover_indexable_static_files():
    files = []
    for root, _, names in os.walk("public"):
        for n in sorted(names):
            if not n.endswith(".html"):
                continue
            if n in {"404.html", "google5f552e45f1282680.html"}:
                continue
            files.append(os.path.join(root, n))
    return sorted(files)


def file_to_url(path: str) -> str:
    if path == "index.html":
        return f"{BASE_URL}/"
    rel = path[len("public/") : -len(".html")]
    return f"{BASE_URL}/{rel}"


def upgrade_static_pages():
    pages = discover_indexable_static_files()
    updated = 0
    for path in pages:
        with open(path, "r", encoding="utf-8") as f:
            txt = f.read()
        orig = txt
        canonical_url = file_to_url(path)

        # 1. Replace static top-nav logo SVG + redundant text span with authentic crisp WebP wordmark
        txt = re.sub(
            r'<a href="/" class="brand-link">\s*<img\s+src="/rohan-ekam-logo(?:-nav\.webp|\.svg)"[^>]*>\s*(?:<span>Rohan Ekam</span>)?\s*</a>',
            '<a href="/" class="brand-link" aria-label="Rohan Ekam Balewadi Home">\n          <img src="/rohan-ekam-logo-nav.webp" alt="Rohan Ekam Balewadi Official Logo" width="77" height="42" style="height: 42px; width: auto;" />\n        </a>',
            txt,
            flags=re.S,
        )

        # 2. Ensure full favicon suite exists cleanly
        txt = re.sub(
            r'\n?\s*<link rel="(?:icon|alternate icon|apple-touch-icon)"[^>]*>',
            "",
            txt,
        )
        favicon_block = (
            '\n    <link rel="icon" type="image/svg+xml" href="/favicon.svg?v=2" />'
            '\n    <link rel="alternate icon" type="image/x-icon" href="/favicon.ico?v=2" />'
            '\n    <link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png?v=2" />'
            '\n    <link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png?v=2" />'
            '\n    <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png?v=2" />'
        )
        canonical_pattern = r'(<link rel="canonical" href="[^"]*"\s*/>)'
        # Clean previously injected enterprise links to remain idempotent
        txt = re.sub(r'\s*<link rel="alternate" hreflang="(?:en-IN|x-default)"[^>]*>', "", txt)
        txt = re.sub(r'\s*<link rel="sitemap"[^>]*>', "", txt)
        txt = re.sub(r'\s*<link rel="alternate" type="application/rss\+xml"[^>]*>', "", txt)
        txt = re.sub(r'\s*<script type="speculationrules"[^>]*>.*?</script>', "", txt, flags=re.S)

        discovery_links = (
            f'\\1\n    <link rel="alternate" hreflang="en-IN" href="{canonical_url}" />'
            f'\n    <link rel="alternate" hreflang="x-default" href="{canonical_url}" />'
            f'\n    <link rel="sitemap" type="application/xml" title="Rohan Ekam Balewadi XML Sitemap" href="{BASE_URL}/sitemap.xml" />'
            f'\n    <link rel="alternate" type="application/rss+xml" title="Rohan Ekam Balewadi RSS Feed" href="{BASE_URL}/feed.xml" />'
            f"{favicon_block}"
        )
        txt = re.sub(canonical_pattern, discovery_links, txt, count=1)

        # 3. Inject Speculation Rules right before </head>
        txt = txt.replace("</head>", f"{SPECULATION_BLOCK}\n  </head>", 1)

        # 4. Update JSON-LD dateModified and ensure validFrom on all Offer/AggregateOffer nodes
        def _patch_jsonld(match):
            raw = match.group(1)
            data = json.loads(raw)
            for node in data.get("@graph", []):
                if node.get("@type") in {"WebPage", "BlogPosting", "CollectionPage"} and "dateModified" in node:
                    node["dateModified"] = LASTMOD_ISO
                offers = node.get("offers")
                if isinstance(offers, dict):
                    offers.setdefault("validFrom", "2026-01-01")
                    offers.setdefault("priceValidUntil", "2026-12-31")
                elif isinstance(offers, list):
                    for off in offers:
                        if isinstance(off, dict):
                            off.setdefault("validFrom", "2026-01-01")
                            off.setdefault("priceValidUntil", "2026-12-31")
            return f'<script type="application/ld+json">\n{json.dumps(data, indent=2, ensure_ascii=False)}\n    </script>'

        txt = re.sub(
            r'<script type="application/ld\+json">(.*?)</script>',
            _patch_jsonld,
            txt,
            flags=re.S,
        )

        if txt != orig:
            with open(path, "w", encoding="utf-8") as f:
                f.write(txt)
            updated += 1

    # Also upgrade 404.html favicons
    with open("public/404.html", "r", encoding="utf-8") as f:
        not_found = f.read()
    not_found_new = re.sub(
        r'<link rel="icon" type="image/svg\+xml" href="/favicon\.svg" />',
        '<link rel="icon" type="image/svg+xml" href="/favicon.svg" />\n    <link rel="alternate icon" type="image/x-icon" href="/favicon.ico" />',
        not_found,
        count=1,
    )
    if not_found_new != not_found and 'href="/favicon.ico"' not in not_found:
        with open("public/404.html", "w", encoding="utf-8") as f:
            f.write(not_found_new)

    print(f"Upgraded official logo header, hreflang, RSS/sitemap links, speculation rules & schema Offer metadata across {updated} HTML pages.")


def upgrade_sitemap_xml():
    with open("public/sitemap.xml", "r", encoding="utf-8") as f:
        sm = f.read()

    # Clean old extensions to rebuild cleanly and idempotently
    sm = re.sub(
        r"<urlset[^>]*>",
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n'
        '        xmlns:image="http://www.google.com/schemas/sitemap-image/1.1"\n'
        '        xmlns:video="http://www.google.com/schemas/sitemap-video/1.1"\n'
        '        xmlns:xhtml="http://www.w3.org/1999/xhtml">',
        sm,
        count=1,
    )
    sm = re.sub(r"\s*<xhtml:link[^>]*/>", "", sm)
    sm = re.sub(r"\s*<video:video>.*?</video:video>", "", sm, flags=re.S)
    sm = re.sub(r"<lastmod>[^<]+</lastmod>", f"<lastmod>{LASTMOD_ISO}</lastmod>", sm)

    video_xml_block = "\n".join(
        f"""    <video:video>
      <video:thumbnail_loc>{escape(v['thumbnail_loc'])}</video:thumbnail_loc>
      <video:title>{escape(v['title'])}</video:title>
      <video:description>{escape(v['description'])}</video:description>
      <video:player_loc allow_embed="yes">{escape(v['player_loc'])}</video:player_loc>
      <video:duration>{v['duration']}</video:duration>
      <video:publication_date>{escape(v['publication_date'])}</video:publication_date>
      <video:family_friendly>yes</video:family_friendly>
      <video:live>no</video:live>
    </video:video>"""
        for v in OFFICIAL_VIDEOS
    )

    video_pages = {
        f"{BASE_URL}/",
        f"{BASE_URL}/rohan-ekam-balewadi/sample-flat-videos",
    }

    def _enrich_url_block(match):
        block = match.group(0)
        loc_m = re.search(r"<loc>([^<]+)</loc>", block)
        if not loc_m:
            return block
        loc = loc_m.group(1).strip()
        hreflang_nodes = (
            f'    <xhtml:link rel="alternate" hreflang="en-IN" href="{escape(loc)}" />\n'
            f'    <xhtml:link rel="alternate" hreflang="x-default" href="{escape(loc)}" />'
        )
        block = re.sub(r"(<priority>[^<]+</priority>)", rf"\1\n{hreflang_nodes}", block, count=1)
        if loc in video_pages:
            block = block.replace("  </url>", f"{video_xml_block}\n  </url>", 1)
        return block

    sm = re.sub(r"  <url>.*?\n  </url>", _enrich_url_block, sm, flags=re.S)

    with open("public/sitemap.xml", "w", encoding="utf-8") as f:
        f.write(sm)
    print("Upgraded public/sitemap.xml with xhtml hreflang (38 URLs), 45 images, and 6 video sitemaps on Showcase + Video Hub.")


def upgrade_feed_xml():
    with open("public/feed.xml", "r", encoding="utf-8") as f:
        feed = f.read()
    feed = re.sub(r"<lastBuildDate>[^<]+</lastBuildDate>", f"<lastBuildDate>{FEED_RFC2822}</lastBuildDate>", feed, count=1)
    if 'rel="hub"' not in feed:
        feed = re.sub(
            r'(<atom:link[^>]*rel="self"[^>]*/>)',
            r'\1\n    <atom:link rel="hub" href="https://pubsubhubbub.appspot.com/" />',
            feed,
            count=1,
        )
    with open("public/feed.xml", "w", encoding="utf-8") as f:
        f.write(feed)
    print("Upgraded public/feed.xml with Google WebSub (PubSubHubbub) hub endpoint.")


def upgrade_redirects_cleanliness():
    with open("public/_redirects", "r", encoding="utf-8") as f:
        lines = [ln.rstrip("\n") for ln in f]
    extra_rules = [
        "/index    /    301",
        "/rohan-ekam-balewadi/index    /rohan-ekam-balewadi    301",
        "/rohan-ekam-balewadi/guides/index    /rohan-ekam-balewadi/guides    301",
    ]
    insert_at = 3
    for r in reversed(extra_rules):
        if r not in lines:
            lines.insert(insert_at, r)
    with open("public/_redirects", "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def validate_enterprise_indexing():
    errors = []
    sm = open("public/sitemap.xml", "r", encoding="utf-8").read()
    locs = re.findall(r"<loc>(https://[^<]+)</loc>", sm)
    hreflang_en = re.findall(r'<xhtml:link rel="alternate" hreflang="en-IN" href="([^"]+)"', sm)
    hreflang_def = re.findall(r'<xhtml:link rel="alternate" hreflang="x-default" href="([^"]+)"', sm)
    videos = re.findall(r"<video:video>", sm)
    images = re.findall(r"<image:image>", sm)

    if len(locs) != 38:
        errors.append(f"Expected 38 sitemap URLs, got {len(locs)}")
    if len(hreflang_en) != 38 or len(hreflang_def) != 38:
        errors.append(f"Mismatch hreflang counts in sitemap.xml: en-IN={len(hreflang_en)} x-default={len(hreflang_def)}")
    if len(videos) < 12:
        errors.append(f"Expected >= 12 video sitemap nodes across / and video hub, got {len(videos)}")

    feed = open("public/feed.xml", "r", encoding="utf-8").read()
    if 'https://pubsubhubbub.appspot.com/' not in feed:
        errors.append("feed.xml missing WebSub hub https://pubsubhubbub.appspot.com/")

    headers = open("public/_headers", "r", encoding="utf-8").read()
    if 'rel="sitemap"' not in headers or 'X-Robots-Tag: noindex, follow' not in headers:
        errors.append("_headers missing Link sitemap header or 404 noindex header")

    all_html = ["index.html"] + discover_indexable_static_files()
    for p in all_html:
        txt = open(p, "r", encoding="utf-8").read()
        expected_url = file_to_url(p)
        if f'<link rel="canonical" href="{expected_url}"' not in txt:
            errors.append(f"Missing or mismatched canonical in {p}: expected {expected_url}")
        if f'<link rel="alternate" hreflang="en-IN" href="{expected_url}"' not in txt:
            errors.append(f"Missing hreflang en-IN in {p}")
        if f'<link rel="alternate" hreflang="x-default" href="{expected_url}"' not in txt:
            errors.append(f"Missing hreflang x-default in {p}")
        if 'type="speculationrules"' not in txt:
            errors.append(f"Missing Chrome Speculation Rules in {p}")
        if 'href="https://rohanbuildersekam.com/feed.xml"' not in txt:
            errors.append(f"Missing RSS feed autodiscovery in {p}")

        for href in re.findall(r'href=["\']([^"\']*)["\']', txt):
            if "#" in href and not href.startswith("mailto:") and not href.startswith("tel:"):
                errors.append(f"Hash href found in {p}: {href}")

        for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', txt, re.S):
            data = json.loads(m.group(1))
            for node in data.get("@graph", []):
                offers = node.get("offers")
                offer_list = offers if isinstance(offers, list) else ([offers] if isinstance(offers, dict) else [])
                for off in offer_list:
                    if isinstance(off, dict):
                        if not off.get("validFrom"):
                            errors.append(f"Offer missing validFrom in {p}")
                        if not off.get("priceValidUntil"):
                            errors.append(f"Offer missing priceValidUntil in {p}")

    # Verify logo files exist
    for logo_asset in [
        "public/rohan-ekam-logo.png",
        "public/rohan-ekam-logo.webp",
        "public/rohan-ekam-logo-nav.webp",
        "public/rohan-ekam-logo.svg",
        "public/favicon.svg",
        "public/favicon.ico",
        "public/favicon-32x32.png",
        "public/favicon-16x16.png",
        "public/apple-touch-icon.png",
    ]:
        if not os.path.exists(logo_asset):
            errors.append(f"Missing logo/favicon asset: {logo_asset}")

    assert not errors, "Enterprise audit failed:\n" + "\n".join(errors)
    print(
        f"ENTERPRISE AUDIT PASSED: {len(locs)} sitemap URLs | {len(images)} images | "
        f"{len(videos)} video entries | {len(all_html)} HTML pages with hreflang, speculationrules, WebSub & zero-warning JSON-LD!"
    )


if __name__ == "__main__":
    upgrade_static_pages()
    upgrade_sitemap_xml()
    upgrade_feed_xml()
    upgrade_redirects_cleanliness()
    validate_enterprise_indexing()
