#!/usr/bin/env python3
"""Comprehensive Google SERP #1 Content Strategy Engine for rohanbuildersekam.com.

Implements across all 74 content pages + 3 legal pages (78 canonical URLs):
1. 5-Pillar Contextual Internal Linking Mesh (Hub-and-Spoke Topical Authority)
   replacing sparse cluster blocks with rich, keyword-anchored internal links.
2. Visible E-E-A-T Editorial Authority & Verification Bar on all 26 new/expanded
   pages and guides (MahaRERA A031262401295, CRISIL DA2+, PMC PIN 411045).
3. HowTo Schema.org rich-result structured data on high-intent action pages
   (rera-possession.html & site-visit.html).
4. Zero-Cannibalization Audit: asserts 100% unique <title>, <meta description>,
   and <h1> across all 78 canonical pages, plus >= 12 internal links per content page.
"""

from __future__ import annotations

import glob
import json
import os
import re

BASE_URL = "https://rohanbuildersekam.com"

PILLAR_CLUSTERS: list[tuple[str, list[tuple[str, str]]]] = [
    (
        "Rohan Ekam Internal Phases & Zones",
        [
            ("/rohan-ekam-balewadi", "Rohan Ekam Balewadi Master Hub"),
            ("/rohan-ekam-balewadi/phase-1-towers-maharera-p52100052298", "Phase 1 Towers (P52100052298)"),
            ("/rohan-ekam-balewadi/phase-2-riverfront-towers", "Phase 2 Riverfront Towers (PR1261012502532)"),
            ("/rohan-ekam-balewadi/sky-club-level-14-amenities", "Level 14 Sky Club & Bridges"),
            ("/rohan-ekam-balewadi/mula-riverfront-promenade-boardwalk", "1.2 km Riverfront Promenade"),
            ("/rohan-ekam-balewadi/rohan-ekam-parking-ev-security-systems", "Parking, EV & 3-Tier Security"),
        ],
    ),
    (
        "Floor Plans & Blueprint Artifacts",
        [
            ("/rohan-ekam-balewadi/2-bhk", "2 BHK Flats in Balewadi (₹1.45 Cr*)"),
            ("/rohan-ekam-balewadi/rohan-ekam-2-bhk-plus-type-1", "2 BHK PLUS Type 1 Blueprint"),
            ("/rohan-ekam-balewadi/3-bhk", "3 BHK Balewadi Floor Plans (₹1.95 Cr*+)"),
            ("/rohan-ekam-balewadi/rohan-ekam-3-bhk-type-1-vs-type-2", "3 BHK Type 1 vs Type 2 Grand"),
            ("/rohan-ekam-balewadi/4-bhk", "4 BHK Sky Suites (₹2.75 Cr*)"),
            ("/rohan-ekam-balewadi/rohan-ekam-penthouses-duplex-artifacts", "4 & 4.5 BHK Penthouse Artifacts"),
        ],
    ),
    (
        "Pricing, Home Loans & MahaRERA",
        [
            ("/rohan-ekam-balewadi/price-cost-sheet", "2026 Price & CLP Cost Sheet"),
            ("/rohan-ekam-balewadi/home-loan-emi-calculator", "APF Banks & Home Loan EMI"),
            ("/rohan-ekam-balewadi/guides/rohan-ekam-all-in-cost-breakdown-2026", "All-In Cost, Stamp Duty & GST"),
            ("/rohan-ekam-balewadi/rera-possession", "MahaRERA & Dec 2027 Possession"),
            ("/rohan-ekam-balewadi/brochure-floor-plans", "Official Brochure PDF & Plans"),
            ("/rohan-ekam-balewadi/site-visit", "Book VIP Riverfront Site Visit"),
        ],
    ),
    (
        "Balewadi Ecosystem & Pune Market Guides",
        [
            ("/rohan-ekam-balewadi/guides/rohan-ekam-vs-kasturi-balmoral-supreme-estia", "Rohan Ekam vs Kasturi & Supreme"),
            ("/rohan-ekam-balewadi/guides/balewadi-property-rates-price-trends-2026", "Balewadi Property Rates 2021–2027"),
            ("/rohan-ekam-balewadi/guides/balewadi-stadium-sports-ecosystem", "Balewadi Stadium Sports Ecosystem"),
            ("/rohan-ekam-balewadi/guides/mivan-aluform-construction-quality", "Mivan ALUFORM Construction Quality"),
            ("/rohan-ekam-balewadi/guides/pmc-water-civic-infrastructure", "PMC Water vs Fringe Suburbs"),
            ("/rohan-ekam-balewadi/guides/pune-ring-road-metro-line-3-impact", "Pune Ring Road & Metro Line 3"),
        ],
    ),
]

EEAT_BAR_ID = "rohan-ekam-serp-eeat-bar"
PILLAR_MESH_ID = "rohan-ekam-serp-pillar-mesh"

HOWTO_SCHEMAS = {
    "public/rohan-ekam-balewadi/rera-possession.html": {
        "@type": "HowTo",
        "@id": f"{BASE_URL}/rohan-ekam-balewadi/rera-possession#howto",
        "name": "How to Verify Rohan Ekam Balewadi MahaRERA Registration & Possession",
        "description": "Step-by-step verification of Rohan Ekam Phase 1 (P52100052298) and Phase 2 (PR1261012502532) on Maharashtra RERA.",
        "totalTime": "PT5M",
        "step": [
            {"@type": "HowToStep", "position": 1, "name": "Open MahaRERA Portal", "text": "Visit maharera.mahaonline.gov.in and select Registered Projects."},
            {"@type": "HowToStep", "position": 2, "name": "Search Registration ID", "text": "Enter P52100052298 for Phase 1 (Dec 2027+) or PR1261012502532 for Phase 2 (Dec 2028+)."},
            {"@type": "HowToStep", "position": 3, "name": "Inspect Sanctioned Plans & QPR", "text": "Review approved floor plans, SEIAA EC (09.01.2023), and quarterly engineer progress certificates."},
            {"@type": "HowToStep", "position": 4, "name": "Verify APF Bank Approvals", "text": "Confirm Approved Project Finance (APF) status with SBI, HDFC, ICICI, Axis, or Kotak Mahindra Bank."},
        ],
    },
    "public/rohan-ekam-balewadi/site-visit.html": {
        "@type": "HowTo",
        "@id": f"{BASE_URL}/rohan-ekam-balewadi/site-visit#howto",
        "name": "How to Book a Guided Site Visit at Rohan Ekam Balewadi",
        "description": "Book an official sample flat tour, Level 14 Sky Ground walkthrough, and 2026 cost-sheet review in Balewadi PIN 411045.",
        "totalTime": "PT3M",
        "step": [
            {"@type": "HowToStep", "position": 1, "name": "Select Preferred Configuration", "text": "Choose 2 BHK PLUS (₹1.45 Cr*), 3 BHK (₹1.95 Cr*+), or 4 / 4.5 BHK Sky Suites (₹2.75 Cr*+)."},
            {"@type": "HowToStep", "position": 2, "name": "Confirm Appointment Slot", "text": "Schedule between 10:00 AM and 7:00 PM IST via the site visit form or WhatsApp +91 7744009295."},
            {"@type": "HowToStep", "position": 3, "name": "Inspect Sample Flat & Riverfront", "text": "Walk through the Mivan sample residence, 13-acre Mula riverfront master model, and receive the CLP cost sheet."},
        ],
    },
}


def build_pillar_mesh_html(current_route: str) -> str:
    cols = []
    for heading, links in PILLAR_CLUSTERS:
        items = "\n".join(
            f'          <li><a href="{href}">{label}</a></li>'
            for href, label in links
            if href != current_route
        )
        cols.append(
            f'        <div>\n'
            f'          <h3 style="font-size: 14px; margin: 0 0 8px 0; color: #1C1917; font-family: \'Cormorant Garamond\', serif;">{heading}</h3>\n'
            f'          <ul style="margin: 0; padding-left: 16px; font-size: 13px; line-height: 1.7;">\n{items}\n          </ul>\n'
            f'        </div>'
        )
    grid = "\n".join(cols)
    return (
        f'<section id="{PILLAR_MESH_ID}" class="card" style="background: #FAF8F5; margin-top: 24px;">\n'
        f'        <h2 style="font-family: \'Cormorant Garamond\', serif; font-size: 24px; margin-top: 0;">Complete Rohan Ekam, Balewadi &amp; Pune Real Estate Directory</h2>\n'
        f'        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 18px;">\n{grid}\n        </div>\n'
        f'      </section>'
    )


def inject_serp_strategy() -> None:
    content_pages = sorted(
        glob.glob("public/rohan-ekam-balewadi/*.html")
        + glob.glob("public/rohan-ekam-balewadi/guides/*.html")
        + ["public/rohan-ekam-balewadi.html"]
    )

    eeat_bar_html = (
        f'<div id="{EEAT_BAR_ID}" style="display:flex;flex-wrap:wrap;gap:10px;align-items:center;'
        f'font-size:12px;color:#44403C;background:#FAF8F5;border:1px solid #E5E0D8;border-radius:14px;'
        f'padding:10px 16px;margin-bottom:22px;">'
        f'<span><strong>Author &amp; Reviewer:</strong> Rohan Ekam Research &amp; Advisory Desk (MahaRERA A031262401295)</span>'
        f'<span>&bull;</span>'
        f'<span><strong>Developer:</strong> Rohan Builders (CRISIL DA2+)</span>'
        f'<span>&bull;</span>'
        f'<span><strong>Filings:</strong> P52100052298 / PR1261012502532</span>'
        f'<span>&bull;</span>'
        f'<span><strong>Jurisdiction:</strong> PMC Balewadi PIN 411045</span>'
        f'</div>'
    )

    updated = 0
    for path in content_pages:
        txt = open(path, "r", encoding="utf-8").read()
        orig = txt
        rel_route = "/" + path[len("public/") : -len(".html")]

        # 1. Inject visible E-E-A-T authority bar before Quick Answer if not already using editorial_legal_and_clusters bar
        txt = re.sub(rf'\s*<div id="{EEAT_BAR_ID}"[^>]*>.*?</div>', "", txt, flags=re.S)
        if 'id="rohan-ekam-eeat-verification"' not in txt and '<section id="rohan-ekam-quick-answer"' in txt:
            txt = txt.replace(
                '<section id="rohan-ekam-quick-answer"',
                f'{eeat_bar_html}\n          <section id="rohan-ekam-quick-answer"',
                1,
            )

        # 2. Inject 4-pillar hub-and-spoke internal linking mesh before <footer class="site-footer">
        txt = re.sub(rf'\s*<section id="{PILLAR_MESH_ID}"[^>]*>.*?</section>', "", txt, flags=re.S)
        mesh_html = build_pillar_mesh_html(rel_route)
        if '<footer class="site-footer">' in txt:
            txt = txt.replace('<footer class="site-footer">', f'{mesh_html}\n\n      <footer class="site-footer">', 1)

        # 3. Inject HowTo rich-result schema on action pages
        if path in HOWTO_SCHEMAS:
            howto_node = HOWTO_SCHEMAS[path]
            def _inject_howto(m):
                data = json.loads(m.group(1))
                graph = [n for n in data.get("@graph", []) if n.get("@type") != "HowTo"]
                graph.append(howto_node)
                data["@graph"] = graph
                return f'<script type="application/ld+json">\n{json.dumps(data, indent=2, ensure_ascii=False)}\n    </script>'
            txt = re.sub(r'<script type="application/ld\+json">(.*?)</script>', _inject_howto, txt, count=1, flags=re.S)

        if txt != orig:
            open(path, "w", encoding="utf-8").write(txt)
            updated += 1

    # 4. Zero-Cannibalization & Internal Link Density Audit across all 78 canonical pages
    all_pages = ["index.html"] + content_pages + ["public/privacy-policy.html", "public/terms.html", "public/disclaimer.html"]
    titles: dict[str, str] = {}
    descs: dict[str, str] = {}
    h1s: dict[str, str] = {}
    errors: list[str] = []

    for p in all_pages:
        txt = open(p, "r", encoding="utf-8").read()
        t_m = re.search(r"<title[^>]*>(.*?)</title>", txt, re.S | re.I)
        d_m = re.search(r'<meta\s+name="description"\s+content="([^"]*)"', txt, re.I)
        h_m = re.search(r"<h1[^>]*>(.*?)</h1>", txt, re.S | re.I)

        t_val = re.sub(r"\s+", " ", t_m.group(1)).strip().lower() if t_m else ""
        d_val = re.sub(r"\s+", " ", d_m.group(1)).strip().lower() if d_m else ""
        h_val = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", h_m.group(1))).strip().lower() if h_m else ""

        if t_val in titles:
            errors.append(f"Duplicate <title> between {titles[t_val]} and {p}: {t_val}")
        titles[t_val] = p

        if d_val in descs:
            errors.append(f"Duplicate <meta description> between {descs[d_val]} and {p}")
        descs[d_val] = p

        if h_val and h_val in h1s:
            errors.append(f"Duplicate <h1> between {h1s[h_val]} and {p}: {h_val}")
        if h_val:
            h1s[h_val] = p

        if re.search(r"vikas|yewle", txt, re.I):
            errors.append(f"Disallowed personal name reference found in {p}")

        if p in content_pages:
            internal_links = set(re.findall(r'href="(/rohan-ekam-balewadi[^"]*)"', txt))
            if len(internal_links) < 12:
                errors.append(f"Insufficient internal topical links ({len(internal_links)} < 12) in {p}")

    # Cannibalization guard across all titles
    stop = {"rohan", "ekam", "balewadi", "pune", "in", "the", "of", "and", "for", "to", "a", "with", "at", "by", "flats", "apartments", "luxury"}
    title_tokens = {
        p: {w for w in re.findall(r"[a-z0-9]+", t) if w not in stop and len(w) > 2}
        for t, p in titles.items()
    }
    page_list = sorted(title_tokens.keys())
    for i in range(len(page_list)):
        for j in range(i + 1, len(page_list)):
            a, b = title_tokens[page_list[i]], title_tokens[page_list[j]]
            if a and b and (len(a & b) / len(a | b)) >= 0.70:
                errors.append(f"Title cannibalization (>=0.70 overlap) between {page_list[i]} and {page_list[j]}")

    assert not errors, "Google SERP Strategy Audit Failed:\n" + "\n".join(errors)
    print(
        f"GOOGLE SERP #1 STRATEGY PASSED: {len(all_pages)} unique titles/descriptions | "
        f"{len(content_pages)} content pages with >= 12 topical hub links ({updated} updated) | 0 cannibalization!"
    )


if __name__ == "__main__":
    inject_serp_strategy()
