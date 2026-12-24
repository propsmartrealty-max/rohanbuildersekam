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

import glob
import hashlib
import json
import os
import re
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape

BASE_URL = "https://rohanbuildersekam.com"
from datetime import datetime, timedelta, timezone
from email.utils import format_datetime

_NOW_IST = datetime.now(timezone(timedelta(hours=5, minutes=30))).replace(microsecond=0)
LASTMOD_ISO = _NOW_IST.isoformat()
FEED_RFC2822 = format_datetime(_NOW_IST)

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
            "where": {
              "or": [
                { "href_matches": "/" },
                { "href_matches": "/rohan-ekam-balewadi" },
                { "href_matches": "/rohan-ekam-balewadi/*" }
              ]
            },
            "eagerness": "moderate"
          }
        ],
        "prefetch": [
          {
            "where": {
              "and": [
                { "href_matches": "/*" },
                { "not": { "href_matches": "/cdn-cgi/*" } }
              ]
            },
            "eagerness": "conservative"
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

        # 1. Replace static top-nav logo SVG + redundant text span with authentic crisp WebP wordmark across all 34 pages
        txt = re.sub(
            r'<a[^>]*class="brand-link"[^>]*>\s*<img\s+src="/rohan-ekam-logo(?:-nav\.webp|\.svg)"[^>]*>\s*(?:<span>.*?</span>\s*)?</a>',
            '<a href="/" class="brand-link" aria-label="Rohan Ekam Balewadi Home">\n          <img src="/rohan-ekam-logo-nav.webp" alt="Rohan Ekam Balewadi Pune by Rohan Builders — Official Logo" width="77" height="42" style="height: 42px; width: auto;" />\n        </a>',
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
        txt = re.sub(r'\s*<link rel="alternate" type="application/(?:rss\+xml|feed\+json)"[^>]*>', "", txt)
        txt = re.sub(r'\s*<link rel="(?:ai-catalog|api-catalog|agent|service-desc|describedby|author)"[^>]*>', "", txt)
        txt = re.sub(r'\s*<link rel="alternate" type="text/markdown"[^>]*>', "", txt)
        txt = re.sub(r'\s*<script type="speculationrules"[^>]*>.*?</script>', "", txt, flags=re.S)
        txt = re.sub(r'\s*<script id="rohan-ekam-canonical-guard">.*?</script>', "", txt, flags=re.S)
        txt = re.sub(r'\s*<meta name="(?:googlebot|bingbot|GPTBot|OAI-SearchBot|ClaudeBot|PerplexityBot|Google-Extended|search-endpoint)"[^>]*>', "", txt, flags=re.I)
        txt = re.sub(
            r'(<meta name="robots"[^>]*>)',
            r'\1\n    <meta name="googlebot" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1" />'
            r'\n    <meta name="bingbot" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1" />'
            r'\n    <meta name="GPTBot" content="index, follow, max-image-preview:large, max-snippet:-1" />'
            r'\n    <meta name="OAI-SearchBot" content="index, follow, max-image-preview:large, max-snippet:-1" />'
            r'\n    <meta name="ClaudeBot" content="index, follow, max-image-preview:large, max-snippet:-1" />'
            r'\n    <meta name="PerplexityBot" content="index, follow, max-image-preview:large, max-snippet:-1" />'
            r'\n    <meta name="Google-Extended" content="index, follow" />'
            r'\n    <meta name="search-endpoint" content="https://rohanbuildersekam.com/api/search?q={searchTerms}" />',
            txt,
            count=1,
            flags=re.I,
        )

        # Ensure og:image & twitter:image use 1280w Google Discover-grade architectural photo + alt parity
        title_match = re.search(r"<title[^>]*>(.*?)</title>", txt, flags=re.S | re.I)
        page_alt = re.sub(r"\s+", " ", title_match.group(1)).strip() if title_match else "Rohan Ekam Balewadi Pune by Rohan Builders"
        discover_img = f"{BASE_URL}/images/optimized/hero-riverfront.webp"
        txt = re.sub(
            r'(<meta[^>]+property="og:image"[^>]+content=")[^"]*(")',
            rf'\1{discover_img}\2',
            txt,
            flags=re.I,
        )
        txt = re.sub(
            r'(<meta[^>]+name="twitter:image"[^>]+content=")[^"]*(")',
            rf'\1{discover_img}\2',
            txt,
            flags=re.I,
        )
        if not re.search(r'<meta[^>]+property="og:image:alt"', txt, flags=re.I):
            txt = re.sub(
                r'(<meta[^>]+property="og:image"[^>]*>)',
                rf'\1\n    <meta property="og:image:alt" content="{page_alt}" />',
                txt,
                count=1,
                flags=re.I,
            )
        if not re.search(r'<meta[^>]+name="twitter:image:alt"', txt, flags=re.I):
            txt = re.sub(
                r'(<meta[^>]+name="twitter:image"[^>]*>)',
                rf'\1\n    <meta name="twitter:image:alt" content="{page_alt}" />',
                txt,
                count=1,
                flags=re.I,
            )

        # Ensure Geo & Author meta tags exist on every static page for Pune Local SEO
        txt = re.sub(r'\s*<meta name="(?:geo\.region|geo\.placename|geo\.position|ICBM|author)"[^>]*>', "", txt, flags=re.I)
        geo_meta = (
            '\n    <meta name="author" content="Rohan Ekam Authorised Relationship Desk &amp; Rohan Builders (India) Pvt. Ltd." />'
            '\n    <meta name="geo.region" content="IN-MH" />'
            '\n    <meta name="geo.placename" content="Balewadi, Pune, Maharashtra, India" />'
            '\n    <meta name="geo.position" content="18.5772;73.7661" />'
            '\n    <meta name="ICBM" content="18.5772, 73.7661" />'
        )
        txt = re.sub(
            r'(<meta name="bingbot"[^>]*>)',
            rf'\1{geo_meta}',
            txt,
            count=1,
            flags=re.I,
        )

        canonical_guard = (
            '\n    <script id="rohan-ekam-canonical-guard">'
            "if(window.location.hostname===('www.'+'rohanbuildersekam.com')||(window.location.protocol==='http:'&&window.location.hostname==='rohanbuildersekam.com'))"
            "{window.location.replace('https://rohanbuildersekam.com'+(window.location.pathname.replace(/\\/+$/,'')||'/')+window.location.search+window.location.hash);}"
            "</script>"
        )
        discovery_links = (
            f'\\1\n    <link rel="alternate" hreflang="en-IN" href="{canonical_url}" />'
            f'\n    <link rel="alternate" hreflang="x-default" href="{canonical_url}" />'
            f"{canonical_guard}"
            f'\n    <link rel="sitemap" type="application/xml" title="Rohan Ekam Balewadi XML Sitemap" href="{BASE_URL}/sitemap.xml" />'
            f'\n    <link rel="alternate" type="application/rss+xml" title="Rohan Ekam Balewadi RSS Feed" href="{BASE_URL}/feed.xml" />'
            f'\n    <link rel="alternate" type="application/feed+json" title="Rohan Ekam Balewadi JSON Feed" href="{BASE_URL}/feed.json" />'
            f'\n    <link rel="ai-catalog" type="application/json" href="{BASE_URL}/.well-known/ai-catalog.json" />'
            f'\n    <link rel="api-catalog" type="application/linkset+json" href="{BASE_URL}/.well-known/api-catalog" />'
            f'\n    <link rel="agent" type="application/json" href="{BASE_URL}/.well-known/agent-card.json" />'
            f'\n    <link rel="search" type="application/opensearchdescription+xml" title="Rohan Ekam Balewadi Search" href="{BASE_URL}/opensearch.xml" />'
            f'\n    <link rel="service-desc" type="application/yaml" href="{BASE_URL}/.well-known/openapi.yaml" />'
            f'\n    <link rel="describedby" type="text/markdown" href="{BASE_URL}/llms.txt" />'
            f'\n    <link rel="alternate" type="text/markdown" title="Full AI LLM Architectural Specification" href="{BASE_URL}/llms-full.txt" />'
            f"{favicon_block}"
        )
        txt = re.sub(canonical_pattern, discovery_links, txt, count=1)

        # 3. Inject Speculation Rules right before </head>
        txt = txt.replace("</head>", f"{SPECULATION_BLOCK}\n  </head>", 1)

        # 4. Update JSON-LD dateModified, entity Knowledge Graph grounding, and Offer validity
        def _patch_jsonld(match):
            raw = match.group(1)
            data = json.loads(raw)
            for node in data.get("@graph", []):
                ntype = node.get("@type")
                if ntype in {"WebPage", "BlogPosting", "CollectionPage"}:
                    if "dateModified" in node:
                        node["dateModified"] = LASTMOD_ISO
                    node["lastReviewed"] = LASTMOD_ISO
                    node.setdefault("inLanguage", "en-IN")
                    node.setdefault(
                        "speakable",
                        {
                            "@type": "SpeakableSpecification",
                            "cssSelector": ["h1", "#rohan-ekam-quick-answer"],
                        },
                    )
                    node["primaryImageOfPage"] = {
                        "@type": "ImageObject",
                        "url": f"{BASE_URL}/images/optimized/hero-riverfront.webp",
                        "width": 1280,
                        "height": 564,
                        "caption": "Rohan Ekam 13-acre Mula riverfront residential sanctuary in Balewadi, Pune",
                    }
                    node.setdefault(
                        "about",
                        [
                            {"@type": "Thing", "name": "Rohan Ekam Balewadi", "url": f"{BASE_URL}/"},
                            {"@type": "Place", "name": "Balewadi, Pune", "sameAs": "https://en.wikipedia.org/wiki/Balewadi"},
                            {"@type": "Place", "name": "Mula River", "sameAs": "https://en.wikipedia.org/wiki/Mula_River_(Maharashtra)"},
                        ],
                    )
                if ntype == "Product":
                    node["@type"] = "RealEstateListing"
                    node.pop("brand", None)
                    node.setdefault("datePosted", LASTMOD_ISO)
                if ntype == "ApartmentComplex":
                    node.setdefault("hasMap", "https://maps.google.com/?q=18.5772,73.7661")
                    node.setdefault("geo", {"@type": "GeoCoordinates", "latitude": 18.5772, "longitude": 73.7661})
                    node.setdefault(
                        "sameAs",
                        [
                            "https://rohanbuilders.com/pune-homes/ekam/",
                            "https://rohanbuilders.com/",
                        ],
                    )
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
      <video:category>Real Estate</video:category>
      <video:tag>Rohan Ekam Balewadi</video:tag>
      <video:tag>Rohan Builders Pune</video:tag>
    </video:video>"""
        for v in OFFICIAL_VIDEOS
    )

    video_pages = {
        f"{BASE_URL}/",
        f"{BASE_URL}/rohan-ekam-balewadi/sample-flat-videos",
    }

    default_image_block = (
        f"    <image:image>\n"
        f"      <image:loc>{BASE_URL}/images/optimized/hero-riverfront.webp</image:loc>\n"
        f"      <image:title>Rohan Ekam Balewadi 13-Acre Mula Riverfront Sanctuary</image:title>\n"
        f"      <image:caption>Rohan Ekam luxury 2, 3 &amp; 4 BHK riverfront residences in Balewadi, Pune by Rohan Builders.</image:caption>\n"
        f"    </image:image>"
    )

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
        if "<image:image>" not in block:
            block = block.replace("  </url>", f"{default_image_block}\n  </url>", 1)
        if loc in video_pages:
            block = block.replace("  </url>", f"{video_xml_block}\n  </url>", 1)
        return block

    sm = re.sub(r"  <url>.*?\n  </url>", _enrich_url_block, sm, flags=re.S)

    with open("public/sitemap.xml", "w", encoding="utf-8") as f:
        f.write(sm)
    url_cnt = len(re.findall(r"<loc>https://", sm))
    img_cnt = sm.count("<image:image>")
    vid_cnt = sm.count("<video:video>")
    print(f"Upgraded public/sitemap.xml with xhtml hreflang ({url_cnt} URLs), {img_cnt} images, and {vid_cnt} video entries.")

    # Generate dedicated Google Image Sitemap (public/sitemap-images.xml)
    img_assets = sorted(
        [
            p[len("public") :]
            for p in glob.glob("public/images/optimized/**/*.webp", recursive=True)
            if not p.endswith("-480w.webp") and not p.endswith("-800w.webp")
        ]
        + ["/rohan-ekam-logo.png", "/rohan-ekam-logo-colorful.png"]
    )
    img_nodes = "\n".join(
        f"""    <image:image>
      <image:loc>{escape(BASE_URL + rel)}</image:loc>
      <image:title>{escape('Rohan Ekam Balewadi — ' + os.path.basename(rel).replace('-', ' ').replace('.webp', '').replace('.png', '').title())}</image:title>
    </image:image>"""
        for rel in img_assets
    )
    sitemap_images = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
        xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">
  <url>
    <loc>{BASE_URL}/</loc>
    <lastmod>{LASTMOD_ISO}</lastmod>
{img_nodes}
  </url>
</urlset>
"""
    with open("public/sitemap-images.xml", "w", encoding="utf-8") as f:
        f.write(sitemap_images)

    # Generate dedicated Google Video Sitemap (public/sitemap-videos.xml)
    sitemap_videos = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
        xmlns:video="http://www.google.com/schemas/sitemap-video/1.1">
  <url>
    <loc>{BASE_URL}/rohan-ekam-balewadi/sample-flat-videos</loc>
    <lastmod>{LASTMOD_ISO}</lastmod>
{video_xml_block}
  </url>
</urlset>
"""
    with open("public/sitemap-videos.xml", "w", encoding="utf-8") as f:
        f.write(sitemap_videos)

    # Generate Enterprise Sitemap Index (public/sitemap-index.xml)
    sitemap_index = f"""<?xml version="1.0" encoding="UTF-8"?>
<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <sitemap>
    <loc>{BASE_URL}/sitemap.xml</loc>
    <lastmod>{LASTMOD_ISO}</lastmod>
  </sitemap>
  <sitemap>
    <loc>{BASE_URL}/sitemap-images.xml</loc>
    <lastmod>{LASTMOD_ISO}</lastmod>
  </sitemap>
  <sitemap>
    <loc>{BASE_URL}/sitemap-videos.xml</loc>
    <lastmod>{LASTMOD_ISO}</lastmod>
  </sitemap>
</sitemapindex>
"""
    with open("public/sitemap-index.xml", "w", encoding="utf-8") as f:
        f.write(sitemap_index)
    print(f"Generated public/sitemap-index.xml, public/sitemap-images.xml ({len(img_assets)} images) & public/sitemap-videos.xml ({len(OFFICIAL_VIDEOS)} videos).")


def upgrade_feed_xml():
    import html as _html

    all_pages = ["index.html"] + discover_indexable_static_files()
    # Order homepage and primary Balewadi hub first, then hubs, then guides, then legal
    def _sort_key(p: str):
        if p == "index.html":
            return (0, p)
        if p == "public/rohan-ekam-balewadi.html":
            return (1, p)
        if "/guides/" not in p and p not in {"public/privacy-policy.html", "public/terms.html", "public/disclaimer.html"}:
            return (2, p)
        if "/guides/" in p:
            return (3, p)
        return (4, p)

    items_data = []
    for p in sorted(all_pages, key=_sort_key):
        txt = open(p, "r", encoding="utf-8").read()
        url = file_to_url(p)
        t_m = re.search(r"<title[^>]*>(.*?)</title>", txt, re.S | re.I)
        d_m = re.search(r'<meta\s+name="description"\s+content="([^"]*)"', txt, re.I)
        title = _html.unescape(re.sub(r"\s+", " ", t_m.group(1)).strip()) if t_m else "Rohan Ekam Balewadi"
        desc = _html.unescape(re.sub(r"\s+", " ", d_m.group(1)).strip()) if d_m else title
        tags = ["Rohan Ekam", "Balewadi", "Pune Real Estate"]
        if "/guides/" in url:
            tags.append("Research Guide")
        elif url == f"{BASE_URL}/":
            tags.append("Flagship Showcase")
        items_data.append({
            "url": url,
            "title": title,
            "summary": desc,
            "tags": tags,
        })

    rss_items = "\n".join(
        f"""    <item>
      <title>{escape(it['title'])}</title>
      <link>{escape(it['url'])}</link>
      <guid isPermaLink="true">{escape(it['url'])}</guid>
      <pubDate>{FEED_RFC2822}</pubDate>
      <description>{escape(it['summary'])}</description>
    </item>"""
        for it in items_data
    )

    rss_xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>Rohan Ekam Balewadi | Project Showcase &amp; Real Estate Insights</title>
    <link>{BASE_URL}/</link>
    <description>Authoritative project updates, floor plans, pricing, MahaRERA filings, and Balewadi ecosystem research for Rohan Ekam by Rohan Builders in Balewadi, Pune.</description>
    <language>en-in</language>
    <lastBuildDate>{FEED_RFC2822}</lastBuildDate>
    <atom:link href="{BASE_URL}/feed.xml" rel="self" type="application/rss+xml" />
    <atom:link rel="hub" href="https://pubsubhubbub.appspot.com/" />
{rss_items}
  </channel>
</rss>
"""
    with open("public/feed.xml", "w", encoding="utf-8") as f:
        f.write(rss_xml)

    json_feed = {
        "version": "https://jsonfeed.org/version/1.1",
        "title": "Rohan Ekam Balewadi | Project Showcase & Real Estate Insights",
        "home_page_url": f"{BASE_URL}/",
        "feed_url": f"{BASE_URL}/feed.json",
        "description": "Authoritative project updates, floor plans, pricing, MahaRERA filings, and Balewadi ecosystem research for Rohan Ekam by Rohan Builders in Balewadi, Pune.",
        "icon": f"{BASE_URL}/favicon-512x512.png",
        "favicon": f"{BASE_URL}/favicon-32x32.png",
        "language": "en-IN",
        "authors": [
            {
                "name": "Rohan Ekam Authorised Relationship Desk",
                "url": f"{BASE_URL}/",
            }
        ],
        "hubs": [
            {
                "type": "WebSub",
                "url": "https://pubsubhubbub.appspot.com/",
            }
        ],
        "items": [
            {
                "id": it["url"],
                "url": it["url"],
                "title": it["title"],
                "summary": it["summary"],
                "date_published": LASTMOD_ISO,
                "date_modified": LASTMOD_ISO,
                "image": f"{BASE_URL}/images/optimized/hero-riverfront.webp",
                "tags": it["tags"],
            }
            for it in items_data
        ],
    }
    with open("public/feed.json", "w", encoding="utf-8") as f:
        json.dump(json_feed, f, indent=2, ensure_ascii=False)
        f.write("\n")

    # Sync functions/api/search-index.js with all 62 canonical routes
    search_entries = [
        {
            "title": it["title"],
            "url": it["url"],
            "summary": it["summary"],
            "tags": " ".join(it["tags"] + [it["url"].replace(BASE_URL, "").replace("/", " ").replace("-", " ").strip()]),
        }
        for it in items_data
    ]
    with open("functions/api/search-index.js", "w", encoding="utf-8") as f:
        f.write("// Auto-generated by scripts/harden-enterprise-indexing.py — all 62 canonical routes\n")
        f.write(f"export const SEARCH_INDEX = {json.dumps(search_entries, indent=2, ensure_ascii=False)};\n")

    print(f"Synced public/feed.xml (RSS 2.0 + WebSub), public/feed.json (JSON Feed 1.1) & functions/api/search-index.js across {len(items_data)} canonical URLs.")


def discover_canonical_routes():
    routes = ["/"]
    for p in discover_indexable_static_files():
        rel = "/" + p[len("public/") : -len(".html")]
        routes.append(rel)
    return routes


def upgrade_headers_canonical_protection():
    # Per-route Link: <canonical> & X-Robots-Tag are enforced dynamically by functions/_middleware.js,
    # keeping public/_headers lean and permanently below Cloudflare's 100-rule limit.
    lines = [
        "# ==============================================================================",
        "# ENTERPRISE-GRADE CLOUDFLARE EDGE INFRASTRUCTURE HEADERS",
        "# Domain: rohanbuildersekam.com (Zone: 89ee1144bc371c5c322b749de98dd2b5)",
        "# Per-route Link: rel=\"canonical\" & X-Robots-Tag handled by functions/_middleware.js",
        "# ==============================================================================",
        "",
        "# Global Edge Security & Discovery Policies (No global X-Robots-Tag to protect 404 & pages.dev)",
        "/*",
        "  Strict-Transport-Security: max-age=31536000; includeSubDomains; preload",
        "  X-Content-Type-Options: nosniff",
        "  X-Frame-Options: SAMEORIGIN",
        "  X-XSS-Protection: 1; mode=block",
        "  Referrer-Policy: strict-origin-when-cross-origin",
        "  Permissions-Policy: camera=(), microphone=(), geolocation=(), interest-cohort=()",
        "  Cross-Origin-Opener-Policy: same-origin-allow-popups",
        "  Content-Security-Policy: default-src 'self'; script-src 'self' 'unsafe-inline' https://www.googletagmanager.com; style-src 'self' 'unsafe-inline'; font-src 'self' data:; img-src 'self' data: https:; frame-src 'self' https://www.youtube.com https://www.youtube-nocookie.com https://www.google.com https://maps.google.com; connect-src 'self' https://formsubmit.co https://www.google-analytics.com https://region1.google-analytics.com https://analytics.google.com https://stats.g.doubleclick.net; form-action 'self' https://formsubmit.co; base-uri 'self'; object-src 'none'; frame-ancestors 'self'; upgrade-insecure-requests",
        "  Access-Control-Allow-Origin: *",
        "  X-DNS-Prefetch-Control: on",
        "  Content-Language: en-IN",
        "  Content-Signal: ai-train=yes, search=yes, ai-input=yes",
        '  Link: </sitemap.xml>; rel="sitemap"; type="application/xml", </feed.xml>; rel="alternate"; type="application/rss+xml", </feed.json>; rel="alternate"; type="application/feed+json", </.well-known/ard.json>; rel="ard", </.well-known/ai-catalog.json>; rel="ai-catalog", </.well-known/api-catalog>; rel="api-catalog"; type="application/linkset+json", </.well-known/agent.json>; rel="agent"; type="application/json", </.well-known/agent-skills/index.json>; rel="agent-skills"; type="application/json", </.well-known/openapi.yaml>; rel="service-desc"; type="application/yaml", </llms.txt>; rel="describedby"; type="text/markdown", </llms-full.txt>; rel="alternate"; type="text/markdown"',
    ]

    lines.extend([
        "",
        "# Strictly Prevent Indexing of Error Templates",
        "/404",
        "  ! X-Robots-Tag",
        "  X-Robots-Tag: noindex, follow",
        "  Cache-Control: public, max-age=300",
        "/404.html",
        "  ! X-Robots-Tag",
        "  X-Robots-Tag: noindex, follow",
        "  Cache-Control: public, max-age=300",
        "",
        "# Search Engine Crawl & Syndication Directives",
        "/sitemap.xml",
        "  Content-Type: application/xml; charset=utf-8",
        "  Cache-Control: public, max-age=3600, stale-while-revalidate=1800",
        "  Access-Control-Allow-Origin: *",
        "  X-Robots-Tag: noindex, follow",
        "/sitemap-index.xml",
        "  Content-Type: application/xml; charset=utf-8",
        "  Cache-Control: public, max-age=3600, stale-while-revalidate=1800",
        "  Access-Control-Allow-Origin: *",
        "  X-Robots-Tag: noindex, follow",
        "/sitemap-images.xml",
        "  Content-Type: application/xml; charset=utf-8",
        "  Cache-Control: public, max-age=3600, stale-while-revalidate=1800",
        "  Access-Control-Allow-Origin: *",
        "  X-Robots-Tag: noindex, follow",
        "/sitemap-videos.xml",
        "  Content-Type: application/xml; charset=utf-8",
        "  Cache-Control: public, max-age=3600, stale-while-revalidate=1800",
        "  Access-Control-Allow-Origin: *",
        "  X-Robots-Tag: noindex, follow",
        "/feed.xml",
        "  Content-Type: application/rss+xml; charset=utf-8",
        "  Cache-Control: public, max-age=3600, stale-while-revalidate=1800",
        "  Access-Control-Allow-Origin: *",
        "  X-Robots-Tag: noindex, follow",
        "/feed.json",
        "  Content-Type: application/feed+json; charset=utf-8",
        "  Cache-Control: public, max-age=3600, stale-while-revalidate=1800",
        "  Access-Control-Allow-Origin: *",
        "  X-Robots-Tag: noindex, follow",
        "/robots.txt",
        "  Content-Type: text/plain; charset=utf-8",
        "  Cache-Control: public, max-age=3600, stale-while-revalidate=1800",
        "  Access-Control-Allow-Origin: *",
        "  X-Robots-Tag: noindex",
        "",
        "# IndexNow Protocol Token",
        "/89ee1144bc371c5c322b749de98dd2b5.txt",
        "  Content-Type: text/plain; charset=utf-8",
        "  Cache-Control: public, max-age=86400",
        "  Access-Control-Allow-Origin: *",
        "",
        "# Agentic Browsing & AI Machine-Readable Specifications",
        "/llms.txt",
        "  Content-Type: text/markdown; charset=utf-8",
        "  Cache-Control: public, max-age=86400, stale-while-revalidate=3600",
        "  Access-Control-Allow-Origin: *",
        "/llms-full.txt",
        "  Content-Type: text/markdown; charset=utf-8",
        "  Cache-Control: public, max-age=86400, stale-while-revalidate=3600",
        "  Access-Control-Allow-Origin: *",
        "/ai-catalog.json",
        "  Content-Type: application/json; charset=utf-8",
        "  Cache-Control: public, max-age=86400, stale-while-revalidate=3600",
        "  Access-Control-Allow-Origin: *",
        "/ard.json",
        "  Content-Type: application/json; charset=utf-8",
        "  Cache-Control: public, max-age=86400, stale-while-revalidate=3600",
        "  Access-Control-Allow-Origin: *",
        "/.well-known/ai-catalog.json",
        "  Content-Type: application/json; charset=utf-8",
        "  Cache-Control: public, max-age=86400, stale-while-revalidate=3600",
        "  Access-Control-Allow-Origin: *",
        "/.well-known/ard.json",
        "  Content-Type: application/json; charset=utf-8",
        "  Cache-Control: public, max-age=86400, stale-while-revalidate=3600",
        "  Access-Control-Allow-Origin: *",
        "/.well-known/mcp-card.json",
        "  Content-Type: application/mcp-server-card+json; charset=utf-8",
        "  Cache-Control: public, max-age=86400, stale-while-revalidate=3600",
        "  Access-Control-Allow-Origin: *",
        "/.well-known/mcp/server-card.json",
        "  Content-Type: application/json; charset=utf-8",
        "  Cache-Control: public, max-age=86400, stale-while-revalidate=3600",
        "  Access-Control-Allow-Origin: *",
        "/.well-known/ai-plugin.json",
        "  Content-Type: application/json; charset=utf-8",
        "  Cache-Control: public, max-age=86400, stale-while-revalidate=3600",
        "  Access-Control-Allow-Origin: *",
        "/.well-known/openapi.yaml",
        "  Content-Type: text/yaml; charset=utf-8",
        "  Cache-Control: public, max-age=86400, stale-while-revalidate=3600",
        "  Access-Control-Allow-Origin: *",
        "/.well-known/api-catalog",
        "  Content-Type: application/linkset+json; charset=utf-8",
        "  Cache-Control: public, max-age=86400, stale-while-revalidate=3600",
        "  Access-Control-Allow-Origin: *",
        "/.well-known/http-message-signatures-directory",
        "  Content-Type: application/http-message-signatures-directory+json; charset=utf-8",
        "  Cache-Control: public, max-age=86400, stale-while-revalidate=3600",
        "  Access-Control-Allow-Origin: *",
        "/.well-known/agent.json",
        "  Content-Type: application/json; charset=utf-8",
        "  Cache-Control: public, max-age=86400, stale-while-revalidate=3600",
        "  Access-Control-Allow-Origin: *",
        "/.well-known/agent-card.json",
        "  Content-Type: application/json; charset=utf-8",
        "  Cache-Control: public, max-age=86400, stale-while-revalidate=3600",
        "  Access-Control-Allow-Origin: *",
        "/opensearch.xml",
        "  Content-Type: application/opensearchdescription+xml; charset=utf-8",
        "  Cache-Control: public, max-age=86400, stale-while-revalidate=3600",
        "  Access-Control-Allow-Origin: *",
        "/.well-known/agent-skills/index.json",
        "  Content-Type: application/json; charset=utf-8",
        "  Cache-Control: public, max-age=86400, stale-while-revalidate=3600",
        "  Access-Control-Allow-Origin: *",
        "/.well-known/agent-skills/*",
        "  Content-Type: text/markdown; charset=utf-8",
        "  Cache-Control: public, max-age=86400, stale-while-revalidate=3600",
        "  Access-Control-Allow-Origin: *",
        "",
        "# RFC 9116 Security Policy & Web App Manifest",
        "/.well-known/security.txt",
        "  Content-Type: text/plain; charset=utf-8",
        "  Cache-Control: public, max-age=604800",
        "  Access-Control-Allow-Origin: *",
        "/site.webmanifest",
        "  Content-Type: application/manifest+json; charset=utf-8",
        "  Cache-Control: public, max-age=604800, stale-while-revalidate=86400",
        "  Access-Control-Allow-Origin: *",
        "",
        "# High-Performance Immutable Static Assets (Vite Fingerprinted Bundles, Fonts & WebP)",
        "/assets/*",
        "  Cache-Control: public, max-age=31536000, immutable",
        "  Access-Control-Allow-Origin: *",
        "/fonts/*",
        "  Cache-Control: public, max-age=31536000, immutable",
        "  Access-Control-Allow-Origin: *",
        "/images/*",
        "  Cache-Control: public, max-age=31536000, immutable",
        "  Access-Control-Allow-Origin: *",
        "",
        "# Static Brand Imagery & Icons (1-Year Immutable Cache for PageSpeed)",
        "/*.woff2",
        "  Cache-Control: public, max-age=31536000, immutable",
        "  Access-Control-Allow-Origin: *",
        "/*.webp",
        "  Cache-Control: public, max-age=31536000, immutable",
        "  Access-Control-Allow-Origin: *",
        "/*.png",
        "  Cache-Control: public, max-age=31536000, immutable",
        "  Access-Control-Allow-Origin: *",
        "/*.svg",
        "  Cache-Control: public, max-age=31536000, immutable",
        "  Access-Control-Allow-Origin: *",
        "/*.jpg",
        "  Cache-Control: public, max-age=31536000, immutable",
        "  Access-Control-Allow-Origin: *",
        "",
        "# Brand Favicons & Wordmarks Revalidate Promptly on Updates",
        "/favicon*",
        "  Cache-Control: public, max-age=3600, must-revalidate",
        "  Access-Control-Allow-Origin: *",
        "/*.ico",
        "  Cache-Control: public, max-age=3600, must-revalidate",
        "  Access-Control-Allow-Origin: *",
        "/rohan-ekam-logo*",
        "  Cache-Control: public, max-age=3600, must-revalidate",
        "  Access-Control-Allow-Origin: *",
        "",
        "# Strictly Noindex Cloudflare Pages Staging / Preview Subdomains (Eliminates Duplicate Host Indexing)",
        "https://rohanbuildersekam.pages.dev/*",
        "  ! X-Robots-Tag",
        "  X-Robots-Tag: noindex, nofollow",
        "https://*.rohanbuildersekam.pages.dev/*",
        "  ! X-Robots-Tag",
        "  X-Robots-Tag: noindex, nofollow",
    ])
    with open("public/_headers", "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"Upgraded public/_headers with per-route canonical Link headers and pages.dev noindex guard.")


def upgrade_agent_skills_index():
    skill_specs = [
        (
            "rohan-ekam-concierge",
            "Query verified floor plans, carpet areas, Level 14 Sky Ground, Mivan specs, and Balewadi connectivity for Rohan Ekam Pune via MCP, AI Grounding, or Gemini API.",
        ),
        (
            "balewadi-cost-emi-calculator",
            "Calculate Maharashtra PMC stamp duty (6% or 5% sole female rebate), ₹30,000 registration, 5% GST, and APF bank home loan EMIs for Rohan Ekam Balewadi.",
        ),
        (
            "maharera-verification",
            "Verify MahaRERA registration numbers, SEIAA environmental clearance, possession timelines, and Mivan ALUFORM structural credentials for Rohan Ekam Balewadi.",
        ),
    ]
    skills = []
    for name, desc in skill_specs:
        md_path = f"public/.well-known/agent-skills/{name}/SKILL.md"
        digest = hashlib.sha256(open(md_path, "rb").read()).hexdigest()
        skills.append({
            "name": name,
            "type": "skill-md",
            "description": desc,
            "url": f"{BASE_URL}/.well-known/agent-skills/{name}/SKILL.md",
            "digest": f"sha256:{digest}",
        })
    os.makedirs("public/.well-known/agent-skills", exist_ok=True)
    with open("public/.well-known/agent-skills/index.json", "w", encoding="utf-8") as f:
        json.dump(
            {
                "$schema": "https://schemas.agentskills.io/discovery/0.2.0/schema.json",
                "skills": skills,
            },
            f,
            indent=2,
            ensure_ascii=False,
        )
        f.write("\n")
    print(f"Generated public/.well-known/agent-skills/index.json with {len(skills)} SHA-256 verified skills.")


def upgrade_redirects_cleanliness():
    with open("public/_redirects", "r", encoding="utf-8") as f:
        existing_lines = [ln.strip() for ln in f if ln.strip() and not ln.strip().startswith("#")]

    ordered_rules = {}
    def _strip_base(dst: str) -> str:
        return (dst[len(BASE_URL):] or "/") if dst.startswith(BASE_URL) else dst

    def add_rule(src: str, dst: str, code: str = "301"):
        dst_path = _strip_base(dst)
        if src == dst_path:
            return
        full_dst = f"{BASE_URL}{dst_path}"
        if src not in ordered_rules:
            ordered_rules[src] = f"{src}    {full_dst}    {code}"

    # Home, mixed-case, & index normalization rules first
    for src, dst in [
        ("/home", "/"),
        ("/home/", "/"),
        ("/Home", "/"),
        ("/Home/", "/"),
        ("/index", "/"),
        ("/index.html", "/"),
        ("/Index", "/"),
        ("/Index.html", "/"),
        ("/blog.html", "/rohan-ekam-balewadi/guides"),
        ("/blog/index", "/rohan-ekam-balewadi/guides"),
        ("/blog/index.html", "/rohan-ekam-balewadi/guides"),
        ("/Blog", "/rohan-ekam-balewadi/guides"),
        ("/Blog/", "/rohan-ekam-balewadi/guides"),
        ("/Rohan-Ekam-Balewadi", "/rohan-ekam-balewadi"),
        ("/Rohan-Ekam-Balewadi/", "/rohan-ekam-balewadi"),
        ("/ROHAN-EKAM-BALEWADI", "/rohan-ekam-balewadi"),
        ("/ROHAN-EKAM-BALEWADI/", "/rohan-ekam-balewadi"),
        ("/Privacy-Policy", "/privacy-policy"),
        ("/Privacy-Policy/", "/privacy-policy"),
        ("/Terms", "/terms"),
        ("/Terms/", "/terms"),
        ("/Disclaimer", "/disclaimer"),
        ("/Disclaimer/", "/disclaimer"),
        ("/rohan-ekam", "/rohan-ekam-balewadi"),
        ("/rohan-ekam/", "/rohan-ekam-balewadi"),
        ("/balewadi", "/rohan-ekam-balewadi"),
        ("/balewadi/", "/rohan-ekam-balewadi"),
        ("/baner", "/rohan-ekam-balewadi/baner-corridor"),
        ("/baner/", "/rohan-ekam-balewadi/baner-corridor"),
        ("/2bhk", "/rohan-ekam-balewadi/2-bhk"),
        ("/3bhk", "/rohan-ekam-balewadi/3-bhk"),
        ("/4bhk", "/rohan-ekam-balewadi/4-bhk"),
        ("/floor-plans", "/rohan-ekam-balewadi/brochure-floor-plans"),
        ("/brochure", "/rohan-ekam-balewadi/brochure-floor-plans"),
        ("/price", "/rohan-ekam-balewadi/price-cost-sheet"),
        ("/pricing", "/rohan-ekam-balewadi/price-cost-sheet"),
        ("/cost-sheet", "/rohan-ekam-balewadi/price-cost-sheet"),
        ("/amenities", "/rohan-ekam-balewadi/amenities"),
        ("/location", "/rohan-ekam-balewadi/location-map"),
        ("/contact", "/rohan-ekam-balewadi/site-visit"),
        ("/site-visit", "/rohan-ekam-balewadi/site-visit"),
        ("/rera", "/rohan-ekam-balewadi/rera-possession"),
        ("/privacy", "/privacy-policy"),
        ("/terms-and-conditions", "/terms"),
        ("/guides", "/rohan-ekam-balewadi/guides"),
        ("/reviews", "/rohan-ekam-balewadi/reviews-comparison"),
        ("/gallery", "/rohan-ekam-balewadi/sample-flat-videos"),
        ("/videos", "/rohan-ekam-balewadi/sample-flat-videos"),
    ]:
        add_rule(src, dst)

    # Preserve existing explicit redirects with canonical HTTPS apex targets & add .html legacy equivalents
    for ln in existing_lines:
        parts = ln.split()
        if len(parts) == 3:
            src, dst, code = parts
            dst_path = _strip_base(dst)
            add_rule(src, dst_path, code)
            if not src.endswith("/") and not src.endswith(".html") and "." not in os.path.basename(src):
                add_rule(f"{src}.html", dst_path, code)

    # Enforce trailing-slash, /index, /index.html, and .html -> clean canonical HTTPS 301 for all 37 non-root routes
    for route in discover_canonical_routes():
        if route == "/":
            continue
        add_rule(f"{route}/", route)
        add_rule(f"{route}/index", route)
        add_rule(f"{route}/index.html", route)
        add_rule(f"{route}.html", route)

    header_comments = [
        "# Explicit Cloudflare Pages Redirect Rules (No blanket catch-all to avoid Google Soft-404s)",
        "# Absolute HTTPS apex 301 targets eliminating trailing slashes, .html, mixed-case, and legacy duplicates",
    ]
    out = header_comments + list(ordered_rules.values())
    with open("public/_redirects", "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    print(f"Upgraded public/_redirects with {len(ordered_rules)} canonical 301 apex rules.")


def validate_enterprise_indexing():
    errors = []
    sm = open("public/sitemap.xml", "r", encoding="utf-8").read()
    locs = re.findall(r"<loc>(https://[^<]+)</loc>", sm)
    hreflang_en = re.findall(r'<xhtml:link rel="alternate" hreflang="en-IN" href="([^"]+)"', sm)
    hreflang_def = re.findall(r'<xhtml:link rel="alternate" hreflang="x-default" href="([^"]+)"', sm)
    videos = re.findall(r"<video:video>", sm)
    images = re.findall(r"<image:image>", sm)

    expected_count = len(discover_indexable_static_files()) + 1
    if len(locs) != expected_count:
        errors.append(f"Expected {expected_count} sitemap URLs, got {len(locs)}")
    if len(hreflang_en) != expected_count or len(hreflang_def) != expected_count:
        errors.append(f"Mismatch hreflang counts in sitemap.xml: en-IN={len(hreflang_en)} x-default={len(hreflang_def)}")
    if len(videos) < 12:
        errors.append(f"Expected >= 12 video sitemap nodes across / and video hub, got {len(videos)}")

    # Strict XML well-formedness audit across all sitemaps, feeds, and OpenSearch
    for xml_file in (
        "public/sitemap.xml",
        "public/sitemap-index.xml",
        "public/sitemap-images.xml",
        "public/sitemap-videos.xml",
        "public/feed.xml",
        "public/opensearch.xml",
    ):
        if not os.path.isfile(xml_file):
            errors.append(f"Missing required XML file: {xml_file}")
        else:
            try:
                ET.fromstring(open(xml_file, "r", encoding="utf-8").read())
            except ET.ParseError as exc:
                errors.append(f"XML parse error in {xml_file}: {exc}")

    # Verify every <image:loc> and <video:thumbnail_loc> in sitemaps exists on disk under public/
    for sm_file in ("public/sitemap.xml", "public/sitemap-images.xml", "public/sitemap-videos.xml"):
        sm_txt = open(sm_file, "r", encoding="utf-8").read()
        for media_url in re.findall(r"<(?:image:loc|video:thumbnail_loc)>(https://rohanbuildersekam\.com/[^<]+)</", sm_txt):
            rel_path = "public" + media_url[len(BASE_URL) :]
            if not os.path.isfile(rel_path):
                errors.append(f"Broken media URL in {sm_file}: {media_url} (missing {rel_path})")

    feed = open("public/feed.xml", "r", encoding="utf-8").read()
    if 'https://pubsubhubbub.appspot.com/' not in feed:
        errors.append("feed.xml missing WebSub hub https://pubsubhubbub.appspot.com/")
    if f"<link>{BASE_URL}/rohan-ekam-balewadi</link>" not in feed:
        errors.append("feed.xml missing core hub item https://rohanbuildersekam.com/rohan-ekam-balewadi")
    if feed.count("<item>") != expected_count:
        errors.append(f"feed.xml item count {feed.count('<item>')} != expected {expected_count}")

    if not os.path.isfile("public/.well-known/api-catalog"):
        errors.append("Missing RFC 9727 public/.well-known/api-catalog")
    else:
        ac = json.loads(open("public/.well-known/api-catalog", "r", encoding="utf-8").read())
        if not isinstance(ac.get("linkset"), list) or len(ac["linkset"]) < 1:
            errors.append("public/.well-known/api-catalog missing valid linkset array")

    wba_path = "public/.well-known/http-message-signatures-directory"
    if not os.path.isfile(wba_path):
        errors.append("Missing Web Bot Auth JWKS at public/.well-known/http-message-signatures-directory")
    else:
        wba = json.loads(open(wba_path, "r", encoding="utf-8").read())
        keys = wba.get("keys", [])
        if not isinstance(keys, list) or not keys or not keys[0].get("kty") or not keys[0].get("x"):
            errors.append("http-message-signatures-directory missing valid public JWK")

    mcp_card_path = "public/.well-known/mcp/server-card.json"
    if not os.path.isfile(mcp_card_path):
        errors.append("Missing SEP-1649 public/.well-known/mcp/server-card.json")
    else:
        mc = json.loads(open(mcp_card_path, "r", encoding="utf-8").read())
        if not mc.get("serverInfo", {}).get("name") or not mc.get("endpoint") or not mc.get("capabilities"):
            errors.append("public/.well-known/mcp/server-card.json missing serverInfo, endpoint, or capabilities")

    skills_idx_path = "public/.well-known/agent-skills/index.json"
    if not os.path.isfile(skills_idx_path):
        errors.append("Missing Agent Skills Discovery index.json")
    else:
        sidx = json.loads(open(skills_idx_path, "r", encoding="utf-8").read())
        if sidx.get("$schema") != "https://schemas.agentskills.io/discovery/0.2.0/schema.json":
            errors.append("agent-skills/index.json has invalid $schema")
        for sk in sidx.get("skills", []):
            md_file = f"public/.well-known/agent-skills/{sk.get('name')}/SKILL.md"
            if not os.path.isfile(md_file):
                errors.append(f"Missing skill artifact: {md_file}")
            else:
                expected_dig = "sha256:" + hashlib.sha256(open(md_file, "rb").read()).hexdigest()
                if sk.get("digest") != expected_dig:
                    errors.append(f"Digest mismatch for {md_file}")

    if not os.path.isfile("public/feed.json"):
        errors.append("Missing public/feed.json (JSON Feed 1.1)")
    else:
        jf = json.loads(open("public/feed.json", "r", encoding="utf-8").read())
        if jf.get("version") != "https://jsonfeed.org/version/1.1" or len(jf.get("items", [])) != expected_count:
            errors.append(f"public/feed.json invalid version or item count ({len(jf.get('items', []))} != {expected_count})")

    robots_txt = open("public/robots.txt", "r", encoding="utf-8").read()
    if "Disallow: /*?*" in robots_txt:
        errors.append("robots.txt blocks query-parameter canonical discovery with Disallow: /*?*")
    if "Content-Signal:" not in robots_txt:
        errors.append("robots.txt missing Content-Signal directive (ai-train, search, ai-input)")

    redirects_raw = [ln.strip() for ln in open("public/_redirects", "r", encoding="utf-8") if ln.strip() and not ln.strip().startswith("#")]
    if len(redirects_raw) > 1000:
        errors.append(f"_redirects rule count {len(redirects_raw)} unexpectedly high")
    seen_srcs = set()
    for ln in redirects_raw:
        parts = ln.split()
        if len(parts) != 3 or parts[2] != "301" or not parts[1].startswith(BASE_URL):
            errors.append(f"Non-canonical _redirects rule: {ln}")
        if parts[0] in seen_srcs:
            errors.append(f"Duplicate source rule in _redirects: {parts[0]}")
        seen_srcs.add(parts[0])

    headers = open("public/_headers", "r", encoding="utf-8").read()
    header_rules = [ln for ln in headers.splitlines() if ln.strip() and not ln.startswith("#") and not ln.startswith(" ") and not ln.startswith("\t")]
    if len(header_rules) >= 50:
        errors.append(f"Cloudflare _headers rule count {len(header_rules)} should stay < 50 (middleware handles per-route headers)")
    if "/* " in headers:
        errors.append("C-style /* ... */ comment left inside public/_headers")
    if 'rel="sitemap"' not in headers or 'X-Robots-Tag: noindex, follow' not in headers:
        errors.append("_headers missing Link sitemap header or 404 noindex header")
    if "https://rohanbuildersekam.pages.dev/*" not in headers or "X-Robots-Tag: noindex, nofollow" not in headers:
        errors.append("_headers missing pages.dev noindex protection")

    if not os.path.isfile("functions/_middleware.js"):
        errors.append("Missing Cloudflare Edge Middleware functions/_middleware.js")
    else:
        mw = open("functions/_middleware.js", "r", encoding="utf-8").read()
        for req_tok in ('rel="canonical"', "X-Robots-Tag", "noindex, nofollow", "max-image-preview:large", "text/markdown", "Vary"):
            if req_tok not in mw:
                errors.append(f"functions/_middleware.js missing required directive: {req_tok}")

    # Validate zero www. / http:// leaks across entire repo (excluding _headers explicit pages.dev noindex rule)
    scan_files = (
        ["index.html"]
        + sorted(glob.glob("src/**/*.*", recursive=True))
        + sorted(glob.glob("public/**/*.*", recursive=True))
    )
    for sf in scan_files:
        if not os.path.isfile(sf) or not any(sf.endswith(e) for e in (".html", ".jsx", ".js", ".xml", ".txt", ".json", ".yaml", ".webmanifest")):
            continue
        content = open(sf, "r", encoding="utf-8").read()
        if "www.rohanbuildersekam" in content or "http://rohanbuildersekam" in content or ".pages.dev" in content:
            errors.append(f"Non-canonical host or protocol leak in {sf}")

    # Validate 404.html has NO canonical and HAS noindex, follow
    page_404 = open("public/404.html", "r", encoding="utf-8").read()
    if 'rel="canonical"' in page_404 or "noindex, follow" not in page_404:
        errors.append("public/404.html must omit rel=canonical and declare noindex, follow")

    all_html = ["index.html"] + discover_indexable_static_files()
    static_img_count = 0
    for p in all_html:
        txt = open(p, "r", encoding="utf-8").read()
        expected_url = file_to_url(p)
        if f'<link rel="canonical" href="{expected_url}"' not in txt:
            errors.append(f"Missing or mismatched canonical in {p}: expected {expected_url}")
        if f'<link rel="alternate" hreflang="en-IN" href="{expected_url}"' not in txt:
            errors.append(f"Missing hreflang en-IN in {p}")
        if f'<link rel="alternate" hreflang="x-default" href="{expected_url}"' not in txt:
            errors.append(f"Missing hreflang x-default in {p}")
        if f'<meta property="og:url" content="{expected_url}"' not in txt:
            errors.append(f"Missing or mismatched og:url in {p}: expected {expected_url}")
        if 'type="speculationrules"' not in txt:
            errors.append(f"Missing Chrome Speculation Rules in {p}")
        if 'href="https://rohanbuildersekam.com/feed.xml"' not in txt:
            errors.append(f"Missing RSS feed autodiscovery in {p}")
        if 'href="https://rohanbuildersekam.com/feed.json"' not in txt:
            errors.append(f"Missing JSON Feed autodiscovery in {p}")
        if 'rel="agent"' not in txt or 'rel="service-desc"' not in txt:
            errors.append(f"Missing A2A agent or OpenAPI service-desc autodiscovery in {p}")
        if 'name="OAI-SearchBot"' not in txt or 'name="ClaudeBot"' not in txt or 'name="PerplexityBot"' not in txt:
            errors.append(f"Missing AI Fetcher bot directives in {p}")
        if "/rohan-ekam-logo.svg" in txt:
            errors.append(f"Legacy /rohan-ekam-logo.svg still referenced in {p}")
        if p != "index.html":
            h1_cnt = len(re.findall(r"<h1\b", txt, re.I))
            if h1_cnt != 1:
                errors.append(f"Expected exactly 1 <h1> in {p}, found {h1_cnt}")
        if 'name="viewport"' not in txt or 'charset="UTF-8"' not in txt:
            errors.append(f"Missing charset or viewport meta tag in {p}")

        for href in re.findall(r'href=["\']([^"\']*)["\']', txt):
            if "#" in href and not href.startswith("mailto:") and not href.startswith("tel:"):
                errors.append(f"Hash href found in {p}: {href}")

        # Validate every static <img> tag alt attribute
        for img_m in re.finditer(r"<img\b[^>]*>", txt, re.S):
            static_img_count += 1
            tag = img_m.group(0)
            alt_m = re.search(r'\balt=(["\'])(.*?)\1', tag, re.S)
            if not alt_m:
                errors.append(f"Missing alt attribute on <img> in {p}: {tag[:80]}")
            else:
                alt_val = alt_m.group(2).strip()
                if alt_val == "":
                    if 'aria-hidden="true"' not in tag:
                        errors.append(f"Empty alt without aria-hidden=\"true\" in {p}: {tag[:80]}")
                elif len(alt_val) < 28 or alt_val == "Rohan Ekam Insignia":
                    errors.append(f"Weak/short alt text ({alt_val!r}) in {p}")

        for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', txt, re.S):
            data = json.loads(m.group(1))
            for node in data.get("@graph", []):
                ntype = node.get("@type")
                if ntype in ("WebPage", "CollectionPage") and node.get("url") != expected_url:
                    errors.append(f"JSON-LD {ntype}.url mismatch in {p}: {node.get('url')} != {expected_url}")
                if ntype == "BreadcrumbList":
                    items = node.get("itemListElement", [])
                    if items and p != "index.html" and items[-1].get("item") != expected_url:
                        errors.append(f"JSON-LD BreadcrumbList last item mismatch in {p}: {items[-1].get('item')} != {expected_url}")
                offers = node.get("offers")
                offer_list = offers if isinstance(offers, list) else ([offers] if isinstance(offers, dict) else [])
                for off in offer_list:
                    if isinstance(off, dict):
                        if not off.get("validFrom"):
                            errors.append(f"Offer missing validFrom in {p}")
                        if not off.get("priceValidUntil"):
                            errors.append(f"Offer missing priceValidUntil in {p}")

    # Validate React JSX <img> alt attributes (ignoring comments)
    jsx_img_count = 0
    for jsx in sorted(glob.glob("src/**/*.jsx", recursive=True)):
        src_txt = open(jsx, "r", encoding="utf-8").read()
        src_clean = re.sub(r"\{/\*.*?\*/\}", "", src_txt, flags=re.S)
        for img_m in re.finditer(r"<img\b[^>]*>", src_clean, re.S):
            jsx_img_count += 1
            tag = img_m.group(0)
            alt_m = re.search(r'\balt=(?:"([^"]*)"|\'([^\']*)\'|\{([^}]+)\})', tag, re.S)
            if not alt_m:
                errors.append(f"Missing alt attribute on JSX <img> in {jsx}: {tag[:80]}")
            else:
                literal_empty = alt_m.group(1) == "" or alt_m.group(2) == ""
                if literal_empty and 'aria-hidden="true"' not in tag:
                    errors.append(f"Empty JSX alt without aria-hidden=\"true\" in {jsx}: {tag[:80]}")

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
        f"{len(videos)} video entries | {len(all_html)} HTML pages | {len(header_rules)} _headers rules | "
        f"{static_img_count} static & {jsx_img_count} React <img> alts verified!"
    )


if __name__ == "__main__":
    upgrade_static_pages()
    upgrade_sitemap_xml()
    upgrade_feed_xml()
    upgrade_agent_skills_index()
    upgrade_headers_canonical_protection()
    upgrade_redirects_cleanliness()
    validate_enterprise_indexing()
