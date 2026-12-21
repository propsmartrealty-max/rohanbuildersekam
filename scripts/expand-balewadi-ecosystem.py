#!/usr/bin/env python3
"""Programmatic SEO Generator for 10 New Rohan Ekam & Balewadi Ecosystem Pages.

Generates 6 editorial guides (/rohan-ekam-balewadi/guides/*) and 4 ecosystem hubs
(/rohan-ekam-balewadi/*), and idempotently registers them in:
- public/rohan-ekam-balewadi/guides.html (Blog JSON-LD + visible article cards)
- public/sitemap.xml
- public/feed.xml
- public/llms.txt & public/llms-full.txt
"""

from __future__ import annotations

import json
import os
import re
import sys
from datetime import datetime, timedelta, timezone
from email.utils import format_datetime
from html import escape

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from modules.balewadi_ecosystem_expansion import EXPANSION_PAGES as BASE_EXPANSION_PAGES
from modules.rohan_ekam_internal_expansion import INTERNAL_EXPANSION_PAGES

EXPANSION_PAGES = BASE_EXPANSION_PAGES + INTERNAL_EXPANSION_PAGES

BASE_URL = "https://rohanbuildersekam.com"
NOW_IST = datetime.now(timezone(timedelta(hours=5, minutes=30))).replace(microsecond=0)
NOW_ISO = NOW_IST.isoformat()
NOW_RFC2822 = format_datetime(NOW_IST)

FONT_FACE_STYLE = (
    "<style>"
    "@font-face { font-family: 'Cormorant Garamond'; font-style: italic; font-weight: 400 700; font-display: optional; src: url('/fonts/cormorant-garamond-italic-latin-ext.woff2') format('woff2'); unicode-range: U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C4, U+2113, U+2C60-2C7F, U+A720-A7FF; } "
    "@font-face { font-family: 'Cormorant Garamond'; font-style: italic; font-weight: 400 700; font-display: optional; src: url('/fonts/cormorant-garamond-italic-latin.woff2') format('woff2'); unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD; } "
    "@font-face { font-family: 'Cormorant Garamond'; font-style: normal; font-weight: 400 700; font-display: optional; src: url('/fonts/cormorant-garamond-normal-latin-ext.woff2') format('woff2'); unicode-range: U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C4, U+2113, U+2C60-2C7F, U+A720-A7FF; } "
    "@font-face { font-family: 'Cormorant Garamond'; font-style: normal; font-weight: 400 700; font-display: optional; src: url('/fonts/cormorant-garamond-normal-latin.woff2') format('woff2'); unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD; } "
    "@font-face { font-family: 'Plus Jakarta Sans'; font-style: normal; font-weight: 300 800; font-display: optional; src: url('/fonts/plus-jakarta-sans-normal-latin-ext.woff2') format('woff2'); unicode-range: U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C4, U+2113, U+2C60-2C7F, U+A720-A7FF; } "
    "@font-face { font-family: 'Plus Jakarta Sans'; font-style: normal; font-weight: 300 800; font-display: optional; src: url('/fonts/plus-jakarta-sans-normal-latin.woff2') format('woff2'); unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD; }"
    "</style>"
)


def build_jsonld(page: dict) -> str:
    url = f"{BASE_URL}{page['route']}"
    is_guide = page["kind"] == "guide"

    breadcrumb_items = [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{BASE_URL}/"},
        {"@type": "ListItem", "position": 2, "name": "Rohan Ekam Balewadi", "item": f"{BASE_URL}/rohan-ekam-balewadi"},
    ]
    if is_guide:
        breadcrumb_items.append({"@type": "ListItem", "position": 3, "name": "Guides", "item": f"{BASE_URL}/rohan-ekam-balewadi/guides"})
        breadcrumb_items.append({"@type": "ListItem", "position": 4, "name": page["breadcrumb"], "item": url})
    else:
        breadcrumb_items.append({"@type": "ListItem", "position": 3, "name": page["breadcrumb"], "item": url})

    faq_entities = [
        {
            "@type": "Question",
            "name": q,
            "acceptedAnswer": {"@type": "Answer", "text": a},
        }
        for q, a in page["faqs"]
    ]

    if is_guide:
        primary_node = {
            "@type": "BlogPosting",
            "@id": f"{url}#article",
            "headline": page["h1"],
            "description": page["desc"],
            "url": url,
            "datePublished": "2026-12-13T09:00:00+05:30",
            "dateModified": NOW_ISO,
            "lastReviewed": NOW_ISO,
            "inLanguage": "en-IN",
            "author": {
                "@type": "Person",
                "name": "Vikas Yewle",
                "jobTitle": "Principal Real Estate Advisor (MahaRERA A031262401295)",
                "url": f"{BASE_URL}/",
                "worksFor": {
                    "@type": "RealEstateAgent",
                    "name": "Rohan Ekam Authorised Relationship Desk",
                    "identifier": "A031262401295",
                },
            },
            "publisher": {
                "@type": "Organization",
                "@id": f"{BASE_URL}/#developer",
                "name": "Rohan Builders (India) Pvt. Ltd.",
                "url": "https://rohanbuilders.com",
                "logo": {"@type": "ImageObject", "url": f"{BASE_URL}/rohan-ekam-logo.png"},
            },
            "mainEntityOfPage": url,
            "primaryImageOfPage": {
                "@type": "ImageObject",
                "url": f"{BASE_URL}/images/optimized/hero-riverfront.webp",
                "width": 1280,
                "height": 564,
                "caption": "Rohan Ekam 13-acre Mula riverfront residential sanctuary in Balewadi, Pune",
            },
            "keywords": [k.strip() for k in page["keywords"].split(",")],
            "speakable": {
                "@type": "SpeakableSpecification",
                "cssSelector": ["h1", "#rohan-ekam-quick-answer"],
            },
            "about": [
                {"@type": "Thing", "name": "Rohan Ekam Balewadi", "url": f"{BASE_URL}/"},
                {"@type": "Place", "name": "Balewadi, Pune", "sameAs": "https://en.wikipedia.org/wiki/Balewadi"},
                {"@type": "Place", "name": "Mula River", "sameAs": "https://en.wikipedia.org/wiki/Mula_River_(Maharashtra)"},
            ],
        }
        graph = [
            primary_node,
            {"@type": "BreadcrumbList", "@id": f"{url}#breadcrumb", "itemListElement": breadcrumb_items},
            {"@type": "FAQPage", "@id": f"{url}#faq", "mainEntity": faq_entities},
        ]
    else:
        primary_node = {
            "@type": "WebPage",
            "@id": f"{url}#webpage",
            "url": url,
            "name": page["title"],
            "description": page["desc"],
            "isPartOf": {"@type": "WebSite", "@id": f"{BASE_URL}/#website", "name": "Rohan Ekam", "url": f"{BASE_URL}/"},
            "dateModified": NOW_ISO,
            "lastReviewed": NOW_ISO,
            "inLanguage": "en-IN",
            "primaryImageOfPage": {
                "@type": "ImageObject",
                "url": f"{BASE_URL}/images/optimized/hero-riverfront.webp",
                "width": 1280,
                "height": 564,
                "caption": "Rohan Ekam 13-acre Mula riverfront residential sanctuary in Balewadi, Pune",
            },
            "speakable": {
                "@type": "SpeakableSpecification",
                "cssSelector": ["h1", "#rohan-ekam-quick-answer"],
            },
            "about": [
                {"@type": "Thing", "name": "Rohan Ekam Balewadi", "url": f"{BASE_URL}/"},
                {"@type": "Place", "name": "Balewadi, Pune", "sameAs": "https://en.wikipedia.org/wiki/Balewadi"},
                {"@type": "Place", "name": "Mula River", "sameAs": "https://en.wikipedia.org/wiki/Mula_River_(Maharashtra)"},
            ],
        }
        complex_node = {
            "@type": "ApartmentComplex",
            "@id": f"{BASE_URL}/#apartmentcomplex",
            "name": "Rohan Ekam",
            "url": f"{BASE_URL}/",
            "telephone": "+91-7744009295",
            "priceRange": "₹1.45 Cr - ₹3.10 Cr",
            "hasMap": "https://maps.google.com/?q=18.5772,73.7661",
            "geo": {"@type": "GeoCoordinates", "latitude": 18.5772, "longitude": 73.7661},
            "sameAs": ["https://rohanbuilders.com/pune-homes/ekam/", "https://rohanbuilders.com/"],
            "address": {
                "@type": "PostalAddress",
                "streetAddress": "Mula Riverfront, Behind Balewadi High Street",
                "addressLocality": "Balewadi",
                "addressRegion": "Maharashtra",
                "postalCode": "411045",
                "addressCountry": "IN",
            },
        }
        graph = [
            primary_node,
            {"@type": "BreadcrumbList", "@id": f"{url}#breadcrumb", "itemListElement": breadcrumb_items},
            complex_node,
            {"@type": "FAQPage", "@id": f"{url}#faq", "mainEntity": faq_entities},
        ]

    return json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=2, ensure_ascii=False)


def render_page_html(page: dict) -> str:
    url = f"{BASE_URL}{page['route']}"
    is_guide = page["kind"] == "guide"
    og_type = "article" if is_guide else "website"
    safe_title = escape(page["title"])
    safe_desc = escape(page["desc"])
    safe_kw = escape(page["keywords"])
    safe_h1 = escape(page["h1"])
    safe_lead = escape(page["lead"])
    safe_badge = escape(page["badge"])
    safe_bc = escape(page["breadcrumb"])

    if is_guide:
        bc_html = (
            '<a href="/">Home</a> &rsaquo; '
            '<a href="/rohan-ekam-balewadi">Rohan Ekam Balewadi</a> &rsaquo; '
            '<a href="/rohan-ekam-balewadi/guides">Guides</a> &rsaquo; '
            f"{safe_bc}"
        )
    else:
        bc_html = (
            '<a href="/">Home</a> &rsaquo; '
            '<a href="/rohan-ekam-balewadi">Rohan Ekam Balewadi</a> &rsaquo; '
            f"{safe_bc}"
        )

    faq_html = "\n".join(
        f"""            <div style="border-bottom: 1px solid #E5E0D8; padding: 14px 0;">
              <h3 style="font-size: 16px; margin: 0 0 6px 0; color: #1C1917;">{escape(q)}</h3>
              <p style="font-size: 14px; margin: 0; color: #44403C;">{escape(a)}</p>
            </div>"""
        for q, a in page["faqs"]
    )

    jsonld = build_jsonld(page)

    return f"""<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{safe_title}</title>
    <meta name="description" content="{safe_desc}" />
    <meta name="keywords" content="{safe_kw}" />
    <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1" />
    <meta name="googlebot" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1" />
    <meta name="bingbot" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1" />
    <meta name="author" content="Rohan Ekam Authorised Relationship Desk &amp; Rohan Builders (India) Pvt. Ltd." />
    <meta name="geo.region" content="IN-MH" />
    <meta name="geo.placename" content="Balewadi, Pune, Maharashtra, India" />
    <meta name="geo.position" content="18.5772;73.7661" />
    <meta name="ICBM" content="18.5772, 73.7661" />
    <link rel="ard" type="application/json" href="/.well-known/ard.json" />
    <link rel="canonical" href="{url}" />
    <link rel="alternate" hreflang="en-IN" href="{url}" />
    <link rel="alternate" hreflang="x-default" href="{url}" />
    <link rel="sitemap" type="application/xml" title="Rohan Ekam Balewadi XML Sitemap" href="{BASE_URL}/sitemap.xml" />
    <link rel="alternate" type="application/rss+xml" title="Rohan Ekam Balewadi RSS Feed" href="{BASE_URL}/feed.xml" />
    <link rel="preload" as="font" type="font/woff2" href="/fonts/plus-jakarta-sans-normal-latin.woff2" crossorigin />
    <link rel="preload" as="font" type="font/woff2" href="/fonts/cormorant-garamond-normal-latin.woff2" crossorigin />
    {FONT_FACE_STYLE}
    <meta property="og:type" content="{og_type}" />
    <meta property="og:title" content="{safe_title}" />
    <meta property="og:description" content="{safe_desc}" />
    <meta property="og:url" content="{url}" />
    <meta property="og:image" content="{BASE_URL}/images/optimized/hero-riverfront.webp" />
    <meta property="og:image:alt" content="{safe_title}" />
    <meta property="og:site_name" content="Rohan Ekam Balewadi" />
    <meta name="twitter:card" content="summary_large_image" />
    <meta name="twitter:title" content="{safe_title}" />
    <meta name="twitter:description" content="{safe_desc}" />
    <meta name="twitter:image" content="{BASE_URL}/images/optimized/hero-riverfront.webp" />
    <meta name="twitter:image:alt" content="{safe_title}" />
    <script type="application/ld+json">
{jsonld}
    </script>
    <style>
      :root {{
        --bg: #F5F2EB;
        --card-bg: rgba(255, 255, 255, 0.92);
        --text: #292524;
        --text-heading: #1C1917;
        --accent: #92400E;
        --emerald: #065F46;
        --border: #E5E0D8;
      }}
      * {{ box-sizing: border-box; }}
      body {{
        margin: 0; padding: 0; background-color: var(--bg); color: var(--text);
        font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
        line-height: 1.8; -webkit-font-smoothing: antialiased;
      }}
      a {{ color: var(--emerald); text-decoration: underline; }}
      .top-nav {{
        background: #FAF8F5; border-bottom: 1px solid var(--border);
        padding: 14px 20px; position: sticky; top: 0; z-index: 50; backdrop-filter: blur(12px);
      }}
      .top-nav-inner {{
        max-width: 1100px; margin: 0 auto; display: flex; justify-content: space-between; align-items: center;
      }}
      .brand-link {{
        display: flex; align-items: center; gap: 10px; text-decoration: none;
        color: var(--text-heading); font-weight: 700; font-family: 'Cormorant Garamond', serif; font-size: 20px;
      }}
      .nav-actions {{ display: flex; align-items: center; gap: 12px; }}
      .btn-whatsapp {{
        background: #15803D; color: #FFFFFF !important; text-decoration: none; font-size: 13px; font-weight: 600;
        padding: 10px 18px; border-radius: 9999px; display: inline-flex; align-items: center; gap: 6px; min-height: 44px;
      }}
      .btn-outline {{
        border: 1px solid var(--text-heading); color: var(--text-heading) !important; text-decoration: none;
        font-size: 13px; font-weight: 600; padding: 10px 18px; border-radius: 9999px; min-height: 44px; display: inline-flex; align-items: center;
      }}
      .container {{ max-width: 1040px; margin: 40px auto; padding: 0 20px; }}
      .breadcrumb {{ font-size: 13px; color: #57534E; margin-bottom: 24px; }}
      .hero-card, .article-header {{
        background: var(--card-bg); border: 1px solid var(--border); border-radius: 28px;
        padding: 40px; margin-bottom: 32px; box-shadow: 0 10px 30px rgba(0,0,0,0.03);
      }}
      .badge {{
        display: inline-block; font-size: 11px; font-weight: 700; text-transform: uppercase;
        letter-spacing: 1.5px; color: var(--accent); background: #FEF3C7; padding: 5px 14px; border-radius: 9999px; margin-bottom: 16px;
      }}
      h1 {{ font-family: 'Cormorant Garamond', serif; font-size: 38px; line-height: 1.2; color: var(--text-heading); margin: 0 0 16px 0; font-weight: 700; }}
      .lead {{ font-size: 17px; color: #44403C; margin: 0; }}
      .card {{
        background: var(--card-bg); border: 1px solid var(--border); border-radius: 24px;
        padding: 32px; margin-bottom: 28px; box-shadow: 0 6px 20px rgba(0,0,0,0.02);
      }}
      .card h2 {{ font-family: 'Cormorant Garamond', serif; font-size: 28px; color: var(--text-heading); margin-top: 0; margin-bottom: 14px; }}
      .spec-table {{ width: 100%; border-collapse: collapse; margin: 18px 0; font-size: 14px; }}
      .spec-table th, .spec-table td {{ padding: 12px 14px; border-bottom: 1px solid var(--border); text-align: left; vertical-align: top; }}
      .spec-table th {{ background: #FAF8F5; color: var(--text-heading); font-weight: 700; }}
      .quick-answer {{
        background: linear-gradient(135deg, #ECFDF5 0%, #FAF8F5 100%);
        border: 1px solid #A7F3D0; border-left: 4px solid #065F46; border-radius: 20px; padding: 24px 28px; margin-bottom: 28px;
      }}
      .quick-answer h2 {{ font-family: 'Cormorant Garamond', serif; font-size: 23px; color: #064E3B; margin: 0 0 10px 0; }}
      .grid-layout {{ display: grid; grid-template-columns: 1fr; gap: 32px; }}
      @media (min-width: 900px) {{ .grid-layout {{ grid-template-columns: 2fr 1fr; align-items: start; }} }}
      .inquiry-form {{
        background: var(--card-bg); border: 1px solid var(--border); border-radius: 24px; padding: 28px; position: sticky; top: 90px;
      }}
      .form-input {{
        width: 100%; padding: 12px 14px; border: 1px solid #D6D3CD; border-radius: 12px; font-size: 14px; margin-bottom: 12px; background: #FFF;
      }}
      .btn-submit {{
        width: 100%; background: #1C1917; color: #FFF; border: none; padding: 14px; border-radius: 9999px;
        font-weight: 700; font-size: 14px; cursor: pointer; min-height: 44px;
      }}
      .cluster-links {{ background: #FAF8F5; border: 1px solid var(--border); border-radius: 24px; padding: 28px; margin-top: 32px; }}
      .site-footer {{ margin-top: 60px; padding-top: 24px; border-top: 1px solid var(--border); text-align: center; font-size: 12px; color: #57534E; }}
    </style>
  </head>
  <body>
    <header class="top-nav">
      <div class="top-nav-inner">
        <a href="/" class="brand-link" aria-label="Rohan Ekam Balewadi Home">
          <img src="/rohan-ekam-logo-nav.webp" alt="Rohan Ekam Balewadi Pune by Rohan Builders — Official Logo" width="77" height="42" style="height: 42px; width: auto;" />
        </a>
        <div class="nav-actions">
          <a href="/rohan-ekam-balewadi" class="btn-outline">Balewadi Hub</a>
          <a href="https://wa.me/917744009295?text=Hi%2C%20I%20would%20like%20details%20for%20Rohan%20Ekam%20Balewadi." target="_blank" rel="noreferrer" class="btn-whatsapp">WhatsApp Desk</a>
        </div>
      </div>
    </header>

    <main class="container">
      <nav class="breadcrumb" aria-label="Breadcrumb">{bc_html}</nav>

      <section class="hero-card">
        <span class="badge">{safe_badge}</span>
        <h1>{safe_h1}</h1>
        <p class="lead">{safe_lead}</p>
      </section>

      <div class="grid-layout">
        <article>
          <section id="rohan-ekam-quick-answer" class="quick-answer">
            <h2>{escape(page['quick_title'])}</h2>
            <p style="margin:0; font-size: 15px; color: #1C1917;">{page['quick_html']}</p>
          </section>

{page['sections_html'].replace('<div class="card">', '<div id="rohan-ekam-semantic-guide" class="card">', 1)}

          <div id="rohan-ekam-guide-faqs" class="card">
            <h2>Frequently Asked Questions</h2>
{faq_html}
          </div>
        </article>

        <aside>
          <div class="inquiry-form" id="inquiry">
            <h3 style="font-family: 'Cormorant Garamond', serif; font-size: 24px; margin: 0 0 8px 0;">Request Official Dossier</h3>
            <p style="font-size: 13px; color: #57534E; margin: 0 0 16px 0;">Get 2026 Floor Plans, All-In Cost Sheet &amp; VIP Riverfront Tour.</p>
            <form method="POST" onsubmit="return window._reDispatchLead(event,this);">
              <input type="hidden" name="_subject" value="New Inquiry - {safe_bc} (Rohan Ekam)" />
              <input type="hidden" name="LeadSource" value="Rohan Ekam Ecosystem Page ({page['route']})" />
              <input class="form-input" type="text" name="name" placeholder="Full Name" required aria-label="Full Name" />
              <input class="form-input" type="tel" name="mobile" placeholder="WhatsApp / Mobile Number" required aria-label="Mobile Number" />
              <select class="form-input" name="configuration" aria-label="Configuration">
                <option value="2 BHK PLUS (₹1.45 Cr*)">2 BHK PLUS (₹1.45 Cr*)</option>
                <option value="3 BHK Luxury (₹1.95 Cr*)">3 BHK Luxury (₹1.95 Cr*)</option>
                <option value="4 / 4.5 BHK Sky Suite (₹2.75 Cr*)">4 / 4.5 BHK Sky Suite (₹2.75 Cr*)</option>
              </select>
              <button type="submit" class="btn-submit">Request Detailed Pricing &amp; Callback</button>
            </form>
          </div>
          <div class="card" style="margin-top: 20px; font-size: 12px;">
            <h3 style="font-size: 15px; margin: 0 0 8px 0;">MahaRERA Certifications</h3>
            <p style="margin: 0;">Phase 1: <strong>P52100052298</strong><br/>Phase 2: <strong>PR1261012502532</strong><br/>Partner: <strong>A031262401295</strong></p>
          </div>
        </aside>
      </div>

      <section class="cluster-links">
        <h2 style="font-family: 'Cormorant Garamond', serif; font-size: 24px; margin-top: 0;">Explore Complete Rohan Ekam Balewadi Ecosystem</h2>
        <p style="font-size: 14px; margin-bottom: 0;">
          <a href="/rohan-ekam-balewadi">Balewadi Overview</a> &bull;
          <a href="/rohan-ekam-balewadi/2-bhk">2 BHK Plans</a> &bull;
          <a href="/rohan-ekam-balewadi/3-bhk">3 BHK Plans</a> &bull;
          <a href="/rohan-ekam-balewadi/4-bhk">4 BHK Sky Suites</a> &bull;
          <a href="/rohan-ekam-balewadi/price-cost-sheet">2026 Cost Sheet</a> &bull;
          <a href="/rohan-ekam-balewadi/guides">All Balewadi Guides</a>
        </p>
      </section>

      <footer class="site-footer">
        <p>&copy; 2026 Rohan Ekam Balewadi Authorised Showcase. <a href="/privacy-policy">Privacy Policy</a> &bull; <a href="/terms">Terms</a> &bull; <a href="/disclaimer">Disclaimer</a></p>
      </footer>
    </main>
  </body>
</html>
"""


def update_guides_index() -> None:
    guides_path = "public/rohan-ekam-balewadi/guides.html"
    txt = open(guides_path, "r", encoding="utf-8").read()
    new_guides = [p for p in EXPANSION_PAGES if p["kind"] == "guide"]

    # 1. Update JSON-LD blogPost array cleanly
    ld_m = re.search(r'(<script type="application/ld\+json">\s*)(\{.*?\})(\s*</script>)', txt, re.S)
    if ld_m:
        data = json.loads(ld_m.group(2))
        for node in data.get("@graph", []):
            if node.get("@type") == "Blog":
                posts = node.get("blogPost", [])
                existing_urls = {bp.get("url") for bp in posts}
                for p in new_guides:
                    full_url = f"{BASE_URL}{p['route']}"
                    if full_url not in existing_urls:
                        posts.append({
                            "@type": "BlogPosting",
                            "headline": p["h1"],
                            "url": full_url,
                            "mainEntityOfPage": {"@type": "WebPage", "@id": full_url},
                            "description": p["desc"],
                            "datePublished": "2026-12-13T09:00:00+05:30",
                            "dateModified": NOW_ISO,
                        })
                node["blogPost"] = posts
        txt = txt[: ld_m.start(2)] + json.dumps(data, indent=2, ensure_ascii=False) + txt[ld_m.end(2) :]

    # 2. Add missing article cards to .articles-grid
    grid_end_m = re.search(r'(<div class="articles-grid">.*?)(</div>\s*</section>|</div>\s*<section)', txt, re.S)
    if grid_end_m:
        grid_body = grid_end_m.group(1)
        added_cards = []
        for p in new_guides:
            if p["route"] not in grid_body:
                added_cards.append(
                    f"""          <article class="article-card">
            <div>
              <span class="badge">{escape(p['badge'])}</span>
              <h3>{escape(p['h1'])}</h3>
              <p>{escape(p['desc'])}</p>
            </div>
            <a href="{p['route']}" class="btn-read">Read Complete Monograph &rarr;</a>
          </article>"""
                )
        if added_cards:
            txt = txt[: grid_end_m.end(1)] + "\n" + "\n".join(added_cards) + "\n        " + txt[grid_end_m.end(1) :]

    open(guides_path, "w", encoding="utf-8").write(txt)


def update_sitemap_and_llms() -> None:
    sm_path = "public/sitemap.xml"
    sm = open(sm_path, "r", encoding="utf-8").read()
    new_blocks = []
    for p in EXPANSION_PAGES:
        url = f"{BASE_URL}{p['route']}"
        if f"<loc>{url}</loc>" not in sm:
            prio = "0.90" if p["kind"] == "hub" else "0.85"
            new_blocks.append(
                f"""  <url>
    <loc>{url}</loc>
    <lastmod>{NOW_ISO}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>{prio}</priority>
  </url>"""
            )
    if new_blocks:
        sm = sm.replace("</urlset>", "\n".join(new_blocks) + "\n</urlset>", 1)
        open(sm_path, "w", encoding="utf-8").write(sm)

    # Update llms.txt & llms-full.txt
    for llms_path in ("public/llms.txt", "public/llms-full.txt"):
        txt = open(llms_path, "r", encoding="utf-8").read()
        additions = []
        for p in EXPANSION_PAGES:
            url = f"{BASE_URL}{p['route']}"
            if url not in txt:
                additions.append(f"- [{p['breadcrumb']}]({url}): {p['desc']}")
        if additions:
            txt = txt.rstrip() + "\n\n## Balewadi Ecosystem Deep-Dive Portals\n" + "\n".join(additions) + "\n"
            open(llms_path, "w", encoding="utf-8").write(txt)


def main() -> None:
    created = 0
    for p in EXPANSION_PAGES:
        os.makedirs(os.path.dirname(p["file"]), exist_ok=True)
        # Always re-render ecosystem expansion pages idempotently so template upgrades apply
        open(p["file"], "w", encoding="utf-8").write(render_page_html(p))
        created += 1
    update_guides_index()
    update_sitemap_and_llms()
    print(f"Balewadi Ecosystem Expansion: {created} new pages created, {len(EXPANSION_PAGES)} total ecosystem routes synced.")


if __name__ == "__main__":
    main()
