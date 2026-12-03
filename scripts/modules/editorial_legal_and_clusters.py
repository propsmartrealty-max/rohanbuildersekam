"""Shared CSS, E-E-A-T trust attribution, contextual cluster links, and legal compliance deepening."""

from __future__ import annotations

import os
import re

EEAT_STYLE_TAG_ID = "rohan-ekam-eeat-styles"
LEGAL_MARKER_ID = "rohan-ekam-legal-expansion"
EDITORIAL_DEPTH_ID = "rohan-ekam-editorial-depth"
EEAT_BADGE_ID = "rohan-ekam-eeat-verification"

EEAT_STYLES_BLOCK = """<style id="rohan-ekam-eeat-styles">
  .eeat-verify-bar {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 10px 18px;
    padding: 12px 16px;
    margin: 0 0 22px 0;
    background: linear-gradient(135deg, rgba(246, 244, 240, 0.96), rgba(239, 236, 230, 0.88));
    border: 1px solid #D6D3CD;
    border-left: 4px solid #065F46;
    border-radius: 12px;
    font-size: 12.5px;
    line-height: 1.5;
    color: #292524;
  }
  .eeat-verify-bar strong { color: #065F46; }
  .eeat-depth-section {
    background: rgba(255, 255, 255, 0.94);
    border: 1px solid #E5E0D8;
    border-radius: 20px;
    padding: 28px;
    margin: 24px 0;
    box-shadow: 0 12px 32px -12px rgba(28, 25, 23, 0.06);
  }
  .eeat-depth-section h2 {
    font-family: 'Cormorant Garamond', Georgia, serif;
    font-size: 28px;
    line-height: 1.22;
    color: #1C1917;
    margin: 0 0 12px 0;
    border-bottom: 1px solid #E7E5E4;
    padding-bottom: 10px;
  }
  .eeat-depth-section h3 {
    font-size: 17px;
    line-height: 1.35;
    color: #065F46;
    margin: 20px 0 8px 0;
  }
  .eeat-depth-section p {
    font-size: 15px;
    line-height: 1.72;
    color: #292524;
    margin: 0 0 12px 0;
  }
  .eeat-depth-section ul, .eeat-depth-section ol {
    margin: 8px 0 16px 0;
    padding-left: 20px;
    color: #292524;
    font-size: 14.5px;
    line-height: 1.68;
  }
  .eeat-depth-section li { margin-bottom: 6px; }
  .eeat-table-wrap {
    overflow-x: auto;
    margin: 14px 0 18px 0;
    border: 1px solid #E5E0D8;
    border-radius: 12px;
  }
  .eeat-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 13.5px;
    text-align: left;
    background: #FFFDF9;
  }
  .eeat-table th {
    background: #F5F2EB;
    color: #1C1917;
    font-weight: 700;
    padding: 11px 13px;
    border-bottom: 1px solid #D6D3CD;
  }
  .eeat-table td {
    padding: 10px 13px;
    border-bottom: 1px solid #EDE9E0;
    color: #292524;
    vertical-align: top;
  }
  .eeat-table tr:last-child td { border-bottom: none; }
  .eeat-pros-cons {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 14px;
    margin: 16px 0;
  }
  .eeat-box {
    background: #FAF8F5;
    border: 1px solid #E5E0D8;
    border-radius: 14px;
    padding: 16px 18px;
  }
  .eeat-box.pros { border-top: 3px solid #065F46; }
  .eeat-box.tradeoffs { border-top: 3px solid #B45309; }
  .eeat-box h4 {
    margin: 0 0 8px 0;
    font-size: 14px;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    color: #1C1917;
  }
  .eeat-callout {
    background: #F0FDF4;
    border: 1px solid #BBF7D0;
    border-radius: 12px;
    padding: 14px 16px;
    margin-top: 14px;
    font-size: 14px;
    line-height: 1.65;
    color: #14532D;
  }
  @media (max-width: 640px) {
    .eeat-depth-section { padding: 20px 16px; }
    .eeat-depth-section h2 { font-size: 24px; }
  }
</style>"""

# Master catalog of canonical labels so contextual clusters stay crisp & descriptive
ROUTE_LABELS: dict[str, str] = {
    "/": "Rohan Ekam 3D Interactive Showcase",
    "/rohan-ekam-balewadi": "Rohan Ekam Balewadi Master Hub",
    "/rohan-ekam-balewadi/2-bhk": "2 BHK Luxury Residences (770–950 Sq. Ft.)",
    "/rohan-ekam-balewadi/3-bhk": "3 BHK Riverfront Residences (1,144–1,550+ Sq. Ft.)",
    "/rohan-ekam-balewadi/4-bhk": "4 & 4.5 BHK Sky Suites (1,850–2,300+ Sq. Ft.)",
    "/rohan-ekam-balewadi/price-cost-sheet": "All-Inclusive Price & Cost Sheet",
    "/rohan-ekam-balewadi/brochure-floor-plans": "Official Brochure & RERA Floor Plans",
    "/rohan-ekam-balewadi/rera-possession": "MahaRERA Filings & Possession Schedule",
    "/rohan-ekam-balewadi/amenities": "Level 14 Sky Deck & 45+ Amenities",
    "/rohan-ekam-balewadi/reviews-comparison": "Peer Comparison & Balanced Review",
    "/rohan-ekam-balewadi/sample-flat-videos": "Sample Flat Tour & Site Walkthroughs",
    "/rohan-ekam-balewadi/location-map": "Balewadi Address, Metro & Commute Map",
    "/rohan-ekam-balewadi/rohan-builders": "Rohan Builders 30+ Year Track Record",
    "/rohan-ekam-balewadi/baner-balewadi": "Baner–Balewadi Residential Corridor",
    "/rohan-ekam-balewadi/mula-riverfront": "Mula Riverfront 1.2 km Promenade Homes",
    "/rohan-ekam-balewadi/baner-pashan-link-road": "Baner–Pashan Link Road Connectivity",
    "/rohan-ekam-balewadi/baner-corridor": "Near Baner High-Demand Corridor",
    "/rohan-ekam-balewadi/hinjawadi-it-park": "Hinjawadi IT Park 12-Min Commute Guide",
    "/rohan-ekam-balewadi/mahalunge-corridor": "PMC Balewadi vs PMRDA Mahalunge Corridor",
    "/rohan-ekam-balewadi/stadium-wakad-aundh": "Balewadi Stadium, Wakad & Aundh Access",
    "/rohan-ekam-balewadi/new-launch": "Phase 1 & 2 Release Inventory Guide",
    "/rohan-ekam-balewadi/pune-luxury": "West Pune Luxury Estate Benchmark",
    "/rohan-ekam-balewadi/guides": "Pune Buyer Research & Guides Index",
    "/rohan-ekam-balewadi/guides/top-luxury-projects": "Top Baner–Balewadi Projects Benchmark",
    "/rohan-ekam-balewadi/guides/baner-vs-balewadi": "Baner vs Balewadi Investment ROI",
    "/rohan-ekam-balewadi/guides/west-vs-east-pune": "West Pune vs East Pune Corridor Analysis",
    "/rohan-ekam-balewadi/guides/stamp-duty-rera": "Pune Stamp Duty, GST & MahaRERA Guide",
    "/rohan-ekam-balewadi/guides/level-14-sky-ground": "Level 14 Ground Floor in the Sky Monograph",
    "/rohan-ekam-balewadi/guides/rohan-plus-homes": "Rohan PLUS Engineering & Daylight Science",
    "/rohan-ekam-balewadi/guides/balewadi-luxury-hub": "Why Balewadi Leads West Pune Appreciation",
    "/rohan-ekam-balewadi/guides/balewadi-high-street-metro": "Balewadi High Street & Metro Line 3 Impact",
    "/rohan-ekam-balewadi/guides/carpet-area-price": "2, 3 & 4 BHK Carpet Area vs Ticket Matrix",
    "/rohan-ekam-balewadi/guides/nri-investment": "NRI Purchase, FEMA & Repatriation Guide",
    "/rohan-ekam-balewadi/guides/luxury-market-trends": "Pune Luxury Supply & Yield Trends 2026–2027",
    "/rohan-ekam-balewadi/guides/sky-villas-penthouses": "4 BHK Sky Suites & Duplex Penthouses Study",
}

# Focused contextual internal linking per route (eliminates 35-pill repeated footer bloat)
CONTEXTUAL_CLUSTER_MAP: dict[str, tuple[str, list[str]]] = {
    "/rohan-ekam-balewadi": (
        "Navigate Key Rohan Ekam Decisions",
        [
            "/", "/rohan-ekam-balewadi/2-bhk", "/rohan-ekam-balewadi/3-bhk", "/rohan-ekam-balewadi/4-bhk",
            "/rohan-ekam-balewadi/price-cost-sheet", "/rohan-ekam-balewadi/brochure-floor-plans",
            "/rohan-ekam-balewadi/rera-possession", "/rohan-ekam-balewadi/amenities",
            "/rohan-ekam-balewadi/location-map", "/rohan-ekam-balewadi/reviews-comparison",
            "/rohan-ekam-balewadi/mula-riverfront", "/rohan-ekam-balewadi/guides",
        ],
    ),
    "/rohan-ekam-balewadi/2-bhk": (
        "Compare Configurations, Pricing & RERA Plans",
        [
            "/", "/rohan-ekam-balewadi", "/rohan-ekam-balewadi/3-bhk", "/rohan-ekam-balewadi/price-cost-sheet",
            "/rohan-ekam-balewadi/brochure-floor-plans", "/rohan-ekam-balewadi/sample-flat-videos",
            "/rohan-ekam-balewadi/guides/carpet-area-price", "/rohan-ekam-balewadi/guides/rohan-plus-homes",
            "/rohan-ekam-balewadi/guides/stamp-duty-rera",
        ],
    ),
    "/rohan-ekam-balewadi/3-bhk": (
        "Compare Family Floor Plans & Sky Residences",
        [
            "/", "/rohan-ekam-balewadi", "/rohan-ekam-balewadi/2-bhk", "/rohan-ekam-balewadi/4-bhk",
            "/rohan-ekam-balewadi/price-cost-sheet", "/rohan-ekam-balewadi/brochure-floor-plans",
            "/rohan-ekam-balewadi/amenities", "/rohan-ekam-balewadi/guides/carpet-area-price",
            "/rohan-ekam-balewadi/guides/level-14-sky-ground",
        ],
    ),
    "/rohan-ekam-balewadi/4-bhk": (
        "Explore Flagship Penthouses, Riverfront & Architecture",
        [
            "/", "/rohan-ekam-balewadi", "/rohan-ekam-balewadi/3-bhk", "/rohan-ekam-balewadi/mula-riverfront",
            "/rohan-ekam-balewadi/price-cost-sheet", "/rohan-ekam-balewadi/pune-luxury",
            "/rohan-ekam-balewadi/guides/sky-villas-penthouses", "/rohan-ekam-balewadi/guides/level-14-sky-ground",
            "/rohan-ekam-balewadi/guides/nri-investment",
        ],
    ),
    "/rohan-ekam-balewadi/price-cost-sheet": (
        "Evaluate Carpet Areas, Taxes & RERA Milestones",
        [
            "/", "/rohan-ekam-balewadi", "/rohan-ekam-balewadi/2-bhk", "/rohan-ekam-balewadi/3-bhk",
            "/rohan-ekam-balewadi/4-bhk", "/rohan-ekam-balewadi/brochure-floor-plans",
            "/rohan-ekam-balewadi/rera-possession", "/rohan-ekam-balewadi/guides/stamp-duty-rera",
            "/rohan-ekam-balewadi/guides/carpet-area-price",
        ],
    ),
    "/rohan-ekam-balewadi/brochure-floor-plans": (
        "Inspect Layouts, Specifications & Sample Tours",
        [
            "/", "/rohan-ekam-balewadi", "/rohan-ekam-balewadi/2-bhk", "/rohan-ekam-balewadi/3-bhk",
            "/rohan-ekam-balewadi/4-bhk", "/rohan-ekam-balewadi/amenities",
            "/rohan-ekam-balewadi/sample-flat-videos", "/rohan-ekam-balewadi/guides/rohan-plus-homes",
            "/rohan-ekam-balewadi/guides/level-14-sky-ground",
        ],
    ),
    "/rohan-ekam-balewadi/rera-possession": (
        "Verify Builder Credentials, Pricing & Delivery",
        [
            "/", "/rohan-ekam-balewadi", "/rohan-ekam-balewadi/rohan-builders",
            "/rohan-ekam-balewadi/new-launch", "/rohan-ekam-balewadi/price-cost-sheet",
            "/rohan-ekam-balewadi/reviews-comparison", "/rohan-ekam-balewadi/guides/stamp-duty-rera",
            "/rohan-ekam-balewadi/guides/nri-investment",
        ],
    ),
    "/rohan-ekam-balewadi/amenities": (
        "Explore Architecture, Design Science & Riverfront",
        [
            "/", "/rohan-ekam-balewadi", "/rohan-ekam-balewadi/mula-riverfront",
            "/rohan-ekam-balewadi/sample-flat-videos", "/rohan-ekam-balewadi/brochure-floor-plans",
            "/rohan-ekam-balewadi/guides/level-14-sky-ground", "/rohan-ekam-balewadi/guides/rohan-plus-homes",
            "/rohan-ekam-balewadi/guides/sky-villas-penthouses",
        ],
    ),
    "/rohan-ekam-balewadi/reviews-comparison": (
        "Independent Benchmarks & Micro-Market Context",
        [
            "/", "/rohan-ekam-balewadi", "/rohan-ekam-balewadi/mahalunge-corridor",
            "/rohan-ekam-balewadi/rohan-builders", "/rohan-ekam-balewadi/rera-possession",
            "/rohan-ekam-balewadi/guides/top-luxury-projects", "/rohan-ekam-balewadi/guides/baner-vs-balewadi",
            "/rohan-ekam-balewadi/guides/balewadi-luxury-hub",
        ],
    ),
    "/rohan-ekam-balewadi/sample-flat-videos": (
        "Continue Virtual Walkthroughs & Layout Verification",
        [
            "/", "/rohan-ekam-balewadi", "/rohan-ekam-balewadi/2-bhk", "/rohan-ekam-balewadi/3-bhk",
            "/rohan-ekam-balewadi/4-bhk", "/rohan-ekam-balewadi/brochure-floor-plans",
            "/rohan-ekam-balewadi/amenities", "/rohan-ekam-balewadi/location-map",
            "/rohan-ekam-balewadi/guides/rohan-plus-homes",
        ],
    ),
    "/rohan-ekam-balewadi/location-map": (
        "Explore Nearby Micro-Markets & Metro Corridors",
        [
            "/", "/rohan-ekam-balewadi", "/rohan-ekam-balewadi/baner-balewadi",
            "/rohan-ekam-balewadi/hinjawadi-it-park", "/rohan-ekam-balewadi/baner-pashan-link-road",
            "/rohan-ekam-balewadi/stadium-wakad-aundh", "/rohan-ekam-balewadi/mula-riverfront",
            "/rohan-ekam-balewadi/guides/balewadi-high-street-metro",
        ],
    ),
    "/rohan-ekam-balewadi/rohan-builders": (
        "Inspect Developer RERA Filings & Engineering Ethos",
        [
            "/", "/rohan-ekam-balewadi", "/rohan-ekam-balewadi/rera-possession",
            "/rohan-ekam-balewadi/new-launch", "/rohan-ekam-balewadi/reviews-comparison",
            "/rohan-ekam-balewadi/guides/rohan-plus-homes", "/rohan-ekam-balewadi/guides/level-14-sky-ground",
            "/rohan-ekam-balewadi/guides/top-luxury-projects",
        ],
    ),
    "/rohan-ekam-balewadi/baner-balewadi": (
        "Related West Pune Corridors & Market Research",
        [
            "/", "/rohan-ekam-balewadi", "/rohan-ekam-balewadi/baner-corridor",
            "/rohan-ekam-balewadi/baner-pashan-link-road", "/rohan-ekam-balewadi/location-map",
            "/rohan-ekam-balewadi/guides/baner-vs-balewadi", "/rohan-ekam-balewadi/guides/balewadi-luxury-hub",
            "/rohan-ekam-balewadi/guides/balewadi-high-street-metro",
        ],
    ),
    "/rohan-ekam-balewadi/mula-riverfront": (
        "Riverfront Residences, Amenities & Sky Engineering",
        [
            "/", "/rohan-ekam-balewadi", "/rohan-ekam-balewadi/3-bhk", "/rohan-ekam-balewadi/4-bhk",
            "/rohan-ekam-balewadi/amenities", "/rohan-ekam-balewadi/pune-luxury",
            "/rohan-ekam-balewadi/guides/level-14-sky-ground", "/rohan-ekam-balewadi/guides/sky-villas-penthouses",
        ],
    ),
    "/rohan-ekam-balewadi/baner-pashan-link-road": (
        "Compare Baner–Pashan Access & Nearby Hubs",
        [
            "/", "/rohan-ekam-balewadi", "/rohan-ekam-balewadi/baner-corridor",
            "/rohan-ekam-balewadi/baner-balewadi", "/rohan-ekam-balewadi/location-map",
            "/rohan-ekam-balewadi/guides/baner-vs-balewadi", "/rohan-ekam-balewadi/guides/balewadi-luxury-hub",
            "/rohan-ekam-balewadi/guides/west-vs-east-pune",
        ],
    ),
    "/rohan-ekam-balewadi/baner-corridor": (
        "Compare Baner Prices, Inventory & Balewadi Edge",
        [
            "/", "/rohan-ekam-balewadi", "/rohan-ekam-balewadi/baner-balewadi",
            "/rohan-ekam-balewadi/baner-pashan-link-road", "/rohan-ekam-balewadi/price-cost-sheet",
            "/rohan-ekam-balewadi/guides/baner-vs-balewadi", "/rohan-ekam-balewadi/guides/top-luxury-projects",
            "/rohan-ekam-balewadi/guides/luxury-market-trends",
        ],
    ),
    "/rohan-ekam-balewadi/hinjawadi-it-park": (
        "IT Executive Commute, Stadium Access & Floor Plans",
        [
            "/", "/rohan-ekam-balewadi", "/rohan-ekam-balewadi/stadium-wakad-aundh",
            "/rohan-ekam-balewadi/location-map", "/rohan-ekam-balewadi/2-bhk", "/rohan-ekam-balewadi/3-bhk",
            "/rohan-ekam-balewadi/guides/balewadi-high-street-metro", "/rohan-ekam-balewadi/guides/balewadi-luxury-hub",
        ],
    ),
    "/rohan-ekam-balewadi/mahalunge-corridor": (
        "PMC vs PMRDA Comparisons & Peer Reviews",
        [
            "/", "/rohan-ekam-balewadi", "/rohan-ekam-balewadi/mula-riverfront",
            "/rohan-ekam-balewadi/reviews-comparison", "/rohan-ekam-balewadi/price-cost-sheet",
            "/rohan-ekam-balewadi/guides/baner-vs-balewadi", "/rohan-ekam-balewadi/guides/top-luxury-projects",
            "/rohan-ekam-balewadi/guides/balewadi-luxury-hub",
        ],
    ),
    "/rohan-ekam-balewadi/stadium-wakad-aundh": (
        "Sports Complex Corridor, Metro & Family Residences",
        [
            "/", "/rohan-ekam-balewadi", "/rohan-ekam-balewadi/hinjawadi-it-park",
            "/rohan-ekam-balewadi/location-map", "/rohan-ekam-balewadi/2-bhk", "/rohan-ekam-balewadi/3-bhk",
            "/rohan-ekam-balewadi/guides/balewadi-high-street-metro", "/rohan-ekam-balewadi/guides/balewadi-luxury-hub",
        ],
    ),
    "/rohan-ekam-balewadi/new-launch": (
        "Check Phase Approvals, Cost Sheet & Builder History",
        [
            "/", "/rohan-ekam-balewadi", "/rohan-ekam-balewadi/rera-possession",
            "/rohan-ekam-balewadi/price-cost-sheet", "/rohan-ekam-balewadi/brochure-floor-plans",
            "/rohan-ekam-balewadi/rohan-builders", "/rohan-ekam-balewadi/guides/stamp-duty-rera",
            "/rohan-ekam-balewadi/guides/luxury-market-trends",
        ],
    ),
    "/rohan-ekam-balewadi/pune-luxury": (
        "Pune Ultra-Luxury Residences & Investment Guides",
        [
            "/", "/rohan-ekam-balewadi", "/rohan-ekam-balewadi/4-bhk", "/rohan-ekam-balewadi/mula-riverfront",
            "/rohan-ekam-balewadi/guides/west-vs-east-pune", "/rohan-ekam-balewadi/guides/luxury-market-trends",
            "/rohan-ekam-balewadi/guides/sky-villas-penthouses", "/rohan-ekam-balewadi/guides/nri-investment",
        ],
    ),
    "/rohan-ekam-balewadi/guides": (
        "Core Project Decision Pages",
        [
            "/", "/rohan-ekam-balewadi", "/rohan-ekam-balewadi/2-bhk", "/rohan-ekam-balewadi/3-bhk",
            "/rohan-ekam-balewadi/4-bhk", "/rohan-ekam-balewadi/price-cost-sheet",
            "/rohan-ekam-balewadi/brochure-floor-plans", "/rohan-ekam-balewadi/rera-possession",
            "/rohan-ekam-balewadi/location-map", "/rohan-ekam-balewadi/reviews-comparison",
        ],
    ),
    "/rohan-ekam-balewadi/guides/top-luxury-projects": (
        "Compare Benchmarks & Project Specifications",
        [
            "/", "/rohan-ekam-balewadi", "/rohan-ekam-balewadi/guides",
            "/rohan-ekam-balewadi/reviews-comparison", "/rohan-ekam-balewadi/pune-luxury",
            "/rohan-ekam-balewadi/guides/baner-vs-balewadi", "/rohan-ekam-balewadi/guides/balewadi-luxury-hub",
            "/rohan-ekam-balewadi/guides/luxury-market-trends",
        ],
    ),
    "/rohan-ekam-balewadi/guides/baner-vs-balewadi": (
        "Explore Corridor Pages & Investment Studies",
        [
            "/", "/rohan-ekam-balewadi", "/rohan-ekam-balewadi/guides",
            "/rohan-ekam-balewadi/baner-balewadi", "/rohan-ekam-balewadi/baner-corridor",
            "/rohan-ekam-balewadi/guides/balewadi-luxury-hub", "/rohan-ekam-balewadi/guides/top-luxury-projects",
            "/rohan-ekam-balewadi/guides/west-vs-east-pune",
        ],
    ),
    "/rohan-ekam-balewadi/guides/west-vs-east-pune": (
        "Pune Micro-Market Benchmarks & HNI Research",
        [
            "/", "/rohan-ekam-balewadi", "/rohan-ekam-balewadi/guides",
            "/rohan-ekam-balewadi/pune-luxury", "/rohan-ekam-balewadi/hinjawadi-it-park",
            "/rohan-ekam-balewadi/guides/luxury-market-trends", "/rohan-ekam-balewadi/guides/baner-vs-balewadi",
            "/rohan-ekam-balewadi/guides/nri-investment",
        ],
    ),
    "/rohan-ekam-balewadi/guides/stamp-duty-rera": (
        "Financial Planning, Cost Sheet & MahaRERA Filings",
        [
            "/", "/rohan-ekam-balewadi", "/rohan-ekam-balewadi/guides",
            "/rohan-ekam-balewadi/price-cost-sheet", "/rohan-ekam-balewadi/rera-possession",
            "/rohan-ekam-balewadi/guides/carpet-area-price", "/rohan-ekam-balewadi/guides/nri-investment",
            "/rohan-ekam-balewadi/new-launch",
        ],
    ),
    "/rohan-ekam-balewadi/guides/level-14-sky-ground": (
        "Architectural Deep Dives & Sky Suite Residences",
        [
            "/", "/rohan-ekam-balewadi", "/rohan-ekam-balewadi/guides",
            "/rohan-ekam-balewadi/amenities", "/rohan-ekam-balewadi/mula-riverfront",
            "/rohan-ekam-balewadi/guides/rohan-plus-homes", "/rohan-ekam-balewadi/guides/sky-villas-penthouses",
            "/rohan-ekam-balewadi/brochure-floor-plans",
        ],
    ),
    "/rohan-ekam-balewadi/guides/rohan-plus-homes": (
        "Floor Plans, Walkthroughs & Sky Engineering",
        [
            "/", "/rohan-ekam-balewadi", "/rohan-ekam-balewadi/guides",
            "/rohan-ekam-balewadi/brochure-floor-plans", "/rohan-ekam-balewadi/sample-flat-videos",
            "/rohan-ekam-balewadi/guides/level-14-sky-ground", "/rohan-ekam-balewadi/guides/carpet-area-price",
            "/rohan-ekam-balewadi/rohan-builders",
        ],
    ),
    "/rohan-ekam-balewadi/guides/balewadi-luxury-hub": (
        "Infrastructure Drivers & Corridor Comparisons",
        [
            "/", "/rohan-ekam-balewadi", "/rohan-ekam-balewadi/guides",
            "/rohan-ekam-balewadi/baner-balewadi", "/rohan-ekam-balewadi/mahalunge-corridor",
            "/rohan-ekam-balewadi/guides/balewadi-high-street-metro", "/rohan-ekam-balewadi/guides/baner-vs-balewadi",
            "/rohan-ekam-balewadi/guides/top-luxury-projects",
        ],
    ),
    "/rohan-ekam-balewadi/guides/balewadi-high-street-metro": (
        "Transit Maps, IT Park Commutes & Hub Prices",
        [
            "/", "/rohan-ekam-balewadi", "/rohan-ekam-balewadi/guides",
            "/rohan-ekam-balewadi/location-map", "/rohan-ekam-balewadi/hinjawadi-it-park",
            "/rohan-ekam-balewadi/stadium-wakad-aundh", "/rohan-ekam-balewadi/guides/balewadi-luxury-hub",
            "/rohan-ekam-balewadi/guides/luxury-market-trends",
        ],
    ),
    "/rohan-ekam-balewadi/guides/carpet-area-price": (
        "Unit Specifications, Cost Sheet & Stamp Duty",
        [
            "/", "/rohan-ekam-balewadi", "/rohan-ekam-balewadi/guides",
            "/rohan-ekam-balewadi/2-bhk", "/rohan-ekam-balewadi/3-bhk", "/rohan-ekam-balewadi/4-bhk",
            "/rohan-ekam-balewadi/price-cost-sheet", "/rohan-ekam-balewadi/guides/stamp-duty-rera",
        ],
    ),
    "/rohan-ekam-balewadi/guides/nri-investment": (
        "Taxation, Builder Reliability & Luxury Trends",
        [
            "/", "/rohan-ekam-balewadi", "/rohan-ekam-balewadi/guides",
            "/rohan-ekam-balewadi/rera-possession", "/rohan-ekam-balewadi/rohan-builders",
            "/rohan-ekam-balewadi/guides/stamp-duty-rera", "/rohan-ekam-balewadi/guides/luxury-market-trends",
            "/rohan-ekam-balewadi/guides/sky-villas-penthouses",
        ],
    ),
    "/rohan-ekam-balewadi/guides/luxury-market-trends": (
        "Macro Analysis, Luxury Residences & Benchmarks",
        [
            "/", "/rohan-ekam-balewadi", "/rohan-ekam-balewadi/guides",
            "/rohan-ekam-balewadi/pune-luxury", "/rohan-ekam-balewadi/new-launch",
            "/rohan-ekam-balewadi/guides/west-vs-east-pune", "/rohan-ekam-balewadi/guides/top-luxury-projects",
            "/rohan-ekam-balewadi/guides/balewadi-high-street-metro",
        ],
    ),
    "/rohan-ekam-balewadi/guides/sky-villas-penthouses": (
        "4 BHK Sky Suites, Riverfront & Level 14",
        [
            "/", "/rohan-ekam-balewadi", "/rohan-ekam-balewadi/guides",
            "/rohan-ekam-balewadi/4-bhk", "/rohan-ekam-balewadi/mula-riverfront",
            "/rohan-ekam-balewadi/amenities", "/rohan-ekam-balewadi/guides/level-14-sky-ground",
            "/rohan-ekam-balewadi/guides/rohan-plus-homes",
        ],
    ),
}


def build_eeat_verify_bar(topic_scope: str) -> str:
    return f'''<div id="{EEAT_BADGE_ID}" class="eeat-verify-bar">
  <span><strong>Editorial &amp; Statutory Verification:</strong> Reviewed by <strong>Rohan Ekam Research &amp; Advisory Desk</strong> (MahaRERA Authorised Partner <code>A031262401295</code>) &bull; Scope: {topic_scope}</span>
  <span><strong>Primary Sources:</strong> MahaRERA <code>P52100052298</code> / <code>PR1261012502532</code> &bull; PMC Ward Balewadi &bull; Updated Dec 2026</span>
</div>'''


def build_contextual_cluster_html(route: str, tag: str = "section") -> str:
    heading, targets = CONTEXTUAL_CLUSTER_MAP.get(
        route,
        (
            "Related Rohan Ekam Research",
            ["/", "/rohan-ekam-balewadi", "/rohan-ekam-balewadi/guides"],
        ),
    )
    pills = "\n".join(
        f'          <a href="{t}" class="cluster-pill">{ROUTE_LABELS.get(t, t)}</a>'
        for t in targets
    )
    return (
        f'<{tag} class="cluster-links">\n'
        f"        <h2>{heading}</h2>\n"
        f'        <div class="cluster-pills">\n'
        f"{pills}\n"
        f"        </div>\n"
        f"      </{tag}>"
    )


def replace_cluster_links_block(html: str, route: str) -> str:
    """Safely replace the balanced outer <div|section class="cluster-links">...</div|section> block."""
    m = re.search(r'<(div|section)\s+class="cluster-links"[^>]*>', html)
    if not m:
        return html
    tag = m.group(1)
    start = m.start()
    pos = m.end()
    depth = 1
    token_re = re.compile(rf"<(/?){tag}\b[^>]*>", re.IGNORECASE)
    while depth > 0:
        tm = token_re.search(html, pos)
        if not tm:
            return html
        if tm.group(1) == "/":
            depth -= 1
            if depth == 0:
                end = tm.end()
                return html[:start] + build_contextual_cluster_html(route, tag=tag) + html[end:]
        else:
            depth += 1
        pos = tm.end()
    return html


def inject_eeat_styles(html: str) -> str:
    html = re.sub(
        rf'\s*<style id="{EEAT_STYLE_TAG_ID}">.*?</style>',
        "",
        html,
        flags=re.S,
    )
    return html.replace("</head>", f"    {EEAT_STYLES_BLOCK}\n  </head>", 1)


LEGAL_EXPANSIONS: dict[str, str] = {
    "public/disclaimer.html": f'''<section id="{LEGAL_MARKER_ID}">
        <h2>5. Complete MahaRERA Registration Matrix &amp; Buyer Verification Walkthrough</h2>
        <p>Under the Real Estate (Regulation and Development) Act, 2016 (Maharashtra RERA), every prospective buyer is strongly advised to verify sanctioned tower schedules, quarter-by-quarter construction certificates, and land title disclosures independently before paying a booking token. The table below summarizes the verified registration records applicable to Rohan Ekam Balewadi:</p>
        <div class="eeat-table-wrap">
          <table class="eeat-table">
            <thead>
              <tr>
                <th>Entity / Phase</th>
                <th>MahaRERA Registration ID</th>
                <th>Legal Role</th>
                <th>Verification Portal</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td><strong>Rohan Ekam — Phase 1</strong></td>
                <td><code>P52100052298</code></td>
                <td>Registered Residential Development (Promoter: Rohan Builders (India) Pvt. Ltd.)</td>
                <td><a href="https://maharera.mahaonline.gov.in" target="_blank" rel="noreferrer">maharera.mahaonline.gov.in</a></td>
              </tr>
              <tr>
                <td><strong>Rohan Ekam — Phase 2</strong></td>
                <td><code>PR1261012502532</code></td>
                <td>Registered Residential Expansion Phase (Balewadi Riverfront Sector)</td>
                <td><a href="https://maharera.mahaonline.gov.in" target="_blank" rel="noreferrer">maharera.mahaonline.gov.in</a></td>
              </tr>
              <tr>
                <td><strong>Authorised Channel Partner</strong></td>
                <td><code>A031262401295</code></td>
                <td>Authorised Real Estate Agent / Relationship Advisory Desk (Not Promoter)</td>
                <td>MahaRERA Agent Registry</td>
              </tr>
            </tbody>
          </table>
        </div>
        <ol>
          <li>Open <a href="https://maharera.mahaonline.gov.in" target="_blank" rel="noreferrer">maharera.mahaonline.gov.in</a> and select <em>Registration &rarr; Registered Projects</em>.</li>
          <li>Enter registration number <strong>P52100052298</strong> or <strong>PR1261012502532</strong> to retrieve official project filings.</li>
          <li>Inspect the <strong>Uploaded Documents</strong> section for Form 1 (Architect Certificate), Form 2 (Engineer Certificate), Form 3 (Chartered Accountant financial audit), sanctioned building plans, and legal title report.</li>
          <li>Verify the declared <strong>Proposed Completion Date</strong> and updated Quarterly Progress Reports (QPRs) prior to signing the Allotment Letter or Registered Agreement for Sale.</li>
        </ol>

        <h2>6. Conceptual Visuals, Daylight Renders &amp; Section 14 Clarification</h2>
        <p>All 3D sky-deck renders, twilight riverfront panoramas, walkthrough animations, furniture placements in sample flats, and Level 14 landscape illustrations displayed on this website are artistic visualisations prepared prior to final site finishing. In accordance with Section 14 of RERA, actual internal dimensions, wall thicknesses, electrical point positions, and permanent fixtures are strictly governed by the technical Annexures executed in the signed Agreement for Sale with the promoter.</p>

        <h2>7. Environmental Approvals, PMC Zoning &amp; External Civic Infrastructure</h2>
        <p>Rohan Ekam lies within Pune Municipal Corporation (PMC) Balewadi ward limits (PIN 411045) along the Mula River corridor. References to surrounding public infrastructure—including <strong>Pune Metro Line 3 (PMRDA / PITCL)</strong>, Mula Riverfront development plans, regional DP road widening, and IT Park expressways—reflect published civic planning milestones whose execution timelines lie solely with statutory government authorities, not the private promoter.</p>

        <h2>8. Zero Buyer Brokerage Policy &amp; Verification Desk</h2>
        <p>The Authorised Channel Partner relationship desk operates under a verified marketing mandate (MahaRERA Agent Registration <code>A031262401295</code>) and charges <strong>zero direct brokerage fees</strong> from primary homebuyers during site visits, unit blocking, or developer desk allotment at Rohan Ekam. For document clarifications, certified QPR links, or compliance concerns, message/call the Relationship Desk directly on WhatsApp at <a href="https://wa.me/917744009295" target="_blank" rel="noreferrer"><strong>+91 7744009295</strong></a>, submit an inquiry on our official portal, or consult the <a href="/rohan-ekam-balewadi/rera-possession">RERA &amp; Possession Status Hub</a>. Note further that bank home loan sanctions, sub-registrar stamp duty concessions (including women homebuyer rebates), and interest rate determinations depend on individual borrower KYC and lender policies at disbursement time.</p>
      </section>''',
    "public/terms.html": f'''<section id="{LEGAL_MARKER_ID}">
        <h2>6. Allotment Process, Agreement for Sale &amp; RERA Governance</h2>
        <p>Submitting an online inquiry form, downloading an illustrative brochure, or scheduling a private site tour on <strong>rohanbuildersekam.com</strong> does not automatically reserve inventory or lock unit pricing. Formal allotment takes place exclusively at the authorised sales gallery against written KYC verification, booking instrument realization, and issuance of an official Allotment Letter by the promoter, <strong>Rohan Builders (India) Pvt. Ltd.</strong></p>
        <ul>
          <li><strong>Statutory Carpet Area Standard:</strong> All apartment areas communicated prior to booking refer to RERA-defined net usable floor area inside apartment walls plus exclusive balcony areas where demarcated, excluding external walls and common shafts.</li>
          <li><strong>Modification Restrictions:</strong> Structural slabs, load-bearing shear walls (including monolithic aluminium formwork walls), and external facade elevations cannot be altered post-allotment under society and MahaRERA structural covenants.</li>
        </ul>

        <h2>7. Statutory Taxes, Possession Windows &amp; Cancellation Framework</h2>
        <p>All base unit consideration figures exclude statutory government levies and society corpus charges applicable on execution dates:</p>
        <div class="eeat-table-wrap">
          <table class="eeat-table">
            <thead>
              <tr>
                <th>Charge Component</th>
                <th>Statutory Governing Body / Benchmark</th>
                <th>Buyer Responsibility</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td>Stamp Duty &amp; Metro Cess</td>
                <td>Department of Registration &amp; Stamps, Maharashtra (7% standard / 6% eligible female buyer + 1% Pune Metro Cess)</td>
                <td>Payable prior to Agreement for Sale registration</td>
              </tr>
              <tr>
                <td>Goods &amp; Services Tax (GST)</td>
                <td>5% applicable on under-construction residential units (&ge; ₹45 Lakhs) without ITC</td>
                <td>Calculated on construction milestone demand notes</td>
              </tr>
              <tr>
                <td>Legal, Registration &amp; Society</td>
                <td>₹30,000 capped State registration fee plus society formation / maintenance advance</td>
                <td>Detailed in official Developer Cost Sheet before booking</td>
              </tr>
            </tbody>
          </table>
        </div>
        <p>Grace periods, force-majeure extensions recognised under MahaRERA, and cancellation / refund interest rules follow Model Agreement clauses prescribed under the Maharashtra Real Estate (Regulation and Development) Rules, 2017.</p>

        <h2>8. Permitted Use, Anti-Scraping &amp; External Portal Links</h2>
        <p>Users may view, print, and consult project guides for personal or family residential evaluation. Automated crawling designed for commercial lead harvesting, deceptive brand impersonation, or unauthorized framing of content assets is strictly prohibited. Links pointing to external statutory portals such as <a href="https://maharera.mahaonline.gov.in" target="_blank" rel="noreferrer">maharera.mahaonline.gov.in</a> are provided solely for transparent verification.</p>
      </section>''',
    "public/privacy-policy.html": f'''<section id="{LEGAL_MARKER_ID}">
        <h2>8. Digital Personal Data Protection (DPDP) Act 2023 Compliance Matrix</h2>
        <p>In alignment with India's <strong>Digital Personal Data Protection Act, 2023 (DPDP Act)</strong>, our Authorised Relationship Desk processes inquiry details strictly on the basis of explicit user consent (<em>Notice &amp; Consent</em>) for responding to specific property information requests regarding Rohan Ekam Balewadi. We follow data minimization, strict purpose limitation, and non-sale of contact records to unrelated aggregators.</p>
        <div class="eeat-table-wrap">
          <table class="eeat-table">
            <thead>
              <tr>
                <th>Data Category</th>
                <th>Specific Purpose</th>
                <th>Retention Window</th>
                <th>Deletion Trigger</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td>Name, Phone &amp; Email Inquiry</td>
                <td>Sharing requested brochure, cost sheet &amp; scheduling requested site visit</td>
                <td>Up to 24 months post last active inquiry or immediately upon withdrawal</td>
                <td>Opt-out request via Relationship Desk (+91 7744009295)</td>
              </tr>
              <tr>
                <td>Configuration Preference (2/3/4 BHK)</td>
                <td>Routing relevant floor plan &amp; price sheet matching buyer requirement</td>
                <td>Active advisory lifecycle only</td>
                <td>Account suppression within 7 working days</td>
              </tr>
              <tr>
                <td>Edge Security Logs (Cloudflare)</td>
                <td>DDoS mitigation, TLS enforcement &amp; automated bot protection</td>
                <td>Transient security window per infrastructure log policy</td>
                <td>Automatic rolling purge</td>
              </tr>
            </tbody>
          </table>
        </div>

        <h2>9. NRI &amp; Overseas Buyer Privacy Safeguards</h2>
        <p>Non-Resident Indian (NRI) and Overseas Citizen of India (OCI) buyers submitting inquiries from the US, UK, UAE, Singapore, or Europe receive communications strictly via encrypted email or user-initiated WhatsApp consultations. We do not collect NRE/NRO banking credentials, PAN numbers, or passport scans through public website inquiry forms—KYC documentation is collected exclusively in person or via verified developer legal portals at the formal allotment stage.</p>

        <h2>10. Exercising Data Principal Rights &amp; Grievance Redressal</h2>
        <p>As a Data Principal, you hold the statutory right to access a summary of stored contact details, request correction of inaccurate records, withdraw prior callback consent, or request permanent erasure. Please submit your registered phone number to the Authorised Relationship Desk via WhatsApp at <a href="https://wa.me/917744009295?text=DPDP%20Data%20Request%20-%20Rohan%20Ekam" target="_blank" rel="noreferrer"><strong>+91 7744009295</strong></a> with reference <strong>"DPDP Data Request — Rohan Ekam"</strong>; all verified requests are acknowledged and resolved within 7 business days. Review our complete disclosures on <a href="/terms">Terms &amp; Conditions</a> and the <a href="/disclaimer">MahaRERA Disclaimer</a>.</p>
      </section>''',
}


def harden_legal_pages() -> list[str]:
    updated = []
    for path, expansion_html in LEGAL_EXPANSIONS.items():
        if not os.path.exists(path):
            continue
        html = open(path, "r", encoding="utf-8").read()
        html = inject_eeat_styles(html)
        html = re.sub(
            rf'\s*<section id="{LEGAL_MARKER_ID}">.*?</section>',
            "",
            html,
            flags=re.S,
        )
        anchor = '<div class="footer-note">'
        if anchor in html:
            html = html.replace(anchor, f"{expansion_html}\n\n        {anchor}", 1)
        open(path, "w", encoding="utf-8").write(html)
        updated.append(path)
    return updated
