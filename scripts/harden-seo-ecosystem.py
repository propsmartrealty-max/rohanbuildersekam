#!/usr/bin/env python3
"""
Harden the Rohan Ekam Balewadi & Rohan Builders Pune SEO ecosystem.

Upgrades metadata, H1 hierarchy, factual content depth, JSON-LD entity graphs,
new amenities/comparison pillar pages, sitewide keyword-rich internal linking,
and XML/RSS/LLM/ARD manifests with canonical non-trailing-slash URLs.
"""

import glob
import json
import os
import re
from html import escape

BASE_URL = "https://rohanbuildersekam.com"
NOW_ISO = "2026-11-28T21:30:00+05:30"

SITEWIDE_ECOSYSTEM_HTML = """
        <h2>Explore Complete Rohan Ekam &amp; Rohan Builders Ecosystem</h2>
        <div class="cluster-pills">
          <a href="/" class="cluster-pill">Rohan Ekam Balewadi Showcase</a>
          <a href="/2-bhk-flats-in-balewadi" class="cluster-pill">Rohan Ekam 2 BHK Price &amp; Plan</a>
          <a href="/3-bhk-flats-in-balewadi" class="cluster-pill">Rohan Ekam 3 BHK Floor Plans</a>
          <a href="/4-bhk-flats-in-balewadi" class="cluster-pill">Rohan Ekam 4 BHK Sky Suites</a>
          <a href="/price-and-cost-sheet" class="cluster-pill">Rohan Ekam Price &amp; Cost Sheet</a>
          <a href="/rohan-ekam-brochure-floor-plans" class="cluster-pill">Rohan Ekam Brochure PDF &amp; Plans</a>
          <a href="/rohan-ekam-possession-reviews-rera" class="cluster-pill">Rohan Ekam RERA &amp; Possession Date</a>
          <a href="/rohan-ekam-amenities-specifications" class="cluster-pill">Rohan Ekam Amenities &amp; Specs</a>
          <a href="/rohan-ekam-comparison-pros-cons" class="cluster-pill">Rohan Ekam Comparison &amp; Reviews</a>
          <a href="/rohan-ekam-videos-sample-flat-updates" class="cluster-pill">Rohan Ekam Sample Flat &amp; Videos</a>
          <a href="/location-balewadi-high-street" class="cluster-pill">Rohan Ekam Balewadi Address &amp; Map</a>
          <a href="/rohan-builders-pune-projects" class="cluster-pill">Rohan Builders Pune Projects</a>
          <a href="/flats-in-balewadi" class="cluster-pill">Flats in Balewadi Pune</a>
          <a href="/luxury-flats-in-baner-balewadi" class="cluster-pill">Luxury Flats in Baner Balewadi</a>
          <a href="/riverfront-flats-in-pune" class="cluster-pill">Riverfront Flats in Pune</a>
          <a href="/flats-in-baner" class="cluster-pill">Luxury Flats in Baner Pune</a>
          <a href="/flats-in-baner-pashan-link-road" class="cluster-pill">Flats in Baner Pashan Link Road</a>
          <a href="/flats-near-hinjawadi-it-park" class="cluster-pill">Flats Near Hinjawadi IT Park</a>
          <a href="/flats-in-mahalunge-pune" class="cluster-pill">Flats Near Mahalunge Pune</a>
          <a href="/flats-near-balewadi-stadium-wakad-aundh" class="cluster-pill">Flats Near Stadium, Wakad &amp; Aundh</a>
          <a href="/new-launch-projects-in-balewadi-baner" class="cluster-pill">New Launch Balewadi–Baner</a>
          <a href="/pune-luxury-real-estate" class="cluster-pill">Pune Luxury Real Estate 2026</a>
          <a href="/blog" class="cluster-pill">Pune Real Estate Research Blog</a>
          <a href="/blog/top-luxury-projects-baner-balewadi" class="cluster-pill">Baner-Balewadi Projects Benchmark</a>
          <a href="/blog/baner-vs-balewadi-real-estate-investment-comparison" class="cluster-pill">Baner vs Balewadi Investment ROI</a>
          <a href="/blog/pune-real-estate-west-vs-east-market-analysis" class="cluster-pill">West vs East Pune Market Guide</a>
          <a href="/blog/pune-real-estate-stamp-duty-taxes-rera-guide" class="cluster-pill">Pune Stamp Duty &amp; MahaRERA Guide</a>
          <a href="/blog/ground-floor-in-the-sky-architectural-monograph" class="cluster-pill">Level 14 Ground Floor in the Sky</a>
          <a href="/blog/rohan-plus-homes-design-science-cross-ventilation" class="cluster-pill">Rohan PLUS Homes Design Science</a>
          <a href="/blog/why-balewadi-is-pune-top-luxury-real-estate-hub" class="cluster-pill">Why Balewadi is #1 Luxury Hub</a>
          <a href="/blog/balewadi-high-street-metro-line-3-connectivity-boom" class="cluster-pill">Balewadi High Street &amp; Metro Line 3</a>
          <a href="/blog/2-bhk-3-bhk-4-bhk-carpet-area-price-comparison-balewadi" class="cluster-pill">2, 3 &amp; 4 BHK Carpet Area Guide</a>
          <a href="/blog/nri-real-estate-investment-guide-pune-balewadi" class="cluster-pill">NRI Guide to Balewadi Pune</a>
          <a href="/blog/pune-luxury-real-estate-market-trends-2026-2027" class="cluster-pill">Pune Luxury Trends 2026–2027</a>
          <a href="/blog/luxury-penthouses-sky-villas-baner-balewadi" class="cluster-pill">Luxury Penthouses &amp; Sky Villas</a>
        </div>
""".strip()

DEVELOPER_ORG_NODE = {
    "@type": "Organization",
    "@id": f"{BASE_URL}/#developer",
    "name": "Rohan Builders (India) Pvt. Ltd.",
    "alternateName": [
        "Rohan Builders",
        "Rohan Builders Pune",
        "Rohan Builders Balewadi",
        "Rohan Builders Projects Pune",
        "Rohan Group Pune",
    ],
    "url": "https://rohanbuilders.com",
    "foundingDate": "1993",
    "description": (
        "CRISIL DA2+ rated Pune and Bengaluru real estate developer founded in 1993 with 30+ years "
        "of engineering excellence, 15+ million sq.ft delivered, creators of PLUS Homes, and promoter "
        "of flagship Rohan Ekam in Balewadi, Pune."
    ),
    "address": {
        "@type": "PostalAddress",
        "streetAddress": "1 Modibaug, Commercial Building, Ganeshkhind Road, Shivaji Nagar",
        "addressLocality": "Pune",
        "addressRegion": "Maharashtra",
        "postalCode": "411016",
        "addressCountry": "IN",
    },
    "sameAs": [
        "https://rohanbuilders.com",
        "https://www.linkedin.com/company/rohan-builders-india-pvt-ltd/",
        "https://www.instagram.com/rohan_builders/",
        "https://www.youtube.com/@RohanBuilders",
        "https://maharera.mahaonline.gov.in",
    ],
}

SHARED_APARTMENT_FIELDS = {
    "additionalType": "https://schema.org/Residence",
    "name": "Rohan Ekam",
    "alternateName": [
        "Rohan Ekam Balewadi",
        "Rohan Ekam Pune",
        "Rohan Ekam Balewadi Pune",
        "Rohan Ekam by Rohan Builders",
        "Rohan Builders Ekam",
        "Rohan Builders Ekam Balewadi",
        "Rohan Ekam Double Ground Delight",
    ],
    "brand": {"@type": "Brand", "name": "Rohan Builders"},
    "developer": {"@id": f"{BASE_URL}/#developer"},
    "architect": {
        "@type": "Person",
        "name": "Ar. Sanjay Mohe",
        "affiliation": {"@type": "Organization", "name": "Mindspace Architects"},
    },
    "identifier": [
        {"@type": "PropertyValue", "name": "MahaRERA Phase 1", "value": "P52100052298"},
        {"@type": "PropertyValue", "name": "MahaRERA Phase 2", "value": "PR1261012502532"},
        {"@type": "PropertyValue", "name": "Channel Partner MahaRERA", "value": "A031262401295"},
        {"@type": "PropertyValue", "name": "Postal Code", "value": "411045"},
    ],
}


def set_meta(html: str, title: str, desc: str, keywords: str | None = None) -> str:
    safe_title = title.replace("&amp;", "&").replace("&", "&amp;")
    safe_desc = desc.replace("&amp;", "&").replace("&", "&amp;")
    html = re.sub(r"<title>.*?</title>", f"<title>{safe_title}</title>", html, count=1, flags=re.S)
    html = re.sub(
        r'<meta\s+name="description"\s+content="[^"]*"\s*/?>',
        f'<meta name="description" content="{safe_desc}" />',
        html,
        count=1,
        flags=re.I,
    )
    if keywords:
        safe_kw = keywords.replace("&amp;", "&").replace("&", "&amp;")
        html = re.sub(
            r'<meta\s+name="keywords"\s+content="[^"]*"\s*/?>',
            f'<meta name="keywords" content="{safe_kw}" />',
            html,
            count=1,
            flags=re.I,
        )
    for attr_name in ("og:title", "twitter:title"):
        attr_key = "property" if attr_name.startswith("og:") else "name"
        html = re.sub(
            rf'<meta\s+{attr_key}="{attr_name}"\s+content="[^"]*"\s*/?>',
            f'<meta {attr_key}="{attr_name}" content="{safe_title}" />',
            html,
            count=1,
            flags=re.I,
        )
    for attr_name in ("og:description", "twitter:description"):
        attr_key = "property" if attr_name.startswith("og:") else "name"
        html = re.sub(
            rf'<meta\s+{attr_key}="{attr_name}"\s+content="[^"]*"\s*/?>',
            f'<meta {attr_key}="{attr_name}" content="{safe_desc}" />',
            html,
            count=1,
            flags=re.I,
        )
    return html


def set_h1_and_lead(html: str, h1_text: str, lead_html: str | None = None) -> str:
    html = re.sub(r"<h1>.*?</h1>", f"<h1>{h1_text}</h1>", html, count=1, flags=re.S)
    if lead_html:
        html = re.sub(
            r'<p class="lead">.*?</p>',
            f'<p class="lead">{lead_html}</p>',
            html,
            count=1,
            flags=re.S,
        )
    return html


def update_cluster_links(html: str) -> str:
    m = re.search(r'<(div|section)\s+class="cluster-links">', html)
    if not m:
        return html
    tag = m.group(1)
    start = m.start()
    depth = 0
    end = -1
    for tok in re.finditer(rf"<{tag}\b|</{tag}>", html[start:]):
        if tok.group(0).startswith(f"<{tag}"):
            depth += 1
        else:
            depth -= 1
            if depth == 0:
                end = start + tok.end()
                break
    if end == -1:
        return html
    replacement = f'<{tag} class="cluster-links">\n{SITEWIDE_ECOSYSTEM_HTML}\n      </{tag}>'
    return html[:start] + replacement + html[end:]


def update_json_ld(html: str, mutator=None) -> str:
    m = re.search(r'(<script type="application/ld\+json">\s*)(\{.*?\})(\s*</script>)', html, re.S)
    if not m:
        return html
    data = json.loads(m.group(2))
    graph = data.get("@graph", [])
    has_dev = any(node.get("@id") == f"{BASE_URL}/#developer" for node in graph)
    for node in graph:
        ntype = node.get("@type")
        if ntype == "WebPage":
            node["dateModified"] = NOW_ISO
        elif ntype == "BlogPosting":
            node["dateModified"] = NOW_ISO
        elif ntype == "ApartmentComplex":
            for k, v in SHARED_APARTMENT_FIELDS.items():
                node[k] = v
    if not has_dev and any(n.get("@type") == "ApartmentComplex" for n in graph):
        graph.append(DEVELOPER_ORG_NODE)
    if mutator:
        mutator(graph)
    new_json = json.dumps(data, indent=2, ensure_ascii=False)
    return html[: m.start(2)] + new_json + html[m.end(2) :]


def find_enclosing_div(html: str, marker: str) -> tuple[int, int] | None:
    """Return (start, end) character span of the nearest parent <div> enclosing marker."""
    m_pos = html.find(marker)
    if m_pos == -1:
        return None
    # Walk backwards tracking closing/opening div depth to locate enclosing <div
    opens = [m.start() for m in re.finditer(r"<div\b", html[:m_pos])]
    for start in reversed(opens):
        depth = 0
        pos = start
        for tag in re.finditer(r"<div\b|</div>", html[start:]):
            if tag.group(0).startswith("<div"):
                depth += 1
            else:
                depth -= 1
                if depth == 0:
                    end = start + tag.end()
                    if end > m_pos:
                        return (start, end)
                    break
    return None


def set_faqs(html: str, faqs: list[tuple[str, str]]) -> str:
    faq_cards = "\n          ".join(
        f'<div class="faq-item"><div class="faq-question">{escape(q)}</div>'
        f'<div class="faq-answer">{escape(a)}</div></div>'
        for q, a in faqs
    )
    span = find_enclosing_div(html, "<h2>Frequently Asked Questions</h2>")
    if span:
        new_card = (
            '<div class="card">\n'
            '        <h2>Frequently Asked Questions</h2>\n'
            f'        {faq_cards}\n'
            '      </div>'
        )
        html = html[: span[0]] + new_card + html[span[1] :]

    def mut(graph):
        for node in graph:
            if node.get("@type") == "FAQPage":
                node["mainEntity"] = [
                    {
                        "@type": "Question",
                        "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a},
                    }
                    for q, a in faqs
                ]

    return update_json_ld(html, mut)


def replace_main_cards(html: str, body_cards_html: str) -> str:
    # Replace the first .card block inside .grid-2 cleanly via balanced div matching
    grid_pos = html.find('<div class="grid-2">')
    if grid_pos == -1:
        return html
    first_card = html.find('<div class="card">', grid_pos)
    if first_card == -1:
        return html
    # Start marker inside the card (past "<div") so the nearest enclosing <div> is the card itself
    span = find_enclosing_div(html, html[first_card + 6 : first_card + 90])
    if span:
        return html[: span[0]] + body_cards_html.strip() + html[span[1] :]
    return html


def upgrade_rohan_builders_projects():
    path = "public/rohan-builders-pune-projects.html"
    with open(path, "r", encoding="utf-8") as f:
        html = f.read()

    title = "Rohan Builders Pune Projects | Rohan Ekam Balewadi Flagship"
    desc = (
        "Complete directory of CRISIL DA2+ Rohan Builders projects in Pune: ongoing Rohan Ekam "
        "Balewadi, Nidita, Harita, Viti & delivered Mithila, Leher, Garima, Ishan →"
    )
    keywords = (
        "rohan builders pune, rohan builders projects in pune, rohan builders balewadi, "
        "rohan builders ongoing projects pune, rohan builders completed projects pune, "
        "rohan ekam rohan builders, rohan nidita hinjawadi, rohan harita tathawade, "
        "rohan viti wakad, rohan saroha bhugaon, rohan abhilasha wagholi, rohan ananta tathawade, "
        "rohan mithila viman nagar, rohan leher baner, rohan tarang wakad, rohan garima model colony, "
        "rohan ishan bavdhan, rohan plus homes, rohan builders crisil da2+"
    )
    h1 = "Rohan Builders Pune Projects — Flagship Rohan Ekam Balewadi &amp; Full Portfolio"
    lead = (
        "Founded in 1993 and rated <strong>CRISIL DA2+</strong>, <strong>Rohan Builders (India) Pvt. Ltd.</strong> "
        "has delivered over 15 million sq.ft across Pune, Bengaluru, and Mumbai for 20,000+ families. "
        "Explore every ongoing and completed Rohan Builders project in Pune — anchored by their crown jewel "
        "<a href='/'>Rohan Ekam in Balewadi</a> along the Mula Riverfront."
    )

    body_html = """
          <div class="card">
            <h2>The Rohan Builders Legacy: Engineering-Led Real Estate Since 1993</h2>
            <p>Unlike real estate promoters that outsource structural execution, <strong>Rohan Builders</strong> is an engineering-first organization with deep civil infrastructure roots across India. That technical discipline translates into in-house structural design, crisp construction tolerances, patented <em>Rohan PLUS Homes</em> ventilation engineering, and enduring resale demand across Pune.</p>

            <h3>Ongoing &amp; Under-Construction Rohan Builders Projects in Pune</h3>
            <table class="spec-table">
              <thead>
                <tr>
                  <th>Project Name</th>
                  <th>Micro-Market (Pune)</th>
                  <th>Configurations</th>
                  <th>Highlights &amp; Positioning</th>
                </tr>
              </thead>
              <tbody>
                <tr>
                  <td><strong><a href="/">Rohan Ekam</a> (Flagship)</strong></td>
                  <td>Balewadi (Mula Riverfront, PMC)</td>
                  <td>2, 3, 4 &amp; 4.5 BHK Sky Suites</td>
                  <td>13 riverfront acres, 9 towers (G+32), Level 14 Ground Floor in the Sky by Ar. Sanjay Mohe. MahaRERA: P52100052298 / PR1261012502532. From ₹1.45 Cr*.</td>
                </tr>
                <tr>
                  <td><strong>Rohan Nidita</strong></td>
                  <td>Hinjawadi Phase 1</td>
                  <td>2 &amp; 3 BHK Apartments</td>
                  <td>Compact IT-hub homes next to Rajiv Gandhi Infotech Park Phase 1 for daily walk-to-work tech professionals.</td>
                </tr>
                <tr>
                  <td><strong>Rohan Harita</strong></td>
                  <td>Tathawade, PCMC</td>
                  <td>1, 2, 2.5, 3 &amp; 4 BHK Homes</td>
                  <td>Biophilic forest-inspired gated community along the Mumbai–Pune highway belt in Tathawade.</td>
                </tr>
                <tr>
                  <td><strong>Rohan Viti</strong></td>
                  <td>Wakad, West Pune</td>
                  <td>2, 3 &amp; 4 BHK Residences</td>
                  <td>Boutique urban family residences in Wakad close to Phoenix Mall of the Millennium and NH-48.</td>
                </tr>
                <tr>
                  <td><strong>Rohan Saroha</strong></td>
                  <td>Bhugaon, West Pune</td>
                  <td>2 &amp; 3 BHK Residences</td>
                  <td>Hillside residential enclave along Paud Road near Bavdhan–Kothrud bypass corridors.</td>
                </tr>
                <tr>
                  <td><strong>Rohan Ananta</strong></td>
                  <td>Tathawade, Pune</td>
                  <td>1 &amp; 2 BHK Homes</td>
                  <td>Multi-phase thriving community opposite JSPM campus near Wakad and Hinjawadi connector.</td>
                </tr>
                <tr>
                  <td><strong>Rohan Abhilasha</strong></td>
                  <td>Lohegaon–Wagholi, East Pune</td>
                  <td>1, 2 &amp; 3 BHK Apartments</td>
                  <td>Expansive township ecosystem serving Kharadi, Viman Nagar, and Pune Airport employment corridors.</td>
                </tr>
              </tbody>
            </table>

            <h3>Delivered &amp; Iconic Completed Rohan Builders Landmarks in Pune</h3>
            <table class="spec-table">
              <thead>
                <tr>
                  <th>Completed Landmark</th>
                  <th>Pune Location</th>
                  <th>Legacy Reputation</th>
                </tr>
              </thead>
              <tbody>
                <tr>
                  <td><strong>Rohan Mithila</strong></td>
                  <td>Viman Nagar</td>
                  <td>Benchmark luxury gated development celebrated for expansive landscaped courts and airport proximity.</td>
                </tr>
                <tr>
                  <td><strong>Rohan Leher (I, II &amp; III)</strong></td>
                  <td>Baner</td>
                  <td>Pioneering West Pune community introducing PLUS Homes principles near Balewadi &amp; Pancard Club Road.</td>
                </tr>
                <tr>
                  <td><strong>Rohan Tarang</strong></td>
                  <td>Wakad, West Pune</td>
                  <td>Well-established multi-storey residential community known for durable construction and livability.</td>
                </tr>
                <tr>
                  <td><strong>Rohan Garima</strong></td>
                  <td>Model Colony / Gokhale Nagar</td>
                  <td>Sought-after central Pune 2 &amp; 3 BHK address off Senapati Bapat (S.B.) Road.</td>
                </tr>
                <tr>
                  <td><strong>Rohan Ishan</strong></td>
                  <td>Bavdhan, Pune</td>
                  <td>Delivered 2 &amp; 3 BHK residential enclave near NDA hills and Chandni Chowk highway corridor.</td>
                </tr>
                <tr>
                  <td><strong>Rohan Prathama &amp; Ipsita</strong></td>
                  <td>Hinjawadi Phase 1</td>
                  <td>High-occupancy delivered communities powering corporate rental demand across Hinjawadi IT Park.</td>
                </tr>
              </tbody>
            </table>

            <h3>Why Rohan Ekam Balewadi Is the Crowning Jewel of Rohan Builders Pune</h3>
            <p>While Rohan Builders serves diverse Pune price segments from Wagholi and Tathawade to Hinjawadi, <strong>Rohan Ekam in Balewadi (PIN 411045)</strong> is the developer's marquee luxury flagship inside Pune Municipal Corporation (PMC) limits. Combining a rare <strong>13-acre Mula Riverfront parcel</strong> with Ar. Sanjay Mohe's <strong>Level 14 Ground Floor in the Sky</strong>, it bridges three decades of delivered trust (<a href="/rohan-ekam-possession-reviews-rera">MahaRERA P52100052298</a>) with West Pune's highest-appreciating riverfront corridor.</p>
            <ul>
              <li>Review detailed unit pricing on our <a href="/price-and-cost-sheet">Rohan Ekam Price &amp; Cost Sheet (₹1.45 Cr* – ₹3.10 Cr*)</a>.</li>
              <li>Inspect room sizes on <a href="/rohan-ekam-brochure-floor-plans">Rohan Ekam Brochure PDF &amp; Floor Plans</a>.</li>
              <li>Compare <a href="/rohan-ekam-comparison-pros-cons">Rohan Ekam vs Rohan Nidita, Harita &amp; Baner Peers</a> before booking a visit.</li>
            </ul>
          </div>
    """

    faqs = [
        (
            "What are Rohan Builders ongoing residential projects in Pune in 2026?",
            "Rohan Builders' active Pune residential portfolio is led by flagship Rohan Ekam in Balewadi (2, 3, 4 & 4.5 BHK riverfront homes), alongside Rohan Nidita in Hinjawadi Phase 1, Rohan Harita and Rohan Ananta in Tathawade, Rohan Viti in Wakad, Rohan Saroha in Bhugaon, and Rohan Abhilasha in Wagholi.",
        ),
        (
            "What are famous completed Rohan Builders projects in Pune like Rohan Mithila, Leher, Garima, and Ishan?",
            "Delivered Rohan Builders landmarks in Pune include Rohan Mithila (Viman Nagar), Rohan Leher I/II/III (Baner), Rohan Tarang (Wakad), Rohan Garima (Model Colony near S.B. Road), Rohan Ishan (Bavdhan), and Rohan Prathama & Ipsita (Hinjawadi Phase 1).",
        ),
        (
            "Why choose flagship Rohan Ekam Balewadi over Rohan Nidita, Harita, or Viti?",
            "Rohan Ekam in Balewadi sits inside Pune Municipal Corporation (PMC) limits behind Balewadi High Street on 13 contiguous Mula riverfront acres, engineered by Ar. Sanjay Mohe with India's first Level 14 Ground Floor in the Sky and larger luxury carpet plates (850–2,300 sq.ft.).",
        ),
        (
            "What is Rohan Builders' CRISIL rating and Pune head office address?",
            "Rohan Builders (India) Pvt. Ltd. holds a CRISIL DA2+ developer rating (among top real estate quality benchmarks in India), with corporate offices at 1 Modibaug, Commercial Building, Ganeshkhind Road, Shivaji Nagar, Pune 411016.",
        ),
        (
            "What is the MahaRERA number for Rohan Ekam Balewadi?",
            "Rohan Ekam MahaRERA registration numbers are P52100052298 (Phase 1) and PR1261012502532 (Phase 2), verifiable at maharera.mahaonline.gov.in.",
        ),
        (
            "How do I contact Rohan Builders sales advisory desk for Rohan Ekam site visits and cost sheets?",
            "Connect directly with authorized MahaRERA Channel Partner Propsmart Realty (A031262401295) via WhatsApp at +91 774409295 or email propsmartrealty@gmail.com.",
        ),
    ]

    def mut(graph):
        # Remove previous ItemList if rerunning cleanly, then add fresh portfolio ItemList
        graph[:] = [n for n in graph if n.get("@type") != "ItemList"]
        graph.append(
            {
                "@type": "ItemList",
                "@id": f"{BASE_URL}/rohan-builders-pune-projects#portfolio",
                "name": "Rohan Builders Pune Residential Projects",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Rohan Ekam Balewadi (Flagship)", "url": f"{BASE_URL}/"},
                    {"@type": "ListItem", "position": 2, "name": "Rohan Nidita Hinjawadi Phase 1"},
                    {"@type": "ListItem", "position": 3, "name": "Rohan Harita Tathawade"},
                    {"@type": "ListItem", "position": 4, "name": "Rohan Viti Wakad"},
                    {"@type": "ListItem", "position": 5, "name": "Rohan Saroha Bhugaon"},
                    {"@type": "ListItem", "position": 6, "name": "Rohan Ananta Tathawade"},
                    {"@type": "ListItem", "position": 7, "name": "Rohan Abhilasha Wagholi"},
                    {"@type": "ListItem", "position": 8, "name": "Rohan Mithila Viman Nagar"},
                    {"@type": "ListItem", "position": 9, "name": "Rohan Leher Baner"},
                    {"@type": "ListItem", "position": 10, "name": "Rohan Tarang Wakad"},
                    {"@type": "ListItem", "position": 11, "name": "Rohan Garima Model Colony"},
                    {"@type": "ListItem", "position": 12, "name": "Rohan Ishan Bavdhan"},
                ],
            }
        )

    html = set_meta(html, title, desc, keywords)
    html = set_h1_and_lead(html, h1, lead)
    html = replace_main_cards(html, body_html)
    html = set_faqs(html, faqs)
    html = update_json_ld(html, mut)
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Upgraded {path}")


def upgrade_existing_core_clusters():
    # Targeted deep enhancements for key high-intent Rohan Ekam pages
    specs = [
        {
            "path": "public/rohan-ekam-brochure-floor-plans.html",
            "title": "Rohan Ekam Brochure PDF & Floor Plans | Rohan Builders",
            "desc": "Download official Rohan Ekam Balewadi Brochure PDF, 13-acre master plan, G+32 tower details & 2, 3, 4 & 4.5 BHK carpet area floor plans →",
            "keywords": "rohan ekam brochure, rohan ekam brochure pdf download, rohan ekam floor plan, rohan ekam master plan, rohan ekam tower plan, rohan ekam 2 bhk floor plan, rohan ekam 3 bhk type 1 type 2 floor plan, rohan ekam 4 bhk penthouse plan, rohan plus homes carpet area",
            "h1": "Rohan Ekam Balewadi Brochure PDF, Master Plan & Floor Plans",
            "extra_block": """
            <h3>All 6 Floor Plan Typologies &amp; Double Ground Master Planning</h3>
            <p>Across <strong>13 contiguous riverfront acres</strong> and <strong>9 high-rise towers (up to G+32 storeys)</strong>, Ar. Sanjay Mohe oriented residential plates along the natural bend of the Mula River. Unlike stacked linear towers, <strong>Rohan Ekam floor plans</strong> employ staggered corner placements so daylight penetrates kitchen, dining, and bedrooms from multiple directions while maintaining total inter-apartment privacy.</p>
            <table class="spec-table">
              <thead>
                <tr><th>Plan Variant</th><th>RERA Carpet Area</th><th>Indicative Base Price*</th><th>Signature Layout Highlights</th></tr>
              </thead>
              <tbody>
                <tr><td><a href="/2-bhk-flats-in-balewadi">Typical 2 BHK</a></td><td>850 – 950 sq.ft.</td><td>₹1.45 Cr*</td><td>21'0&quot; × 12'6&quot; living-dining, zero internal corridor loss, river deck &amp; dry utility</td></tr>
                <tr><td><a href="/3-bhk-flats-in-balewadi">Typical 3 BHK (Type 1)</a></td><td>1,150 – 1,280 sq.ft.</td><td>₹1.95 Cr*</td><td>24'6&quot; × 13'0&quot; living, ensuite 2nd bedroom, walk-in wardrobe niche</td></tr>
                <tr><td><a href="/3-bhk-flats-in-balewadi">Typical 3 BHK (Type 2)</a></td><td>1,320 – 1,450 sq.ft.</td><td>₹2.15 Cr*</td><td>26'4&quot; × 13'6&quot; grand salon, dual balconies along river breeze</td></tr>
                <tr><td><a href="/3-bhk-flats-in-balewadi">Typical 3 BHK (Type 3 Corner)</a></td><td>1,380 – 1,480 sq.ft.</td><td>₹2.25 Cr*</td><td>Three-side open layout with 15'0&quot; × 6'6&quot; private riverfront terrace</td></tr>
                <tr><td><a href="/4-bhk-flats-in-balewadi">4 BHK Sky Suite</a></td><td>1,950 – 2,150 sq.ft.</td><td>₹2.75 Cr*</td><td>31'6&quot; × 15'0&quot; formal salon, double-height option &amp; dual observation decks</td></tr>
                <tr><td><a href="/4-bhk-flats-in-balewadi">4.5 BHK Presidential Suite</a></td><td>2,158 – 2,300 sq.ft.</td><td>₹3.10 Cr*</td><td>34'0&quot; × 16'0&quot; banquet salon, 26' wrap-around deck &amp; separate staff entry</td></tr>
              </tbody>
            </table>
            <p>Review exact total acquisition budgets including GST and stamp duty on our <a href="/price-and-cost-sheet">Rohan Ekam Price &amp; Cost Sheet</a> or book an architectural walkthrough at the <a href="/rohan-ekam-videos-sample-flat-updates">Sample Flat Experience Center</a>.</p>
            """,
            "marker": "</table>\n          </div>",
            "faqs": [
                ("Where can I download the official Rohan Ekam Balewadi brochure PDF?", "You can download the official Rohan Ekam Brochure PDF (18.4 MB), quick architectural dossier (8.1 MB), and SEIAA Environmental Clearance directly on this page or from our verified Documents hub on rohanbuildersekam.com."),
                ("How many floor plan variants exist in Rohan Ekam Balewadi?", "Rohan Ekam features 6 curated residential layouts: Typical 2 BHK (850–950 sq.ft.), 3 BHK Type 1, Type 2, and 3-side open Type 3 (1,150–1,480 sq.ft.), 4 BHK Sky Suites (1,950–2,150 sq.ft.), and 4.5 BHK Presidential Suites with staff quarters (2,158–2,300 sq.ft.)."),
                ("Do Rohan Ekam floor plans eliminate corridor wastage?", "Yes. Engineered under Rohan's PLUS Homes philosophy (Perfect Ventilation, Lively Light, Utmost Privacy, Smart Space), Rohan Ekam eliminates dark dead corridors to maximize usable RERA carpet area."),
                ("How can I verify sanctioned tower and floor plan details under MahaRERA?", "All building plans and carpet areas are registered under MahaRERA Phase 1 (P52100052298) and Phase 2 (PR1261012502532) at maharera.mahaonline.gov.in."),
            ],
        },
        {
            "path": "public/rohan-ekam-possession-reviews-rera.html",
            "title": "Rohan Ekam RERA P52100052298, Possession Date & Reviews",
            "desc": "Verify Rohan Ekam Balewadi MahaRERA numbers (P52100052298 & PR1261012502532), December 2027 possession date, APF bank loans & honest buyer reviews →",
            "keywords": "rohan ekam rera number, rohan ekam maharera P52100052298 PR1261012502532, rohan ekam possession date, rohan ekam reviews, rohan ekam pros and cons, rohan ekam construction update, rohan builders reviews pune, crisil da2+ rohan builders",
            "h1": "Rohan Ekam MahaRERA P52100052298, Possession Schedule &amp; Honest Reviews",
            "extra_block": """
            <h3>Honest Buyer Review: Strengths vs Key Considerations</h3>
            <p>Prospective families investing ₹1.45 Cr*–₹3.10 Cr* in Balewadi benefit from weighing both engineering advantages and practical realities:</p>
            <ul>
              <li><strong>Key Buyer Strengths:</strong> Rare 13-acre contiguous Mula riverfront inside <strong>PMC limits</strong> (municipal water vs tanker dependency), Ar. Sanjay Mohe's Level 14 Sky Ground, 0% corridor waste PLUS design, and CRISIL DA2+ rated Rohan Builders execution.</li>
              <li><strong>Practical Considerations:</strong> Multi-phase township scale (~1,200 total apartments across 9 towers), later phases carrying longer construction horizons into 2029–2030, premium ticket sizing above peripheral Mahalunge/Hinjawadi launches, and peak-hour traffic near Balewadi–Wakad NH-48 junctions. See full peer matrix on <a href="/rohan-ekam-comparison-pros-cons">Rohan Ekam Comparison &amp; Buyer Scorecard</a>.</li>
            </ul>
            <h3>How to Verify Rohan Ekam on MahaRERA Online</h3>
            <p>Visit <strong>maharera.mahaonline.gov.in</strong> → Search Registered Projects → Enter Registration Number <strong>P52100052298</strong> (Phase 1, Dec 2027 target onwards) or <strong>PR1261012502532</strong> (Phase 2) to inspect sanctioned land titles, quarterly construction progress uploads, and structural architect certificates.</p>
            """,
            "marker": "</table>\n          </div>",
            "faqs": [
                ("What is the MahaRERA number for Rohan Ekam Balewadi?", "Rohan Ekam is registered under MahaRERA Phase 1 registration number P52100052298 and Phase 2 registration number PR1261012502532, alongside authorized channel partner Propsmart Realty (A031262401295)."),
                ("What is the possession date for Rohan Ekam Balewadi Phase 1 & Phase 2?", "Per official MahaRERA filings, Phase 1 (P52100052298) targets possession starting December 2027 onwards with project completion milestones extending into December 2028, while Phase 2 follows its sanctioned RERA handover timeline."),
                ("What are the honest pros and cons in Rohan Ekam reviews?", "Buyers praise the 13-acre Mula riverfront land parcel inside PMC limits, Ar. Sanjay Mohe's Level 14 Sky Ground, crisp PLUS ventilation, and CRISIL DA2+ builder credibility. Considerations include multi-phase ongoing construction activity across newer towers and higher base entry prices than outer PMRDA zones."),
                ("Which banks have approved Rohan Ekam for home loans?", "Approved Project Finance (APF) clearances are in place with SBI, HDFC Bank, ICICI Bank, Axis Bank, Kotak Mahindra Bank, and Tata Capital."),
            ],
        },
        {
            "path": "public/price-and-cost-sheet.html",
            "title": "Rohan Ekam Price List & Cost Sheet 2026 | ₹1.45 Cr* Onwards",
            "desc": "Download 2026 Rohan Ekam Balewadi price list & all-inclusive cost sheet: 2, 3, 4 & 4.5 BHK prices (₹1.45 Cr*–₹3.10 Cr*), 6% stamp duty, 5% GST & CLP →",
            "keywords": "rohan ekam price, rohan ekam price list 2026, rohan ekam cost sheet, rohan ekam all inclusive price, rohan ekam payment schedule, rohan ekam stamp duty gst, rohan ekam booking amount, 2 bhk 3 bhk 4 bhk price balewadi",
            "h1": "Rohan Ekam Price List &amp; All-Inclusive Cost Sheet — Balewadi, Pune",
            "extra_block": """
            <h3>All-In Acquisition Tax Breakdown (Pune PMC Limits)</h3>
            <p>Alongside the <strong>Typical 2 BHK (₹1.45 Cr*)</strong>, <strong>3 BHK Type 1–3 (₹1.95 Cr*–₹2.25 Cr*)</strong>, <strong>4 BHK Sky Suite (₹2.75 Cr*)</strong>, and <strong>4.5 BHK Presidential Suite (2,158–2,300 sq.ft., ₹3.10 Cr*)</strong>, every Pune agreement includes transparent statutory charges:</p>
            <ul>
              <li><strong>Maharashtra Stamp Duty:</strong> <strong>6%</strong> standard (including 1% Metro Cess) or <strong>5%</strong> with the 1% female homebuyer rebate on female ownership/co-ownership deeds.</li>
              <li><strong>Registration Fee:</strong> Statutory cap of <strong>₹30,000</strong> per property registration.</li>
              <li><strong>Goods &amp; Services Tax (GST):</strong> <strong>5%</strong> non-ITC rate applicable to under-construction non-affordable residences.</li>
              <li><strong>Floor Rise &amp; View PLC:</strong> Graded per-floor increment above podium levels, plus river-facing / Level 14 direct-access preferential charges detailed tower-wise in your PDF quote.</li>
            </ul>
            <p>Inspect unit dimensions on <a href="/rohan-ekam-brochure-floor-plans">Rohan Ekam Floor Plans</a> or compare value per sq.ft. on <a href="/rohan-ekam-comparison-pros-cons">Rohan Ekam vs West Pune Peer Comparison</a>.</p>
            """,
            "marker": "<h3>Approved Banking &amp; Home Loan Partners</h3>",
            "before_marker": True,
            "faqs": [
                ("What is the starting price of 2, 3, 4 & 4.5 BHK flats in Rohan Ekam Balewadi?", "Starting indicative agreement prices are ₹1.45 Cr* for 2 BHK (850–950 sq.ft.), ₹1.95 Cr*–₹2.25 Cr* for 3 BHK Type 1/2/3 (1,150–1,480 sq.ft.), ₹2.75 Cr* for 4 BHK Sky Suites, and ₹3.10 Cr* for 4.5 BHK Presidential Suites."),
                ("How are stamp duty, GST, and registration calculated on Rohan Ekam cost sheets?", "Pune PMC limits apply 6% stamp duty (5% for sole female owners), ₹30,000 capped registration fee, and 5% GST. Total statutory additions are typically ~11.2% above agreement value plus society maintenance deposits."),
                ("What is the token booking amount and CLP schedule?", "Priority reservation tokens start around ₹2,00,000, followed by a transparent Construction-Linked Payment (CLP) plan tied to plinth, slab, brickwork, finishing, and OC milestones."),
                ("Can I customize payment terms or verify APF banks?", "Yes. Rohan Ekam carries APF clearances with SBI, HDFC Bank, ICICI Bank, Axis Bank, Kotak Mahindra Bank, and Tata Capital. Contact +91 774409295 or propsmartrealty@gmail.com for unit-specific cost sheets."),
            ],
        },
        {
            "path": "public/location-balewadi-high-street.html",
            "title": "Rohan Ekam Balewadi Address, Location Map & PIN 411045",
            "desc": "Exact Rohan Ekam Balewadi site address (PIN 411045) along Mula River behind Balewadi High Street. 4 mins Metro Line 3, 5 mins NH-48 & 12 mins Hinjawadi →",
            "keywords": "rohan ekam location, rohan ekam address, rohan ekam balewadi pin code 411045, rohan ekam google map, flats near balewadi high street, rohan ekam metro line 3, rohan ekam hinjawadi distance",
            "h1": "Rohan Ekam Balewadi Address, Location Map &amp; Transit Matrix (Pune 411045)",
            "extra_block": """
            <h3>Exact Project Site Address &amp; Map Coordinates</h3>
            <p><strong>Site Address:</strong> Rohan Ekam Experience Center, Mula Riverfront, Behind Balewadi High Street, Balewadi, Pune, Maharashtra <strong>411045</strong> (Municipal Ward: PMC Limits).<br/>
            <strong>GPS Coordinates:</strong> <code>18.5772° N, 73.7661° E</code> &bull; <a href="https://maps.google.com/?q=18.5772,73.7661" target="_blank" rel="noreferrer">Open Rohan Ekam Site Pin in Google Maps &rarr;</a></p>
            """,
            "marker": "<h3>The Riverfront Micro-Climate Advantage</h3>",
            "before_marker": True,
            "faqs": [
                ("What is the exact address and PIN code of Rohan Ekam Balewadi?", "Rohan Ekam is located on Mula Riverfront, Behind Balewadi High Street, Balewadi, Pune, Maharashtra 411045, inside Pune Municipal Corporation (PMC) limits."),
                ("How far is Rohan Ekam from Balewadi High Street and Metro Line 3?", "Balewadi High Street is ~1.2 km (5 minutes) away, and the upcoming Balewadi Metro Station on Pune Metro Line 3 is ~1.5 km (4 minutes) from the project entrance."),
                ("What is the commute time from Rohan Ekam to Hinjawadi IT Park and Baner Road?", "Hinjawadi IT Park Phase 1 is 12–15 minutes (6.8 km) via the riverfront bypass, while Baner Road and NH-48 Mumbai-Pune Expressway access take 5–7 minutes."),
                ("Are schools, hospitals, and malls close to Rohan Ekam Balewadi?", "Yes. Jupiter Hospital, Manipal Hospital, The Orchid School, Bharati Vidyapeeth, Phoenix Mall of the Millennium (Wakad), and Westend Mall (Aundh) are all within 6–12 minutes."),
            ],
        },
        {
            "path": "public/rohan-ekam-videos-sample-flat-updates.html",
            "title": "Rohan Ekam Sample Flat, Videos & Construction Status [2026]",
            "desc": "Tour Rohan Ekam Balewadi sample flat, 6 official walkthrough videos, active construction status, MahaRERA certificates & Rohan Builders site office contact →",
            "keywords": "rohan ekam sample flat, rohan ekam video walkthrough, rohan ekam construction update 2026, rohan ekam photos, rohan ekam current status, rohan builders contact number balewadi",
            "h1": "Rohan Ekam Sample Flat Tour, Video Walkthroughs &amp; Construction Status",
            "faqs": [
                ("Is the Rohan Ekam sample flat open for visits in Balewadi?", "Yes. The Rohan Ekam Experience Center & Sample Flat behind Balewadi High Street (Pune 411045) is open daily from 9:30 AM to 7:00 PM. Book a guided VIP tour via WhatsApp at +91 774409295."),
                ("What is the latest construction update & possession schedule for Rohan Ekam?", "Active structural works across Phase 1 (MahaRERA P52100052298) and Phase 2 (PR1261012502532) follow sanctioned MahaRERA schedules, targeting Phase 1 handover from December 2027 onwards."),
                ("How does Rohan Ekam pricing compare to 2 BHK price in Baner?", "While compact Baner towers quote ₹1.35 Cr*–₹1.60 Cr* on congested internal plots, Rohan Ekam offers 850–950 sq.ft. PLUS 2 BHK flats inside PMC Balewadi starting ₹1.45 Cr* across 13 contiguous Mula riverfront acres."),
                ("Where can I verify the MahaRERA certificate and Rohan Builders contact details?", "Verify Phase 1 P52100052298 & Phase 2 PR1261012502532 directly on maharera.mahaonline.gov.in. For official bookings, contact authorized partner Propsmart Realty (A031262401295) at +91 774409295 or propsmartrealty@gmail.com."),
            ],
        },
        {
            "path": "public/2-bhk-flats-in-balewadi.html",
            "title": "Rohan Ekam 2 BHK Balewadi Price & Floor Plan | ₹1.45 Cr*",
            "desc": "Rohan Ekam 2 BHK flats in Balewadi by Rohan Builders (850–950 sq.ft. carpet) from ₹1.45 Cr*. 0% waste PLUS layout, Mula River views & P52100052298 →",
            "keywords": "rohan ekam 2 bhk, rohan ekam 2 bhk price, rohan ekam 2 bhk floor plan, rohan ekam 2 bhk carpet area, 2 bhk flats in balewadi, 2 bhk flats in balewadi pune, 2 bhk in baner balewadi",
            "h1": "Rohan Ekam 2 BHK Flats in Balewadi — Zero-Waste PLUS Plan from ₹1.45 Cr*",
        },
        {
            "path": "public/3-bhk-flats-in-balewadi.html",
            "title": "Rohan Ekam 3 BHK Balewadi Price & Floor Plans | ₹1.95 Cr*",
            "desc": "Rohan Ekam 3 BHK flats in Balewadi by Rohan Builders (1,150–1,480 sq.ft. Type 1, 2 & 3). Dual river balconies, Level 14 Sky Ground from ₹1.95 Cr* →",
            "keywords": "rohan ekam 3 bhk, rohan ekam 3 bhk price, rohan ekam 3 bhk floor plan, rohan ekam 3 bhk type 1 type 2 carpet area, 3 bhk flats in balewadi, 3 bhk in baner balewadi",
            "h1": "Rohan Ekam 3 BHK Flats in Balewadi — Type 1, 2 &amp; Corner Riverfront Plans",
        },
        {
            "path": "public/4-bhk-flats-in-balewadi.html",
            "title": "Rohan Ekam 4 BHK Sky Suites Balewadi | 4.5 BHK ₹2.75 Cr*",
            "desc": "Rohan Ekam 4 & 4.5 BHK Sky Suites in Balewadi by Rohan Builders (1,950–2,300 sq.ft.). Double-height living, staff quarters & Mula River views ₹2.75 Cr* →",
            "keywords": "rohan ekam 4 bhk, rohan ekam 4.5 bhk price, rohan ekam sky suites, rohan ekam penthouse balewadi, 4 bhk flats in balewadi, 4 bhk luxury apartments baner pune",
            "h1": "Rohan Ekam 4 &amp; 4.5 BHK Sky Suites in Balewadi — Above the Mula River",
        },
        {
            "path": "public/flats-in-balewadi.html",
            "title": "Flats in Balewadi Pune | Rohan Ekam by Rohan Builders ₹1.45 Cr*",
            "desc": "Explore luxury 2, 3, 4 & 4.5 BHK flats in Balewadi at Rohan Ekam by Rohan Builders along Mula River. 13 acres, PMC water, Level 14 Sky Ground ₹1.45 Cr* →",
            "keywords": "flats in balewadi, rohan ekam balewadi, rohan builders balewadi, luxury flats in balewadi pune, new projects in balewadi high street, riverfront apartments balewadi",
            "h1": "Rohan Ekam Flats in Balewadi, Pune — Where the River Meets the Sky",
        },
    ]

    for spec in specs:
        p = spec["path"]
        with open(p, "r", encoding="utf-8") as f:
            html = f.read()
        html = set_meta(html, spec["title"], spec["desc"], spec["keywords"])
        html = set_h1_and_lead(html, spec["h1"])
        extra = spec.get("extra_block")
        marker = spec.get("marker")
        if extra and marker and extra.strip()[:45] not in html:
            if spec.get("before_marker"):
                html = html.replace(marker, extra.strip() + "\n\n            " + marker, 1)
            else:
                m_tbl = re.search(r"</table>\s*</div>", html)
                if m_tbl:
                    idx = m_tbl.start() + len("</table>")
                    html = html[:idx] + "\n            " + extra.strip() + html[idx:]
        if "faqs" in spec:
            html = set_faqs(html, spec["faqs"])
        with open(p, "w", encoding="utf-8") as f:
            f.write(html)
        print(f"Enhanced {p}")


def build_new_pillar_page(cfg: dict) -> str:
    slug = cfg["slug"]
    url = f"{BASE_URL}/{slug}"
    faq_nodes = [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
        for q, a in cfg["faqs"]
    ]
    graph = [
        {
            "@type": "WebPage",
            "@id": f"{url}#webpage",
            "url": url,
            "name": cfg["title"],
            "description": cfg["desc"],
            "dateModified": NOW_ISO,
            "isPartOf": {"@type": "WebSite", "@id": f"{BASE_URL}/#website", "name": "Rohan Ekam", "url": f"{BASE_URL}/"},
        },
        {
            "@type": "BreadcrumbList",
            "@id": f"{url}#breadcrumb",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{BASE_URL}/"},
                {"@type": "ListItem", "position": 2, "name": cfg["breadcrumb"], "item": url},
            ],
        },
        {
            "@type": "ApartmentComplex",
            "@id": f"{BASE_URL}/#apartmentcomplex",
            **SHARED_APARTMENT_FIELDS,
            "url": f"{BASE_URL}/",
            "telephone": "+91-774409295",
            "priceRange": "₹1.45 Cr - ₹3.10 Cr",
            "address": {
                "@type": "PostalAddress",
                "streetAddress": "Mula Riverfront, Behind Balewadi High Street",
                "addressLocality": "Balewadi",
                "addressRegion": "Maharashtra",
                "postalCode": "411045",
                "addressCountry": "IN",
            },
        },
        DEVELOPER_ORG_NODE,
        {"@type": "FAQPage", "@id": f"{url}#faq", "mainEntity": faq_nodes},
    ]
    json_ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=2, ensure_ascii=False)
    faq_html = "".join(
        f'<div class="faq-item"><div class="faq-question">{escape(q)}</div><div class="faq-answer">{escape(a)}</div></div>'
        for q, a in cfg["faqs"]
    )
    return f"""<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{escape(cfg["title"])}</title>
    <meta name="description" content="{escape(cfg["desc"])}" />
    <meta name="keywords" content="{escape(cfg["keywords"])}" />
    <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1" />
    <link rel="ard" type="application/json" href="/.well-known/ard.json" />
    <link rel="canonical" href="{url}" />
    <link rel="icon" type="image/svg+xml" href="/favicon.svg" />
    <link rel="alternate icon" type="image/x-icon" href="/favicon.ico" />
    <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png" />
    <link rel="preload" as="font" type="font/woff2" href="/fonts/plus-jakarta-sans-normal-latin.woff2" crossorigin />
    <link rel="preload" as="font" type="font/woff2" href="/fonts/cormorant-garamond-normal-latin.woff2" crossorigin />
    <style>@font-face {{ font-family: 'Cormorant Garamond'; font-style: normal; font-weight: 400 700; font-display: optional; src: url('/fonts/cormorant-garamond-normal-latin.woff2') format('woff2'); unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD; }} @font-face {{ font-family: 'Plus Jakarta Sans'; font-style: normal; font-weight: 300 800; font-display: optional; src: url('/fonts/plus-jakarta-sans-normal-latin.woff2') format('woff2'); unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD; }}</style>
    <meta property="og:type" content="website" />
    <meta property="og:title" content="{escape(cfg["title"])}" />
    <meta property="og:description" content="{escape(cfg["desc"])}" />
    <meta property="og:url" content="{url}" />
    <meta property="og:image" content="{BASE_URL}/images/optimized/hero-riverfront.webp" />
    <meta property="og:site_name" content="Rohan Ekam Balewadi" />
    <meta name="twitter:card" content="summary_large_image" />
    <meta name="twitter:title" content="{escape(cfg["title"])}" />
    <meta name="twitter:description" content="{escape(cfg["desc"])}" />
    <meta name="twitter:image" content="{BASE_URL}/images/optimized/hero-riverfront.webp" />
    <meta name="geo.region" content="IN-MH" />
    <meta name="geo.placename" content="Balewadi, Pune, Maharashtra, India" />
    <meta name="geo.position" content="18.5772;73.7661" />
    <meta name="ICBM" content="18.5772, 73.7661" />
    <script type="application/ld+json">
{json_ld}
    </script>
    <style>
      :root {{ --bg-cream: #F5F2EB; --bg-card: rgba(255,255,255,0.92); --text-heading: #1C1917; --text-body: #292524; --emerald: #065F46; --border: #D6D3CD; }}
      * {{ box-sizing: border-box; }}
      body {{ margin: 0; padding: 0; background: var(--bg-cream); color: var(--text-body); font-family: 'Plus Jakarta Sans', -apple-system, sans-serif; line-height: 1.7; }}
      a {{ color: var(--emerald); }}
      .top-nav {{ position: sticky; top: 0; z-index: 50; background: rgba(255,255,255,0.94); backdrop-filter: blur(12px); border-bottom: 1px solid var(--border); padding: 12px 24px; }}
      .top-nav-inner {{ max-width: 1100px; margin: 0 auto; display: flex; align-items: center; justify-content: space-between; gap: 16px; flex-wrap: wrap; }}
      .brand-link {{ display: flex; align-items: center; gap: 10px; text-decoration: none; color: var(--text-heading); font-family: 'Cormorant Garamond', Georgia, serif; font-weight: 700; font-size: 20px; letter-spacing: 0.08em; text-transform: uppercase; min-height: 44px; }}
      .nav-actions {{ display: flex; align-items: center; gap: 10px; flex-wrap: wrap; }}
      .btn-whatsapp {{ background: #065F46; color: #FFF !important; text-decoration: none; font-size: 13px; font-weight: 600; padding: 10px 18px; border-radius: 9999px; display: inline-flex; align-items: center; min-height: 44px; }}
      .btn-outline {{ border: 1px solid var(--text-heading); color: var(--text-heading) !important; text-decoration: none; font-size: 13px; font-weight: 600; padding: 10px 18px; border-radius: 9999px; display: inline-flex; align-items: center; min-height: 44px; }}
      .btn-outline:hover {{ background: var(--text-heading); color: #FFF !important; }}
      .container {{ max-width: 1100px; margin: 0 auto; padding: 36px 20px 80px; }}
      .breadcrumb {{ font-size: 13px; color: #44403C; margin-bottom: 16px; }}
      .breadcrumb a {{ color: var(--emerald); text-decoration: none; font-weight: 600; }}
      .hero-card, .card {{ background: var(--bg-card); border: 1px solid #FFF; border-radius: 24px; padding: 32px; margin-bottom: 28px; box-shadow: 0 10px 28px rgba(28,25,23,0.05); }}
      .badge {{ display: inline-block; background: #FEF3C7; color: #78350F; font-size: 11px; font-weight: 700; padding: 5px 12px; border-radius: 9999px; text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 12px; }}
      h1 {{ font-family: 'Cormorant Garamond', Georgia, serif; font-size: 38px; line-height: 1.15; color: var(--text-heading); margin: 0 0 14px; }}
      h2 {{ font-family: 'Cormorant Garamond', Georgia, serif; font-size: 28px; color: var(--text-heading); margin-top: 0; margin-bottom: 14px; border-bottom: 1px solid var(--border); padding-bottom: 8px; }}
      h3 {{ font-family: 'Cormorant Garamond', Georgia, serif; font-size: 22px; color: var(--text-heading); margin: 24px 0 10px; }}
      .lead {{ font-size: 16px; color: #44403C; max-width: 820px; margin: 0; }}
      .grid-2 {{ display: grid; grid-template-columns: 2fr 1fr; gap: 32px; align-items: start; }}
      @media (max-width: 850px) {{ .grid-2 {{ grid-template-columns: 1fr; }} }}
      .spec-table {{ width: 100%; border-collapse: collapse; margin: 20px 0; font-size: 14px; }}
      .spec-table th, .spec-table td {{ padding: 12px 14px; border-bottom: 1px solid var(--border); text-align: left; vertical-align: top; }}
      .spec-table th {{ background: #F5F2EB; font-weight: 700; color: var(--text-heading); }}
      .inquiry-box {{ background: #FFF; border: 1px solid var(--border); border-radius: 24px; padding: 28px; box-shadow: 0 12px 28px rgba(0,0,0,0.06); position: sticky; top: 90px; }}
      .form-group {{ margin-bottom: 14px; }}
      .form-label {{ display: block; font-size: 12px; font-weight: 600; color: var(--text-heading); margin-bottom: 6px; }}
      .form-input {{ width: 100%; padding: 12px 14px; border-radius: 12px; border: 1px solid #A8A29E; font-size: 14px; min-height: 44px; font-family: inherit; }}
      .btn-submit {{ width: 100%; background: var(--text-heading); color: #FFF; border: none; padding: 14px; min-height: 48px; border-radius: 12px; font-size: 13px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.06em; cursor: pointer; }}
      .faq-item {{ border-bottom: 1px solid var(--border); padding: 16px 0; }}
      .faq-item:last-child {{ border-bottom: none; }}
      .faq-question {{ font-weight: 700; color: var(--text-heading); font-size: 15px; margin-bottom: 6px; }}
      .faq-answer {{ font-size: 14px; color: #44403C; }}
      .cluster-links {{ margin-top: 32px; padding: 24px; background: #EFECE6; border-radius: 20px; }}
      .cluster-links h2 {{ font-size: 14px; font-family: inherit; border: none; padding: 0; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 12px; }}
      .cluster-pills {{ display: flex; flex-wrap: wrap; gap: 10px; }}
      .cluster-pill {{ background: #FFF; padding: 10px 14px; border-radius: 9999px; border: 1px solid #A8A29E; color: #1C1917; text-decoration: none; font-weight: 600; font-size: 13px; min-height: 44px; display: inline-flex; align-items: center; }}
      .site-footer {{ max-width: 1100px; margin: 40px auto 48px; padding: 24px 20px 0; border-top: 1px solid var(--border); text-align: center; font-size: 12px; color: #44403C; }}
    </style>
  </head>
  <body>
    <header class="top-nav">
      <div class="top-nav-inner">
        <a href="/" aria-label="Rohan Ekam Balewadi Home" class="brand-link">
          <img src="/rohan-ekam-logo.svg" alt="" aria-hidden="true" width="160" height="28" style="height:28px; width:auto;" />
          <span>Rohan Ekam</span>
        </a>
        <div class="nav-actions">
          <a href="https://wa.me/91774409295" target="_blank" rel="noreferrer" class="btn-whatsapp">WhatsApp +91 774409295</a>
          <a href="/rohan-ekam-brochure-floor-plans" class="btn-outline">Brochure &amp; Plans</a>
          <a href="/" class="btn-outline">3D Showcase</a>
        </div>
      </div>
    </header>
    <main id="main-content" role="main" class="container">
      <div class="breadcrumb"><a href="/">Home</a> &rsaquo; <span>{escape(cfg["breadcrumb"])}</span></div>
      <div class="hero-card">
        <span class="badge">{escape(cfg["badge"])}</span>
        <h1>{cfg["h1"]}</h1>
        <p class="lead">{cfg["lead"]}</p>
        <div style="display:flex; gap:12px; flex-wrap:wrap; margin-top:20px;">
          <a href="https://wa.me/91774409295?text=Hi,%20I%20would%20like%20full%20details%20for%20Rohan%20Ekam%20Balewadi." target="_blank" rel="noreferrer" class="btn-whatsapp">Connect on WhatsApp (+91 774409295)</a>
          <a href="#inquiry" class="btn-outline">Request Brochure &amp; Cost Sheet</a>
        </div>
      </div>
      <div class="grid-2">
        <div>
          {cfg["body_html"]}
          <div class="card">
            <h2>Frequently Asked Questions</h2>
            {faq_html}
          </div>
        </div>
        <aside id="inquiry" class="inquiry-box">
          <h2 style="margin-top:0; font-size:22px; border:none; padding:0;">Request Priority Information</h2>
          <p style="font-size:13px; color:#44403C; margin-bottom:16px;">Receive the verified brochure PDF, 2026 cost sheet &amp; VIP visit pass via Propsmart Realty (RERA: A031262401295).</p>
          <form action="https://formsubmit.co/propsmartrealty@gmail.com" method="POST">
            <input type="hidden" name="_subject" value="Priority Inquiry from /{slug} — Rohan Ekam" />
            <input type="hidden" name="_next" value="{url}" />
            <div class="form-group"><label for="p-name" class="form-label">Full Name *</label><input id="p-name" name="name" type="text" required placeholder="Enter your name" class="form-input" /></div>
            <div class="form-group"><label for="p-phone" class="form-label">Mobile / WhatsApp Number *</label><input id="p-phone" name="phone" type="tel" required pattern="[0-9]{{10}}" maxlength="10" placeholder="10-Digit Mobile No." class="form-input" /></div>
            <div class="form-group"><label for="p-cfg" class="form-label">Preferred Configuration</label><select id="p-cfg" name="configuration" class="form-input"><option value="2 BHK (From ₹1.45 Cr*)">2 BHK Luxury (From ₹1.45 Cr*)</option><option value="3 BHK (From ₹1.95 Cr*)">3 BHK Riverfront (From ₹1.95 Cr*)</option><option value="4 BHK Sky Suite (From ₹2.75 Cr*)">4 BHK Sky Suite (From ₹2.75 Cr*)</option></select></div>
            <button type="submit" class="btn-submit">Get Floor Plans &amp; Cost Sheet</button>
          </form>
        </aside>
      </div>
      <section class="cluster-links">
{SITEWIDE_ECOSYSTEM_HTML}
      </section>
    </main>
    <footer class="site-footer">
      <p>© 2026 Rohan Ekam, Balewadi. Project MahaRERA Phase 1: <strong>P52100052298</strong> &amp; Phase 2: <strong>PR1261012502532</strong>. Channel Partner Propsmart Realty: <strong>A031262401295</strong>.</p>
      <p><a href="/privacy-policy" style="color:#065F46; font-weight:600;">Privacy Policy</a> • <a href="/terms" style="color:#065F46; font-weight:600;">Terms</a> • <a href="/disclaimer" style="color:#065F46; font-weight:600;">MahaRERA Disclaimer</a></p>
    </footer>
  </body>
</html>
"""


def create_new_pillar_pages():
    pillars = [
        {
            "slug": "rohan-ekam-amenities-specifications",
            "breadcrumb": "Amenities & Specifications",
            "badge": "Level 14 Sky Ground & Engineering Specs [2026]",
            "title": "Rohan Ekam Amenities & Specifications | Level 14 Sky Ground",
            "desc": "Complete directory of 50+ Rohan Ekam Balewadi amenities: Level 14 Double Ground Delight, 1.2 km Mula river boardwalk, clubhouse & construction specs →",
            "keywords": "rohan ekam amenities, rohan ekam specifications, rohan ekam ground floor in the sky, rohan ekam double ground delight, rohan ekam level 14, rohan ekam clubhouse, rohan ekam swimming pool, rohan ekam construction quality",
            "h1": "Rohan Ekam Amenities &amp; Specifications — Double Ground Delight &amp; Civil Specs",
            "lead": "Explore over 50 lifestyle amenities across Rohan Ekam's two signature elevation realms — the 1.2 km Mula Riverfront Earth Realm and Ar. Sanjay Mohe's Level 14 <strong>Ground Floor in the Sky (Double Ground Delight)</strong> — backed by detailed construction &amp; interior specifications.",
            "body_html": """
            <div class="card">
              <h2>Three-Realm Amenity Architecture at Rohan Ekam Balewadi</h2>
              <p>Across 13 contiguous acres and 9 boutique high-rise towers, <strong>Rohan Ekam by Rohan Builders</strong> distributes sports, wellness, riverfront nature, and remote-work lounges across distinct noise-separated levels so vehicle-free ground courts and tranquil sky lawns serve every generation simultaneously.</p>

              <h3>1. Level 14 — The Ground Floor in the Sky (Double Ground Delight)</h3>
              <ul>
                <li><strong>Continuous Sky Bridges:</strong> Landscaped elevated pedestrian bridges linking towers horizontally 140–150 ft above ground.</li>
                <li><strong>High-Altitude Sky Jogging Loop &amp; Yoga Decks:</strong> Sunrise meditation lawns, breeze-tunnel reflexology paths, and outdoor fitness decks.</li>
                <li><strong>Work-From-Sky Co-Working Pods:</strong> Quiet Wi-Fi reading alcoves, tea pavilions, and informal resident meeting lounges.</li>
                <li><strong>Elevated River Viewing Amphitheatre:</strong> Unobstructed panoramic frames overlooking the Mula River bend and cascading central plaza.</li>
              </ul>

              <h3>2. Earth Realm, 1.2 km Mula Riverfront &amp; Active Sports</h3>
              <ul>
                <li><strong>Waterfront &amp; Aquatic Leisure:</strong> 50m Olympic-length infinity lap pool, kids' splash pool, wooden poolside cabanas, and 1.2 km riverside boardwalk promenade.</li>
                <li><strong>Clubhouse &amp; Cultural Hub:</strong> Grand double-height clubhouse Lounge, private movie screening theatre, indoor games zone, library, and celebratory banquet lawn.</li>
                <li><strong>Sports Complex:</strong> Air-conditioned indoor badminton &amp; squash courts, multi-sport turf arena, gymnasium, clay volleyball court, and kids' adventure park.</li>
              </ul>

              <h3>3. Structural, Interior &amp; Sustainability Specifications</h3>
              <table class="spec-table">
                <thead>
                  <tr><th>Building Component</th><th>Rohan Ekam Standard Specification</th></tr>
                </thead>
                <tbody>
                  <tr><td><strong>Structural System</strong></td><td>Earthquake-resistant reinforced RCC / shear-wall ALUFORM construction engineered in-house by Rohan Builders.</td></tr>
                  <tr><td><strong>Flooring &amp; Finishes</strong></td><td>Large-format vitrified marble-finish tiles in living/dining, warm wooden-laminate finish in master suites, anti-skid terrace tiles.</td></tr>
                  <tr><td><strong>Doors &amp; Acoustic Glazing</strong></td><td>Laminated flush doors, anodized aluminum sliding doors with mosquito mesh &amp; wind-tested acoustic framing.</td></tr>
                  <tr><td><strong>Kitchen &amp; Utility</strong></td><td>Granite counter platform, stainless steel sink, concealed plumbing provisions &amp; dedicated dry utility balcony.</td></tr>
                  <tr><td><strong>Sanitaryware &amp; CP Fittings</strong></td><td>Premium branded sanitaryware &amp; chrome-plated concealed diverters with solar-heated water pipeline provision.</td></tr>
                  <tr><td><strong>Security &amp; EV Infra</strong></td><td>5-tier gated access control, RFID boom barriers, video door phone, CCTV perimeter grid &amp; EV charging readiness.</td></tr>
                  <tr><td><strong>DG Backup &amp; Green Systems</strong></td><td>100% DG backup for elevators/common areas, rainwater harvesting, STP recycling &amp; solar hot-water panels.</td></tr>
                </tbody>
              </table>
              <p>Inspect how these specifications pair with each flat layout on <a href="/rohan-ekam-brochure-floor-plans">Rohan Ekam Floor Plans &amp; Brochure</a> and <a href="/2-bhk-flats-in-balewadi">2 BHK</a> / <a href="/3-bhk-flats-in-balewadi">3 BHK</a> / <a href="/4-bhk-flats-in-balewadi">4 BHK</a> pages.</p>
            </div>
            """,
            "faqs": [
                ("What is Double Ground Delight or Ground Floor in the Sky at Rohan Ekam?", "Conceptualized by Ar. Sanjay Mohe, Level 14 connects multiple high-rise towers via landscaped suspended sky bridges 150 ft above ground, housing sky lawns, yoga decks, co-working spaces, and river viewing decks above the vehicular ground."),
                ("Does Rohan Ekam include a 50m Olympic swimming pool and indoor sports clubhouse?", "Yes. Rohan Ekam features a riverfront infinity lap pool, kids' splash pool, indoor squash and badminton courts, full gym, multi-sport turf, co-working lounges, banquet space, and 1.2 km riverside boardwalk."),
                ("Are EV charging points and 100% lift power backup included in specifications?", "Yes. EV charging infrastructure is integrated alongside 100% DG power backup for common utilities, high-speed elevators, and 5-tier smart security."),
                ("What civic water and construction technology does Rohan Ekam use?", "Rohan Ekam sits inside Pune Municipal Corporation (PMC) limits with municipal water access and utilizes precision shear-wall concrete construction managed in-house by CRISIL DA2+ Rohan Builders."),
            ],
        },
        {
            "slug": "rohan-ekam-comparison-pros-cons",
            "breadcrumb": "Comparison & Buyer Scorecard",
            "badge": "Unbiased Buyer Due-Diligence Guide [2026]",
            "title": "Rohan Ekam Comparison, Pros & Cons vs West Pune Projects",
            "desc": "Honest 2026 comparison: Rohan Ekam Balewadi vs Supreme Estia, Kasturi Balmoral, ANP Universe & Rohan Nidita/Harita. Acreage, PMC water, RERA & ROI →",
            "keywords": "rohan ekam comparison, rohan ekam pros and cons, is rohan ekam worth buying, rohan ekam vs supreme estia, rohan ekam vs kasturi balmoral, rohan ekam vs anp universe, rohan ekam vs rohan nidita, rohan ekam resale appreciation",
            "h1": "Rohan Ekam Comparison, Pros &amp; Cons vs West Pune Luxury Peers",
            "lead": "Shortlisting luxury apartments in West Pune? Compare <strong>Rohan Ekam Balewadi</strong> objectively against top Baner–Balewadi luxury projects (Kasturi Balmoral, Supreme Estia, ANP) and fellow <a href='/rohan-builders-pune-projects'>Rohan Builders Pune projects</a> on land scale, civic water governance, carpet efficiency, and ROI.",
            "body_html": """
            <div class="card">
              <h2>Side-by-Side Comparison: Rohan Ekam vs Baner–Balewadi &amp; Peer Projects</h2>
              <table class="spec-table">
                <thead>
                  <tr>
                    <th>Parameter</th>
                    <th>Rohan Ekam (Balewadi)</th>
                    <th>Baner Standalone Luxury Towers</th>
                    <th>Mahalunge PMRDA Townships</th>
                  </tr>
                </thead>
                <tbody>
                  <tr>
                    <td><strong>Land Parcel &amp; Open Space</strong></td>
                    <td><strong>13 contiguous riverfront acres</strong> (80%+ open terrain, 9 towers)</td>
                    <td>Typically 1–6 acres urban infill plots</td>
                    <td>50–100+ acre high-density shared masterplans</td>
                  </tr>
                  <tr>
                    <td><strong>Civic Water &amp; Governance</strong></td>
                    <td><strong>PMC (Pune Municipal Corp.)</strong> Balewadi Ward 411045</td>
                    <td>PMC (Baner / Balewadi limits)</td>
                    <td>PMRDA / Gram Panchayat (often tanker-supplemented)</td>
                  </tr>
                  <tr>
                    <td><strong>Waterfront Advantage</strong></td>
                    <td><strong>Direct 1.2 km Mula Riverfront</strong> boardwalk &amp; views</td>
                    <td>Internal city road / urban tower views</td>
                    <td>Partial periphery / non-direct access</td>
                  </tr>
                  <tr>
                    <td><strong>Elevated Design USP</strong></td>
                    <td><strong>Level 14 Ground Floor in the Sky</strong> by Ar. Sanjay Mohe</td>
                    <td>Standard clubhouse podium or rooftop terrace</td>
                    <td>Ground-level multi-block shared clubs</td>
                  </tr>
                  <tr>
                    <td><strong>Floor Plan Efficiency</strong></td>
                    <td><strong>Rohan PLUS Homes</strong> (~0% internal corridor waste)</td>
                    <td>Conventional passageways (~10%–16% circulation loss)</td>
                    <td>Standardized high-repeat floor plates</td>
                  </tr>
                  <tr>
                    <td><strong>Ticket Size Spectrum</strong></td>
                    <td>2 BHK ₹1.45 Cr* | 3 BHK ₹1.95–2.25 Cr* | 4 &amp; 4.5 BHK ₹2.75–3.10 Cr*</td>
                    <td>₹1.60 Cr* – ₹4.50 Cr*+ (ultra-large format)</td>
                    <td>₹85 L* – ₹1.85 Cr*</td>
                  </tr>
                </tbody>
              </table>

              <h3>Rohan Ekam vs Kasturi Balmoral / Supreme Estia / ANP — Buyer Takeaway</h3>
              <p>If your family wants 5,000+ sq.ft. ultra-boutique residences on Balewadi–Baner's internal lanes at ₹4 Cr–₹8 Cr+, bespoke boutique towers fit well. If you want a balanced <strong>₹1.45 Cr*–₹3.10 Cr* luxury bracket</strong> backed by a sprawling <strong>13-acre riverfront ecosystem inside PMC limits</strong> with cross-ventilated 2, 3, and 4 BHK layouts, Rohan Ekam delivers superior lifestyle-per-rupee.</p>

              <h3>Transparent Pros &amp; Trade-Offs (Unfiltered Advisory Assessment)</h3>
              <ul>
                <li><strong>Clear Advantages:</strong> Irreplaceable 13-acre riverside geometry behind Balewadi High Street; walkable proximity to upcoming Metro Line 3; CRISIL DA2+ builder track record across 15+ million sq.ft.; high IT-executive tenant absorption (3.5%–4.2% gross yield).</li>
                <li><strong>Important Trade-Offs:</strong> Large multi-tower masterplan (~1,200 residences overall rather than a 50-family single building); construction staging across phases means later towers stay under active construction after Phase 1 handover; rush-hour traffic along Balewadi–Wakad service roads.</li>
              </ul>
              <p>Ready for hard numbers? Inspect the <a href="/price-and-cost-sheet">Rohan Ekam 2026 Price &amp; Cost Sheet</a> or review <a href="/rohan-ekam-possession-reviews-rera">MahaRERA P52100052298 Documents &amp; APF Banks</a>.</p>
            </div>
            """,
            "faqs": [
                ("Is Rohan Ekam Balewadi worth buying compared to Mahalunge or Wakad projects?", "For long-term appreciation and self-use, Rohan Ekam benefits from PMC municipal infrastructure in Balewadi Ward 411045, direct Mula river frontage, walkable Metro Line 3 access, and crisp Rohan PLUS layouts that command higher resale and rental velocity than dense PMRDA pockets."),
                ("How does Rohan Ekam compare against Supreme Estia, Kasturi Balmoral, or ANP projects?", "Peer Baner-Balewadi projects excel on smaller 4-6 acre urban plots or higher ultra-luxury price brackets, whereas Rohan Ekam stands apart for its 13 contiguous riverfront acres, Level 14 Ground Floor in the Sky, and entry 2 & 3 BHK access from ₹1.45 Cr*–₹2.25 Cr*."),
                ("How does Rohan Ekam differ from Rohan Nidita (Hinjawadi) or Rohan Harita (Tathawade)?", "Rohan Nidita (Hinjawadi Phase 1) and Rohan Harita (Tathawade) target IT-corridor PCMC homebuyers, while Rohan Ekam is Rohan Builders' marquee Pune Municipal Corporation (PMC) flagship in Balewadi featuring Ar. Sanjay Mohe's sky bridges."),
                ("What are the real drawbacks to check before booking at Rohan Ekam?", "Buyers should check specific tower handover timelines (Phase 1 vs later phases), account for ~11.2% statutory charges (6% stamp duty, 5% GST, ₹30,000 registration) above base price, and evaluate unit orientation (river-facing vs central plaza)."),
            ],
        },
    ]

    for cfg in pillars:
        out_path = f"public/{cfg['slug']}.html"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(build_new_pillar_page(cfg))
        print(f"Created {out_path}")


def sync_sitewide_mesh_and_jsonld():
    content_html_files = sorted(
        [
            f"public/{f}"
            for f in os.listdir("public")
            if f.endswith(".html")
            and f not in {"404.html", "google5f552e45f1282680.html", "privacy-policy.html", "terms.html", "disclaimer.html"}
        ]
        + [f"public/blog/{f}" for f in os.listdir("public/blog") if f.endswith(".html")]
    )
    for p in content_html_files:
        with open(p, "r", encoding="utf-8") as f:
            html = f.read()
        html = html.replace("&amp;amp;", "&amp;")
        html = update_json_ld(html)
        html = update_cluster_links(html)
        # Restore exact enclosing <div class="article-body"> closure in older 9 blog templates when balanced depth is +1
        if len(re.findall(r"<div\b", html)) == len(re.findall(r"</div>", html)) + 1 and '<div class="article-body">' in html:
            html = re.sub(
                r'(</(?:div|section)>)\s*(<footer\s+class="site-footer">)',
                r"\1\n      </div>\n\n      \2",
                html,
                count=1,
            )
        # Special case: public/blog.html may not have a .cluster-links block yet — inject cleanly above site-footer
        if p == "public/blog.html" and 'class="cluster-links"' not in html:
            mesh_block = (
                f'      <section class="cluster-links" style="margin-top:36px; padding:24px; background:#EFECE6; border-radius:20px;">\n'
                f"{SITEWIDE_ECOSYSTEM_HTML}\n"
                f"      </section>\n\n"
            )
            html = html.replace('      <footer class="site-footer">', mesh_block + '      <footer class="site-footer">', 1)
        with open(p, "w", encoding="utf-8") as f:
            f.write(html)
    print(f"Synced JSON-LD & sitewide ecosystem mesh across {len(content_html_files)} pages.")


def sync_manifests():
    # 1. Add the 2 new pillar URLs into sitemap.xml & update all lastmod timestamps
    with open("public/sitemap.xml", "r", encoding="utf-8") as f:
        sm = f.read()

    sm = re.sub(r"<lastmod>[^<]+</lastmod>", f"<lastmod>{NOW_ISO}</lastmod>", sm)
    extra_entries = ""
    for slug, title, caption, img in [
        (
            "rohan-ekam-amenities-specifications",
            "Rohan Ekam Amenities &amp; Level 14 Sky Ground Specifications",
            "50+ amenities across Mula Riverfront boardwalk and Level 14 Double Ground Delight.",
            f"{BASE_URL}/images/optimized/gallery-03.webp",
        ),
        (
            "rohan-ekam-comparison-pros-cons",
            "Rohan Ekam vs West Pune Luxury Projects Comparison Scorecard",
            "Unbiased comparison of Rohan Ekam Balewadi vs Baner and Mahalunge developments.",
            f"{BASE_URL}/images/optimized/hero-riverfront.webp",
        ),
    ]:
        if f"/{slug}</loc>" not in sm:
            extra_entries += f"""  <url>
    <loc>{BASE_URL}/{slug}</loc>
    <lastmod>{NOW_ISO}</lastmod>
    <changefreq>daily</changefreq>
    <priority>0.95</priority>
    <image:image>
      <image:loc>{img}</image:loc>
      <image:title>{title}</image:title>
      <image:caption>{caption}</image:caption>
    </image:image>
  </url>
"""
    if extra_entries:
        sm = sm.replace("</urlset>", extra_entries + "</urlset>", 1)
    with open("public/sitemap.xml", "w", encoding="utf-8") as f:
        f.write(sm)

    # 2. Update feed.xml
    with open("public/feed.xml", "r", encoding="utf-8") as f:
        feed = f.read()
    feed = re.sub(
        r"<lastBuildDate>[^<]+</lastBuildDate>",
        "<lastBuildDate>Sat, 28 Nov 2026 21:30:00 +0530</lastBuildDate>",
        feed,
        count=1,
    )
    new_feed_items = ""
    for slug, title, desc in [
        (
            "rohan-ekam-amenities-specifications",
            "Rohan Ekam Amenities &amp; Specifications | Level 14 Double Ground Delight [2026]",
            "Complete directory of 50+ amenities across Mula Riverfront and Level 14 Sky Ground plus ALUFORM civil specifications.",
        ),
        (
            "rohan-ekam-comparison-pros-cons",
            "Rohan Ekam Comparison, Pros &amp; Cons vs West Pune Luxury Projects [2026]",
            "Side-by-side comparison of Rohan Ekam Balewadi against Baner, Mahalunge, and peer Rohan Builders developments.",
        ),
    ]:
        if f"/{slug}</link>" not in feed:
            new_feed_items += f"""    <item>
      <title>{title}</title>
      <link>{BASE_URL}/{slug}</link>
      <guid>{BASE_URL}/{slug}</guid>
      <pubDate>Sat, 28 Nov 2026 21:30:00 +0530</pubDate>
      <description>{desc}</description>
    </item>
"""
    if new_feed_items:
        feed = re.sub(r"(<atom:link[^>]*/>\s*)", rf"\1\n{new_feed_items}", feed, count=1)
    with open("public/feed.xml", "w", encoding="utf-8") as f:
        f.write(feed)

    # 3. Update llms.txt & llms-full.txt
    with open("public/llms.txt", "r", encoding="utf-8") as f:
        llms = f.read()
    llms = llms.replace("indexing all 31 production URLs", "indexing all 38 canonical production URLs")
    extra_llms_links = (
        "- [Rohan Ekam Amenities & Specifications](https://rohanbuildersekam.com/rohan-ekam-amenities-specifications): Complete 50+ Level 14 Sky Ground & Mula riverfront amenities plus civil engineering specifications.\n"
        "- [Rohan Ekam Comparison, Pros & Cons](https://rohanbuildersekam.com/rohan-ekam-comparison-pros-cons): Unbiased buyer comparison of Rohan Ekam vs Kasturi Balmoral, Supreme Estia, ANP, and sister Rohan projects.\n"
    )
    if "/rohan-ekam-amenities-specifications" not in llms:
        llms = llms.replace("## Knowledge Hub & Market Research Monographs", extra_llms_links + "\n## Knowledge Hub & Market Research Monographs", 1)
    with open("public/llms.txt", "w", encoding="utf-8") as f:
        f.write(llms)

    with open("public/llms-full.txt", "r", encoding="utf-8") as f:
        llms_full = f.read()
    llms_full = llms_full.replace("rising up to 21+ storeys", "rising up to G+32 storeys")
    llms_full = llms_full.replace("https://rohanbuildersekam.com/", "https://rohanbuildersekam.com/")
    with open("public/llms-full.txt", "w", encoding="utf-8") as f:
        f.write(llms_full)

    # 4. Sync representativeQueries in ard.json & ai-catalog.json
    for well_known in ["public/.well-known/ard.json", "public/.well-known/ai-catalog.json"]:
        with open(well_known, "r", encoding="utf-8") as f:
            doc = json.load(f)
        if doc.get("entries"):
            doc["entries"][0]["representativeQueries"] = [
                "Rohan Ekam Balewadi Pune by Rohan Builders",
                "Rohan Ekam Balewadi floor plans and brochure PDF",
                "Rohan Ekam price list and cost sheet 2026",
                "Rohan Ekam MahaRERA P52100052298 and possession date",
                "Rohan Builders projects in Pune",
            ]
        with open(well_known, "w", encoding="utf-8") as f:
            json.dump(doc, f, indent=2, ensure_ascii=False)

    print("Synced sitemap.xml, feed.xml, llms.txt, llms-full.txt, ard.json, ai-catalog.json.")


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


def inject_static_liquid_glass_theme():
    static_files = sorted(
        [
            f"public/{f}"
            for f in os.listdir("public")
            if f.endswith(".html") and f not in {"404.html", "google5f552e45f1282680.html"}
        ]
        + [f"public/blog/{f}" for f in os.listdir("public/blog") if f.endswith(".html")]
    )
    updated = 0
    for path in static_files:
        with open(path, "r", encoding="utf-8") as f:
            txt = f.read()
        txt = re.sub(r'\s*<style id="rohan-ekam-liquid-glass">.*?</style>', "", txt, flags=re.S)
        new_txt = txt.replace("</head>", f"{STATIC_LIQUID_GLASS_STYLE}\n  </head>", 1)
        if new_txt != txt:
            with open(path, "w", encoding="utf-8") as f:
                f.write(new_txt)
            updated += 1
    print(f"Injected liquid-glass animation theme into {updated} static HTML pages.")


def validate_all():
    sitemap = open("public/sitemap.xml", "r", encoding="utf-8").read()
    locs = re.findall(r"<loc>(https://[^<]+)</loc>", sitemap)
    errors = []
    for u in locs:
        if len(u) > len(BASE_URL + "/") and u.endswith("/"):
            errors.append(f"Trailing slash in sitemap: {u}")
    all_html = ["index.html"] + sorted(
        [f"public/{f}" for f in os.listdir("public") if f.endswith(".html") and f not in {"404.html", "google5f552e45f1282680.html"}]
        + [f"public/blog/{f}" for f in os.listdir("public/blog") if f.endswith(".html")]
    )
    for p in all_html:
        txt = open(p, "r", encoding="utf-8").read()
        if "&amp;amp;" in txt:
            errors.append(f"Double-escaped &amp;amp; in {p}")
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
                if node.get("@type") == "Product":
                    if not node.get("image"):
                        errors.append(f"Product missing image in {p}")
                    offers = node.get("offers", {})
                    if not offers.get("priceValidUntil"):
                        errors.append(f"Product Offer missing priceValidUntil in {p}")
    assert not errors, "Validation failed:\n" + "\n".join(errors)
    print(f"VALIDATION PASSED: {len(locs)} sitemap URLs | {len(all_html)} HTML files | 0 JSON-LD, div-balance, or schema errors!")


if __name__ == "__main__":
    upgrade_rohan_builders_projects()
    upgrade_existing_core_clusters()
    create_new_pillar_pages()
    sync_sitewide_mesh_and_jsonld()
    sync_manifests()
    inject_static_liquid_glass_theme()
    validate_all()
