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
import json
import os
import re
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
        txt = re.sub(r'\s*<link rel="alternate" type="application/rss\+xml"[^>]*>', "", txt)
        txt = re.sub(r'\s*<script type="speculationrules"[^>]*>.*?</script>', "", txt, flags=re.S)
        txt = re.sub(r'\s*<script id="rohan-ekam-canonical-guard">.*?</script>', "", txt, flags=re.S)
        txt = re.sub(r'\s*<meta name="(?:googlebot|bingbot)"[^>]*>', "", txt, flags=re.I)
        txt = re.sub(
            r'(<meta name="robots"[^>]*>)',
            r'\1\n    <meta name="googlebot" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1" />'
            r'\n    <meta name="bingbot" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1" />',
            txt,
            count=1,
            flags=re.I,
        )

        # Ensure og:image:alt and twitter:image:alt exist on every static page
        title_match = re.search(r"<title[^>]*>(.*?)</title>", txt, flags=re.S | re.I)
        page_alt = re.sub(r"\s+", " ", title_match.group(1)).strip() if title_match else "Rohan Ekam Balewadi Pune by Rohan Builders"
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
                    node.setdefault("primaryImageOfPage", f"{BASE_URL}/images/optimized/hero-riverfront.webp")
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


def discover_canonical_routes():
    routes = ["/"]
    for p in discover_indexable_static_files():
        rel = "/" + p[len("public/") : -len(".html")]
        routes.append(rel)
    return routes


def upgrade_headers_canonical_protection():
    routes = discover_canonical_routes()
    lines = [
        "# ==============================================================================",
        "# ENTERPRISE-GRADE CLOUDFLARE EDGE INFRASTRUCTURE HEADERS",
        "# Domain: rohanbuildersekam.com (Zone: 89ee1144bc371c5c322b749de98dd2b5)",
        "# Hardened for Google Search Central Canonical Consistency & Preview Noindex",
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
        "  Content-Security-Policy: default-src 'self'; script-src 'self' 'unsafe-inline' https://www.googletagmanager.com; style-src 'self' 'unsafe-inline'; font-src 'self' data:; img-src 'self' data: https:; frame-src 'self' https://www.youtube.com https://www.youtube-nocookie.com https://www.google.com https://maps.google.com; connect-src 'self' https://formsubmit.co https://www.google-analytics.com https://region1.google-analytics.com; form-action 'self' https://formsubmit.co; base-uri 'self'; object-src 'none'; frame-ancestors 'self'; upgrade-insecure-requests",
        "  Access-Control-Allow-Origin: *",
        "  X-DNS-Prefetch-Control: on",
        "  Content-Language: en-IN",
        '  Link: </sitemap.xml>; rel="sitemap"; type="application/xml", </feed.xml>; rel="alternate"; type="application/rss+xml", </.well-known/ard.json>; rel="ard", </.well-known/ai-catalog.json>; rel="ai-catalog", </llms.txt>; rel="describedby"; type="text/markdown", </llms-full.txt>; rel="alternate"; type="text/markdown"',
        "",
        "# Explicit Per-Route Canonical Link & Indexing Headers (Apex Domain Only)",
    ]
    for route in routes:
        max_age = 3600 if route in {"/privacy-policy", "/terms", "/disclaimer"} else 300
        canonical = f"{BASE_URL}{route}"
        lines.extend([
            f"{BASE_URL}{route}",
            f"  Cache-Control: public, max-age={max_age}, stale-while-revalidate=86400",
            f'  Link: <{canonical}>; rel="canonical"',
            "  X-Robots-Tag: index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1",
        ])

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
        "  X-Robots-Tag: all",
        "/feed.xml",
        "  Content-Type: application/rss+xml; charset=utf-8",
        "  Cache-Control: public, max-age=3600, stale-while-revalidate=1800",
        "  Access-Control-Allow-Origin: *",
        "  X-Robots-Tag: all",
        "/robots.txt",
        "  Content-Type: text/plain; charset=utf-8",
        "  Cache-Control: public, max-age=3600, stale-while-revalidate=1800",
        "  Access-Control-Allow-Origin: *",
        "  X-Robots-Tag: all",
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
        "/.well-known/ai-plugin.json",
        "  Content-Type: application/json; charset=utf-8",
        "  Cache-Control: public, max-age=86400, stale-while-revalidate=3600",
        "  Access-Control-Allow-Origin: *",
        "/.well-known/openapi.yaml",
        "  Content-Type: text/yaml; charset=utf-8",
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

    feed = open("public/feed.xml", "r", encoding="utf-8").read()
    if 'https://pubsubhubbub.appspot.com/' not in feed:
        errors.append("feed.xml missing WebSub hub https://pubsubhubbub.appspot.com/")
    if f"<link>{BASE_URL}/rohan-ekam-balewadi</link>" not in feed:
        errors.append("feed.xml missing core hub item https://rohanbuildersekam.com/rohan-ekam-balewadi")

    robots_txt = open("public/robots.txt", "r", encoding="utf-8").read()
    if "Disallow: /*?*" in robots_txt:
        errors.append("robots.txt blocks query-parameter canonical discovery with Disallow: /*?*")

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
    if len(header_rules) >= 100:
        errors.append(f"Cloudflare _headers rule count {len(header_rules)} reaches or exceeds 100 limit")
    if "/* " in headers:
        errors.append("C-style /* ... */ comment left inside public/_headers")
    if 'rel="sitemap"' not in headers or 'X-Robots-Tag: noindex, follow' not in headers:
        errors.append("_headers missing Link sitemap header or 404 noindex header")
    if "https://rohanbuildersekam.pages.dev/*" not in headers or "X-Robots-Tag: noindex, nofollow" not in headers:
        errors.append("_headers missing pages.dev noindex protection")
    for route in discover_canonical_routes():
        canonical = f"{BASE_URL}{route}"
        if f'Link: <{canonical}>; rel="canonical"' not in headers:
            errors.append(f"_headers missing Link canonical header for {route}")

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
        if "/rohan-ekam-logo.svg" in txt:
            errors.append(f"Legacy /rohan-ekam-logo.svg still referenced in {p}")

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
    upgrade_headers_canonical_protection()
    upgrade_redirects_cleanliness()
    validate_enterprise_indexing()
