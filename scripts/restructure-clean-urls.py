#!/usr/bin/env python3
"""Restructures all project & guide URLs cleanly under /rohan-ekam-balewadi/,
removes all # fragments from URLs/links/feeds/forms, configures 301 edge
redirects from every legacy path, re-injects liquid-glass static CSS, and
validates every HTML file, sitemap URL, internal route, and JSON-LD block."""

import json
import os
import re
import shutil

BASE_URL = "https://rohanbuildersekam.com"

# Canonical map: old path (without leading slash for root-level files) -> new path
URL_MAP = {
    "/flats-in-balewadi": "/rohan-ekam-balewadi",
    "/2-bhk-flats-in-balewadi": "/rohan-ekam-balewadi/2-bhk",
    "/3-bhk-flats-in-balewadi": "/rohan-ekam-balewadi/3-bhk",
    "/4-bhk-flats-in-balewadi": "/rohan-ekam-balewadi/4-bhk",
    "/price-and-cost-sheet": "/rohan-ekam-balewadi/price-cost-sheet",
    "/rohan-ekam-brochure-floor-plans": "/rohan-ekam-balewadi/brochure-floor-plans",
    "/rohan-ekam-amenities-specifications": "/rohan-ekam-balewadi/amenities",
    "/location-balewadi-high-street": "/rohan-ekam-balewadi/location-map",
    "/rohan-ekam-possession-reviews-rera": "/rohan-ekam-balewadi/rera-possession",
    "/rohan-ekam-videos-sample-flat-updates": "/rohan-ekam-balewadi/sample-flat-videos",
    "/rohan-ekam-comparison-pros-cons": "/rohan-ekam-balewadi/reviews-comparison",
    "/rohan-builders-pune-projects": "/rohan-ekam-balewadi/rohan-builders",
    "/riverfront-flats-in-pune": "/rohan-ekam-balewadi/mula-riverfront",
    "/luxury-flats-in-baner-balewadi": "/rohan-ekam-balewadi/baner-balewadi",
    "/flats-in-baner": "/rohan-ekam-balewadi/baner-corridor",
    "/flats-in-baner-pashan-link-road": "/rohan-ekam-balewadi/baner-pashan-link-road",
    "/flats-near-hinjawadi-it-park": "/rohan-ekam-balewadi/hinjawadi-it-park",
    "/flats-in-mahalunge-pune": "/rohan-ekam-balewadi/mahalunge-corridor",
    "/flats-near-balewadi-stadium-wakad-aundh": "/rohan-ekam-balewadi/stadium-wakad-aundh",
    "/new-launch-projects-in-balewadi-baner": "/rohan-ekam-balewadi/new-launch",
    "/pune-luxury-real-estate": "/rohan-ekam-balewadi/pune-luxury",
    "/blog": "/rohan-ekam-balewadi/guides",
    "/blog/ground-floor-in-the-sky-architectural-monograph": "/rohan-ekam-balewadi/guides/level-14-sky-ground",
    "/blog/rohan-plus-homes-design-science-cross-ventilation": "/rohan-ekam-balewadi/guides/rohan-plus-homes",
    "/blog/2-bhk-3-bhk-4-bhk-carpet-area-price-comparison-balewadi": "/rohan-ekam-balewadi/guides/carpet-area-price",
    "/blog/pune-real-estate-stamp-duty-taxes-rera-guide": "/rohan-ekam-balewadi/guides/stamp-duty-rera",
    "/blog/nri-real-estate-investment-guide-pune-balewadi": "/rohan-ekam-balewadi/guides/nri-investment",
    "/blog/balewadi-high-street-metro-line-3-connectivity-boom": "/rohan-ekam-balewadi/guides/balewadi-high-street-metro",
    "/blog/why-balewadi-is-pune-top-luxury-real-estate-hub": "/rohan-ekam-balewadi/guides/balewadi-luxury-hub",
    "/blog/baner-vs-balewadi-real-estate-investment-comparison": "/rohan-ekam-balewadi/guides/baner-vs-balewadi",
    "/blog/luxury-penthouses-sky-villas-baner-balewadi": "/rohan-ekam-balewadi/guides/sky-villas-penthouses",
    "/blog/top-luxury-projects-baner-balewadi": "/rohan-ekam-balewadi/guides/top-luxury-projects",
    "/blog/pune-real-estate-west-vs-east-market-analysis": "/rohan-ekam-balewadi/guides/west-vs-east-pune",
    "/blog/pune-luxury-real-estate-market-trends-2026-2027": "/rohan-ekam-balewadi/guides/luxury-market-trends",
}

LEGAL_PATHS = {"/privacy-policy", "/terms", "/disclaimer"}

SORTED_MAP = sorted(URL_MAP.items(), key=lambda kv: len(kv[0]), reverse=True)
URL_REPLACE_REGEX = re.compile(
    r"(?:" + re.escape(BASE_URL) + r")?("
    + "|".join(re.escape(old) for old, _ in SORTED_MAP)
    + r')(?=["\'<#&\s?,).:;]|$)'
)

STATIC_LIQUID_GLASS_STYLE = """    <style id="rohan-ekam-liquid-glass">
      @keyframes rohanStaticGleam {
        0%, 62% { transform: translateX(-160%) skewX(-18deg); opacity: 0; }
        76% { opacity: 0.72; }
        100% { transform: translateX(260%) skewX(-18deg); opacity: 0; }
      }
      @keyframes rohanStaticAurora {
        0%, 100% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
      }
      body {
        background-image:
          radial-gradient(ellipse 72% 52% at 14% 12%, rgba(217, 119, 6, 0.08), transparent 64%),
          radial-gradient(ellipse 68% 54% at 86% 24%, rgba(16, 185, 129, 0.07), transparent 64%),
          radial-gradient(ellipse 64% 48% at 50% 88%, rgba(245, 158, 11, 0.05), transparent 62%);
        background-attachment: fixed;
      }
      .top-nav {
        background: rgba(250, 248, 245, 0.72) !important;
        backdrop-filter: blur(22px) saturate(180%) !important;
        -webkit-backdrop-filter: blur(22px) saturate(180%) !important;
        border-bottom: 1px solid rgba(255, 255, 255, 0.88) !important;
        box-shadow: 0 10px 30px -8px rgba(28, 25, 23, 0.07), inset 0 -1px 0 rgba(255, 255, 255, 0.72);
      }
      .hero-card,
      .article-header {
        position: relative;
        overflow: hidden;
        background: linear-gradient(155deg, rgba(255, 255, 255, 0.86) 0%, rgba(250, 248, 245, 0.70) 100%) !important;
        backdrop-filter: blur(24px) saturate(180%);
        -webkit-backdrop-filter: blur(24px) saturate(180%);
        border: 1px solid rgba(255, 255, 255, 0.94) !important;
        box-shadow: 0 18px 46px -12px rgba(28, 25, 23, 0.09), 0 0 0 1px rgba(180, 83, 9, 0.07), inset 0 1.5px 0 rgba(255, 255, 255, 0.96);
        transition: transform 0.5s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.5s cubic-bezier(0.22, 1, 0.36, 1);
      }
      .hero-card::after,
      .article-header::after {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 45%;
        height: 100%;
        pointer-events: none;
        background: linear-gradient(105deg, transparent 15%, rgba(255, 255, 255, 0.44) 48%, rgba(254, 243, 199, 0.22) 56%, transparent 85%);
        animation: rohanStaticGleam 10s cubic-bezier(0.22, 1, 0.36, 1) infinite;
      }
      .card,
      .article-body,
      .article-card,
      .inquiry-box,
      .inquiry-form,
      .cluster-links {
        background: linear-gradient(160deg, rgba(255, 255, 255, 0.85) 0%, rgba(250, 248, 245, 0.68) 100%) !important;
        backdrop-filter: blur(20px) saturate(175%);
        -webkit-backdrop-filter: blur(20px) saturate(175%);
        border: 1px solid rgba(255, 255, 255, 0.92) !important;
        box-shadow: 0 12px 34px -10px rgba(28, 25, 23, 0.07), inset 0 1px 0 rgba(255, 255, 255, 0.95);
        transition: transform 0.45s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.45s cubic-bezier(0.22, 1, 0.36, 1), border-color 0.3s ease;
      }
      .badge {
        background: linear-gradient(115deg, rgba(254, 243, 199, 0.95), rgba(255, 255, 255, 0.92), rgba(254, 243, 199, 0.95)) !important;
        background-size: 200% 200%;
        animation: rohanStaticAurora 8s ease infinite;
        border: 1px solid rgba(180, 83, 9, 0.18);
        box-shadow: 0 2px 10px rgba(180, 83, 9, 0.08), inset 0 1px 0 rgba(255, 255, 255, 0.95);
      }
      button.btn-outline {
        background: transparent;
        cursor: pointer;
        font-family: inherit;
      }
      button.btn-submit {
        font-family: inherit;
      }
      .cluster-pill,
      .btn-whatsapp,
      .btn-outline {
        transition: transform 0.32s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.32s ease, border-color 0.25s ease, background-color 0.25s ease !important;
        backdrop-filter: blur(12px);
      }
      @media (hover: hover) {
        .card:hover,
        .hero-card:hover,
        .article-header:hover,
        .article-card:hover {
          transform: translateY(-4px);
          box-shadow: 0 24px 52px -12px rgba(28, 25, 23, 0.11), 0 0 0 1px rgba(180, 83, 9, 0.16), inset 0 1.5px 0 rgba(255, 255, 255, 0.98);
        }
        .cluster-pill:hover {
          transform: translateY(-2px);
          box-shadow: 0 8px 18px rgba(6, 95, 70, 0.12);
        }
      }
      @media (prefers-reduced-motion: reduce) {
        .hero-card::after,
        .article-header::after,
        .badge {
          animation: none !important;
        }
        .card,
        .hero-card,
        .article-card,
        .cluster-pill {
          transition: none !important;
          transform: none !important;
        }
      }
    </style>"""


def replace_urls(text: str) -> str:
    def _sub(match):
        full = match.group(0)
        old_path = match.group(1)
        new_path = URL_MAP[old_path]
        if full.startswith(BASE_URL):
            return f"{BASE_URL}{new_path}"
        return new_path

    return URL_REPLACE_REGEX.sub(_sub, text)


def route_to_public_file(route: str) -> str:
    return f"public/{route.lstrip('/')}.html"


def move_legacy_html_files():
    os.makedirs("public/rohan-ekam-balewadi/guides", exist_ok=True)
    moved = 0
    for old_route, new_route in URL_MAP.items():
        old_file = route_to_public_file(old_route)
        new_file = route_to_public_file(new_route)
        if os.path.exists(old_file) and old_file != new_file:
            os.makedirs(os.path.dirname(new_file), exist_ok=True)
            shutil.move(old_file, new_file)
            moved += 1
    if os.path.isdir("public/blog") and not os.listdir("public/blog"):
        os.rmdir("public/blog")
    print(f"Moved {moved} static HTML files to clean /rohan-ekam-balewadi/ structure.")


def sanitize_html_content(txt: str, canonical_route: str | None) -> str:
    txt = replace_urls(txt)

    # Convert relative asset paths used in older /blog/ subpages to root-relative URLs
    txt = txt.replace('href="../favicon', 'href="/favicon')
    txt = txt.replace('href="../apple-touch-icon', 'href="/apple-touch-icon')
    txt = txt.replace('href="../rohan-ekam-logo', 'href="/rohan-ekam-logo')
    txt = txt.replace('src="../images/', 'src="/images/')
    txt = txt.replace('src="../rohan-ekam-logo', 'src="/rohan-ekam-logo')

    # Eliminate hash links in breadcrumbs
    txt = re.sub(
        r'<a href="/#residences"[^>]*>[^<]*</a>',
        '<a href="/rohan-ekam-balewadi">Rohan Ekam Balewadi</a>',
        txt,
    )

    # Ensure crisp hierarchical breadcrumbs on guide articles
    if canonical_route and canonical_route.startswith("/rohan-ekam-balewadi/guides/"):
        txt = txt.replace(
            '<a href="/">Home</a> &rsaquo; <a href="/rohan-ekam-balewadi/guides">Research &amp; Market Insights</a>',
            '<a href="/">Home</a> &rsaquo; <a href="/rohan-ekam-balewadi">Rohan Ekam Balewadi</a> &rsaquo; <a href="/rohan-ekam-balewadi/guides">Guides</a>',
        )
        txt = txt.replace(
            '<a href="/">Home</a> &rsaquo; <a href="/rohan-ekam-balewadi/guides">Rohan Ekam Guides</a>',
            '<a href="/">Home</a> &rsaquo; <a href="/rohan-ekam-balewadi">Rohan Ekam Balewadi</a> &rsaquo; <a href="/rohan-ekam-balewadi/guides">Guides</a>',
        )
        for old_route, new_route in URL_MAP.items():
            old_wa = old_route.lstrip("/")
            if old_wa in txt:
                txt = txt.replace(old_wa, new_route.lstrip("/"))

    # Convert <a href="#inquiry"...>...</a> to clean accessible smooth-scroll button
    def _inquiry_btn(m):
        attrs_before = m.group(1) or ""
        attrs_after = m.group(2) or ""
        label = m.group(3)
        attrs = (attrs_before + " " + attrs_after).strip()
        return (
            f'<button type="button" '
            f'onclick="var el=document.getElementById(\'inquiry\');if(el)el.scrollIntoView({{behavior:\'smooth\'}});" '
            f"{attrs}>{label}</button>"
        )

    txt = re.sub(
        r'<a\s+([^>]*?)href="#inquiry"([^>]*)>(.*?)</a>',
        _inquiry_btn,
        txt,
        flags=re.S,
    )

    # Replace hidden form _next hash redirects with clean canonical route
    if canonical_route:
        txt = txt.replace(
            f'value="{BASE_URL}/#interested"',
            f'value="{BASE_URL}{canonical_route}"',
        )
    else:
        txt = txt.replace(f'value="{BASE_URL}/#interested"', f'value="{BASE_URL}/"')

    # Ensure clean canonical liquid glass style block (idempotent)
    if canonical_route and canonical_route != "/404":
        txt = re.sub(r'\s*<style id="rohan-ekam-liquid-glass">.*?</style>', "", txt, flags=re.S)
        txt = txt.replace("</head>", f"{STATIC_LIQUID_GLASS_STYLE}\n  </head>", 1)

    return txt


def update_all_static_pages():
    route_by_file = {}
    for _, new_route in URL_MAP.items():
        route_by_file[route_to_public_file(new_route)] = new_route
    for legal in LEGAL_PATHS:
        route_by_file[route_to_public_file(legal)] = legal
    route_by_file["public/404.html"] = "/404"
    for r in [
        "/rohan-ekam-balewadi/4-5-bhk",
        "/rohan-ekam-balewadi/master-plan-towers",
        "/rohan-ekam-balewadi/construction-status",
        "/rohan-ekam-balewadi/specifications",
        "/rohan-ekam-balewadi/payment-plan-home-loan",
        "/rohan-ekam-balewadi/site-visit",
        "/rohan-ekam-balewadi/phase-1-vs-phase-2",
        "/rohan-ekam-balewadi/clubhouse-pool",
        "/rohan-ekam-balewadi/carpet-area-dimensions",
        "/rohan-ekam-balewadi/maintenance-charges-corpus",
        "/rohan-ekam-balewadi/rental-yield-resale",
        "/rohan-ekam-balewadi/guides/schools-hospitals-balewadi",
        "/rohan-ekam-balewadi/guides/it-commute-balewadi",
        "/rohan-ekam-balewadi/guides/riverfront-microclimate-living",
        "/rohan-ekam-balewadi/guides/balewadi-stadium-sports-ecosystem",
        "/rohan-ekam-balewadi/guides/mivan-aluform-construction-quality",
        "/rohan-ekam-balewadi/guides/balewadi-corporate-tech-parks",
        "/rohan-ekam-balewadi/guides/vastu-sunlight-cross-ventilation",
        "/rohan-ekam-balewadi/guides/pmc-water-civic-infrastructure",
        "/rohan-ekam-balewadi/guides/balewadi-dining-retail-social-life",
        "/rohan-ekam-balewadi/home-loan-emi-calculator",
        "/rohan-ekam-balewadi/vasant-nagar-pancard-club-road",
        "/rohan-ekam-balewadi/family-senior-friendly-living",
        "/rohan-ekam-balewadi/ev-sustainability-green-building",
        "/rohan-ekam-balewadi/phase-1-towers-maharera-p52100052298",
        "/rohan-ekam-balewadi/phase-2-riverfront-towers",
        "/rohan-ekam-balewadi/sky-club-level-14-amenities",
        "/rohan-ekam-balewadi/mula-riverfront-promenade-boardwalk",
        "/rohan-ekam-balewadi/rohan-ekam-2-bhk-plus-type-1",
        "/rohan-ekam-balewadi/rohan-ekam-3-bhk-type-1-vs-type-2",
        "/rohan-ekam-balewadi/rohan-ekam-penthouses-duplex-artifacts",
        "/rohan-ekam-balewadi/rohan-ekam-parking-ev-security-systems",
        "/rohan-ekam-balewadi/guides/rohan-ekam-vs-kasturi-balmoral-supreme-estia",
        "/rohan-ekam-balewadi/guides/rohan-ekam-all-in-cost-breakdown-2026",
        "/rohan-ekam-balewadi/guides/balewadi-property-rates-price-trends-2026",
        "/rohan-ekam-balewadi/guides/mula-river-rejuvenation-riverfront-value",
        "/rohan-ekam-balewadi/guides/pune-ring-road-metro-line-3-impact",
        "/rohan-ekam-balewadi/guides/rohan-ekam-nri-tax-fema-checklist",
        "/rohan-ekam-balewadi/guides/rohan-builders-30-year-legacy-pune",
        "/rohan-ekam-balewadi/guides/balewadi-411045-rental-demand-corporate-tenants",
    ]:
        route_by_file[route_to_public_file(r)] = r

    updated = 0
    for path, route in sorted(route_by_file.items()):
        with open(path, "r", encoding="utf-8") as f:
            old_txt = f.read()
        new_txt = sanitize_html_content(old_txt, route)
        if new_txt != old_txt:
            with open(path, "w", encoding="utf-8") as f:
                f.write(new_txt)
            updated += 1
    print(f"Updated clean URLs, breadcrumbs, forms, and glass CSS across {updated} HTML files.")


def update_manifests_and_redirects():
    # 1. sitemap.xml
    with open("public/sitemap.xml", "r", encoding="utf-8") as f:
        sitemap = f.read()
    sitemap = replace_urls(sitemap)
    with open("public/sitemap.xml", "w", encoding="utf-8") as f:
        f.write(sitemap)

    # 2. feed.xml (remove #showcase from <guid> too!)
    with open("public/feed.xml", "r", encoding="utf-8") as f:
        feed = f.read()
    feed = replace_urls(feed)
    feed = feed.replace(f"<guid>{BASE_URL}/#showcase</guid>", f"<guid>{BASE_URL}/</guid>")
    with open("public/feed.xml", "w", encoding="utf-8") as f:
        f.write(feed)

    # 3. llms.txt & llms-full.txt
    for path in ["public/llms.txt", "public/llms-full.txt"]:
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        content = replace_urls(content)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)

    # 4. Cloudflare Pages _redirects (301 clean URLs + legacy preservation, zero catch-all soft-404s)
    lines = [
        "# Explicit Cloudflare Pages Redirect Rules (No blanket catch-all to avoid Google Soft-404s)",
        "# Clean Rohan Ekam Balewadi hierarchy without hashes or trailing slashes",
        "/home    /    301",
        "/rohan-ekam-balewadi/    /rohan-ekam-balewadi    301",
        "/rohan-ekam-balewadi/guides/    /rohan-ekam-balewadi/guides    301",
    ]
    for old_route, new_route in sorted(URL_MAP.items()):
        lines.append(f"{old_route}    {new_route}    301")
        lines.append(f"{old_route}/    {new_route}    301")
    with open("public/_redirects", "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    print(f"Synced sitemap.xml, feed.xml, llms.txt, llms-full.txt, and {len(lines)-2} _redirects rules.")


def discover_public_html_files():
    result = []
    for root, _, files in os.walk("public"):
        for fname in sorted(files):
            if not fname.endswith(".html"):
                continue
            if fname in {"404.html", "google5f552e45f1282680.html"}:
                continue
            result.append(os.path.join(root, fname))
    return sorted(result)


def validate_all_clean_urls():
    errors = []
    sitemap = open("public/sitemap.xml", "r", encoding="utf-8").read()
    locs = re.findall(r"<loc>(https://[^<]+)</loc>", sitemap)

    for loc in locs:
        if "#" in loc:
            errors.append(f"Hash fragment found in sitemap loc: {loc}")
        if len(loc) > len(BASE_URL + "/") and loc.endswith("/"):
            errors.append(f"Trailing slash found in sitemap loc: {loc}")
        path = loc[len(BASE_URL):] or "/"
        if path != "/" and path not in LEGAL_PATHS and not path.startswith("/rohan-ekam-balewadi"):
            errors.append(f"Unfocused non-Rohan-Ekam-Balewadi URL in sitemap: {loc}")

    feed = open("public/feed.xml", "r", encoding="utf-8").read()
    for tag in re.findall(r"<(?:link|guid)>(https://[^<]+)</(?:link|guid)>", feed):
        if "#" in tag:
            errors.append(f"Hash fragment found in feed.xml: {tag}")

    html_files = ["index.html"] + discover_public_html_files()
    valid_routes = {"/"} | set(URL_MAP.values()) | LEGAL_PATHS | {
        "/rohan-ekam-balewadi/4-5-bhk",
        "/rohan-ekam-balewadi/master-plan-towers",
        "/rohan-ekam-balewadi/construction-status",
        "/rohan-ekam-balewadi/specifications",
        "/rohan-ekam-balewadi/payment-plan-home-loan",
        "/rohan-ekam-balewadi/site-visit",
        "/rohan-ekam-balewadi/phase-1-vs-phase-2",
        "/rohan-ekam-balewadi/clubhouse-pool",
        "/rohan-ekam-balewadi/carpet-area-dimensions",
        "/rohan-ekam-balewadi/maintenance-charges-corpus",
        "/rohan-ekam-balewadi/rental-yield-resale",
        "/rohan-ekam-balewadi/guides/schools-hospitals-balewadi",
        "/rohan-ekam-balewadi/guides/it-commute-balewadi",
        "/rohan-ekam-balewadi/guides/riverfront-microclimate-living",
        "/rohan-ekam-balewadi/guides/balewadi-stadium-sports-ecosystem",
        "/rohan-ekam-balewadi/guides/mivan-aluform-construction-quality",
        "/rohan-ekam-balewadi/guides/balewadi-corporate-tech-parks",
        "/rohan-ekam-balewadi/guides/vastu-sunlight-cross-ventilation",
        "/rohan-ekam-balewadi/guides/pmc-water-civic-infrastructure",
        "/rohan-ekam-balewadi/guides/balewadi-dining-retail-social-life",
        "/rohan-ekam-balewadi/home-loan-emi-calculator",
        "/rohan-ekam-balewadi/vasant-nagar-pancard-club-road",
        "/rohan-ekam-balewadi/family-senior-friendly-living",
        "/rohan-ekam-balewadi/ev-sustainability-green-building",
        "/rohan-ekam-balewadi/phase-1-towers-maharera-p52100052298",
        "/rohan-ekam-balewadi/phase-2-riverfront-towers",
        "/rohan-ekam-balewadi/sky-club-level-14-amenities",
        "/rohan-ekam-balewadi/mula-riverfront-promenade-boardwalk",
        "/rohan-ekam-balewadi/rohan-ekam-2-bhk-plus-type-1",
        "/rohan-ekam-balewadi/rohan-ekam-3-bhk-type-1-vs-type-2",
        "/rohan-ekam-balewadi/rohan-ekam-penthouses-duplex-artifacts",
        "/rohan-ekam-balewadi/rohan-ekam-parking-ev-security-systems",
        "/rohan-ekam-balewadi/guides/rohan-ekam-vs-kasturi-balmoral-supreme-estia",
        "/rohan-ekam-balewadi/guides/rohan-ekam-all-in-cost-breakdown-2026",
        "/rohan-ekam-balewadi/guides/balewadi-property-rates-price-trends-2026",
        "/rohan-ekam-balewadi/guides/mula-river-rejuvenation-riverfront-value",
        "/rohan-ekam-balewadi/guides/pune-ring-road-metro-line-3-impact",
        "/rohan-ekam-balewadi/guides/rohan-ekam-nri-tax-fema-checklist",
        "/rohan-ekam-balewadi/guides/rohan-builders-30-year-legacy-pune",
        "/rohan-ekam-balewadi/guides/balewadi-411045-rental-demand-corporate-tenants",
    }

    for p in html_files:
        txt = open(p, "r", encoding="utf-8").read()
        if "&amp;amp;" in txt:
            errors.append(f"Double-escaped &amp;amp; in {p}")
        if "../" in txt:
            errors.append(f"Relative '../' reference remaining in {p}")

        # Verify zero href="#..." across all HTML files
        for href in re.findall(r'href=["\']([^"\']*)["\']', txt):
            if "#" in href and not href.startswith("mailto:") and not href.startswith("tel:"):
                errors.append(f"Hash href found in {p}: {href}")
            if href.startswith("/") and not href.startswith("//"):
                clean = href.split("?")[0]
                is_static_asset = (
                    clean.startswith("/assets/")
                    or clean.startswith("/fonts/")
                    or clean.startswith("/images/")
                    or clean.startswith("/.well-known/")
                    or clean in {
                        "/favicon.svg",
                        "/favicon.ico",
                        "/favicon-16x16.png",
                        "/favicon-32x32.png",
                        "/apple-touch-icon.png",
                        "/site.webmanifest",
                        "/rohan-ekam-logo.svg",
                        "/rohan-ekam-logo.png",
                        "/rohan-ekam-logo-colorful.png",
                        "/feed.xml",
                        "/sitemap.xml",
                        "/llms.txt",
                        "/llms-full.txt",
                        "/robots.txt",
                    }
                )
                if not is_static_asset and clean not in valid_routes:
                    errors.append(f"Broken or legacy internal href in {p}: {href}")

        for next_val in re.findall(r'name="_next"\s+value="([^"]*)"', txt):
            if "#" in next_val:
                errors.append(f"Hash in form _next in {p}: {next_val}")

        open_divs = len(re.findall(r"<div\b", txt))
        close_divs = len(re.findall(r"</div>", txt))
        if open_divs != close_divs:
            errors.append(f"Unbalanced div tags in {p}: open={open_divs} close={close_divs}")

        for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', txt, re.S):
            try:
                data = json.loads(m.group(1))
            except Exception as exc:
                errors.append(f"Invalid JSON-LD in {p}: {exc}")
                continue
            for node in data.get("@graph", []):
                url_val = node.get("url")
                if isinstance(url_val, str) and "#" in url_val:
                    errors.append(f"Hash in JSON-LD url in {p}: {url_val}")
                tour = node.get("tourBookingPage")
                if isinstance(tour, str) and "#" in tour:
                    errors.append(f"Hash in JSON-LD tourBookingPage in {p}: {tour}")
                if node.get("@type") == "Product":
                    if not node.get("image"):
                        errors.append(f"Product missing image in {p}")
                    offers = node.get("offers", {})
                    if not offers.get("priceValidUntil"):
                        errors.append(f"Product Offer missing priceValidUntil in {p}")

    # Verify zero href hashes inside React source components
    for root, _, files in os.walk("src"):
        for fname in sorted(files):
            if not (fname.endswith(".js") or fname.endswith(".jsx")):
                continue
            sp = os.path.join(root, fname)
            stxt = open(sp, "r", encoding="utf-8").read()
            if re.search(r'href=["\'][^"\']*#|href=\{[`"\']#', stxt):
                errors.append(f"Hash href found in React file: {sp}")

    assert not errors, "Validation failed:\n" + "\n".join(errors)
    print(
        f"VALIDATION PASSED: {len(locs)} clean sitemap URLs | "
        f"{len(html_files)} HTML files | 0 hash URLs, 0 broken links, 0 JSON-LD/div errors!"
    )


if __name__ == "__main__":
    move_legacy_html_files()
    update_all_static_pages()
    update_manifests_and_redirects()
    validate_all_clean_urls()
