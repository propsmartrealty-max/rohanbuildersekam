#!/usr/bin/env python3
"""Programmatic Google SERP CTR & Rich-Result Hardening across all canonical routes."""

from __future__ import annotations

import json
import os
import re

from datetime import datetime, timedelta, timezone

FRESH_ISO = datetime.now(timezone(timedelta(hours=5, minutes=30))).replace(microsecond=0).isoformat()

# Exact CTR-engineered Title (46-59 chars, zero SERP truncation) & Description (132-158 chars)
# Keys map directly to file paths relative to repo root ("index.html" or "public/<route>.html")
SERP_MAP: dict[str, tuple[str, str]] = {
    "index.html": (
        "Rohan Ekam Balewadi Pune by Rohan Builders | ₹1.45 Cr*",
        "Rohan Ekam Balewadi 3D showcase (MahaRERA P52100052298). 13-acre Mula riverfront 2, 3 & 4 BHK flats with Level 14 Sky Ground from ₹1.45 Cr*. View Plans →",
    ),
    "public/rohan-ekam-balewadi.html": (
        "Flats in Balewadi Pune | Rohan Ekam 2, 3 & 4 BHK ₹1.45 Cr*",
        "Explore flats in Balewadi behind High Street (PIN 411045) at Rohan Ekam. 13-acre Mula riverfront, Mivan specs, APF banks & Dec 2027 RERA possession →",
    ),
    "public/rohan-ekam-balewadi/2-bhk.html": (
        "Rohan Ekam 2 BHK Balewadi Price & Floor Plan | ₹1.45 Cr*",
        "Spacious 2 BHK flats in Balewadi (850–950 sq.ft RERA carpet) at Rohan Ekam. Zero corridor waste, cross-ventilation & Mula River views from ₹1.45 Cr* →",
    ),
    "public/rohan-ekam-balewadi/3-bhk.html": (
        "Rohan Ekam 3 BHK Balewadi Price & Floor Plans | ₹1.95 Cr*",
        "Compare 3 BHK Type 1/2/3 floor plans in Balewadi (1,150–1,480 sq.ft) at Rohan Ekam from ₹1.95 Cr*. 26-ft living salons, river decks & Level 14 Sky Ground →",
    ),
    "public/rohan-ekam-balewadi/4-bhk.html": (
        "Rohan Ekam 4 BHK & Penthouse Price Balewadi | ₹2.75 Cr*",
        "4 & 4.5 BHK Sky Suites & duplex penthouses in Balewadi–Baner (1,850–2,300 sq.ft) from ₹2.75 Cr*. 270° Mula River vistas & staff suite. View Sky Plans →",
    ),
    "public/rohan-ekam-balewadi/price-cost-sheet.html": (
        "Rohan Ekam Price List & Cost Sheet [2026] | ₹1.45 Cr*+",
        "Exact 2026 Rohan Ekam Balewadi cost sheet: 2 BHK ₹1.45 Cr*, 3 BHK ₹1.95 Cr*, 4 BHK ₹2.75 Cr*, 6% stamp duty, 5% GST & CLP schedule. Get Cost Sheet →",
    ),
    "public/rohan-ekam-balewadi/brochure-floor-plans.html": (
        "Rohan Ekam Brochure PDF & Floor Plans | Rohan Builders",
        "Download official Rohan Ekam Balewadi brochure PDF, dimensioned 2/3/4.5 BHK floor plans & 13-acre masterplan verified under MahaRERA P52100052298 →",
    ),
    "public/rohan-ekam-balewadi/rera-possession.html": (
        "Rohan Ekam Possession Date Dec 2027 & RERA P52100052298",
        "Verified Rohan Ekam Balewadi possession schedule (Dec 2027 Phase 1 / Dec 2028) & MahaRERA P52100052298 / PR1261012502532 filings. Verify QPR & reviews →",
    ),
    "public/rohan-ekam-balewadi/amenities.html": (
        "Rohan Ekam Amenities & Specs | Level 14 Sky Ground",
        "Explore 36+ amenities at Rohan Ekam Balewadi: Level 14 Sky Ground, 50m Olympic pool, Mivan construction, acoustic glazing & EV bays. Check Full Specs →",
    ),
    "public/rohan-ekam-balewadi/reviews-comparison.html": (
        "Rohan Ekam Reviews, Pros & Cons vs West Pune [2026]",
        "Honest buyer scorecard comparing Rohan Ekam Balewadi vs Kasturi Balmoral, Supreme Estia, ANP & Mahalunge: PMC water, density, carpet efficiency & ROI →",
    ),
    "public/rohan-ekam-balewadi/sample-flat-videos.html": (
        "Rohan Ekam Sample Flat, Videos & Site Status [2026]",
        "Watch 6 official Rohan Ekam Balewadi walkthrough videos, verify live construction status & book a guided sample flat tour in Pune 411045 (+91 7744009295) →",
    ),
    "public/rohan-ekam-balewadi/4-5-bhk.html": (
        "Rohan Ekam 4.5 BHK Balewadi | Sky Villas & Duplex Price",
        "Explore Rohan Ekam 4.5 BHK sky villas & duplexes in Balewadi (2,033–2,150 sq.ft. carpet) from ₹3.55 Cr*+. Private study, staff suite & Mula river views →",
    ),
    "public/rohan-ekam-balewadi/master-plan-towers.html": (
        "Rohan Ekam Balewadi Master Plan | 9 Towers & 13 Acres",
        "Inspect Rohan Ekam's 13-acre Balewadi master plan: 9 towers (A–I), 80% open riverfront greens, Level 14 sky-bridge & Phase 1/2 zoning. View Site Plan →",
    ),
    "public/rohan-ekam-balewadi/construction-status.html": (
        "Rohan Ekam Construction Status | Balewadi Tower Progress",
        "Track Rohan Ekam Balewadi construction status & Mivan ALUFORM slab cycles across Phase 1 (P52100052298) & Phase 2 (PR1261012502532). Check Handover →",
    ),
    "public/rohan-ekam-balewadi/specifications.html": (
        "Rohan Ekam Specifications | Interiors & Civil Specs [2026]",
        "Verify Rohan Ekam Balewadi specifications: ALUFORM monolithic RCC, acoustic double glazing, Kohler fittings, digital locks & EV bays. View Full Specs →",
    ),
    "public/rohan-ekam-balewadi/payment-plan-home-loan.html": (
        "Rohan Ekam Payment Plan & Home Loan | CLP & Banks [2026]",
        "Download Rohan Ekam Balewadi CLP payment schedule, 10% booking milestones, SBI/HDFC/ICICI APF home loans & 7% stamp duty breakup. Calculate EMI →",
    ),
    "public/rohan-ekam-balewadi/site-visit.html": (
        "Rohan Ekam Balewadi Site Visit | Book Sample Flat Tour",
        "Book an official Rohan Ekam Balewadi Experience Centre & sample flat tour (10 AM–7 PM IST, PIN 411045). Direct Priority Desk: +91 7744009295 →",
    ),
    "public/rohan-ekam-balewadi/phase-1-vs-phase-2.html": (
        "Rohan Ekam Phase 1 vs Phase 2 | RERA, Towers & Possession",
        "Compare Rohan Ekam Phase 1 (P52100052298) vs Phase 2 (PR1261012502532) in Balewadi: 2/3/4/4.5 BHK mix, riverfront views, CLP slabs & handover dates →",
    ),
    "public/rohan-ekam-balewadi/clubhouse-pool.html": (
        "Rohan Ekam Clubhouse & 50m Olympic Pool | Sports & Sky Club",
        "Tour Rohan Ekam Balewadi's double-height clubhouse, 50m Olympic infinity pool, indoor badminton/squash courts, theatre & Level 14 sky lounges. View →",
    ),
    "public/rohan-ekam-balewadi/carpet-area-dimensions.html": (
        "Rohan Ekam Room Dimensions & Carpet Efficiency | 2–4.5 BHK",
        "Check room-by-room dimensions, balcony depths & zero-waste Rohan PLUS carpet efficiency across 2, 3, 4 & 4.5 BHK flats at Rohan Ekam Balewadi →",
    ),
    "public/rohan-ekam-balewadi/maintenance-charges-corpus.html": (
        "Rohan Ekam Maintenance Charges, Corpus & Society Fees",
        "Understand Rohan Ekam Balewadi monthly maintenance, possession-stage corpus fund, PMC municipal water & solar/STP society cost savings. Check Now →",
    ),
    "public/rohan-ekam-balewadi/rental-yield-resale.html": (
        "Rohan Ekam Balewadi Rental Yield, Rent & Resale ROI [2026]",
        "Analyze expected monthly rent, corporate/NRI lease demand & 2026–2030 resale ROI at Rohan Ekam Balewadi near Metro Line 3 & Hinjawadi IT Park →",
    ),
    "public/rohan-ekam-balewadi/guides/schools-hospitals-balewadi.html": (
        "Schools, Colleges & Hospitals Near Rohan Ekam Balewadi",
        "Verified drive times from Rohan Ekam Balewadi (411045) to top CBSE/ICSE schools, NICMAR, MITCON, Jupiter Hospital & Manipal Hospital Baner →",
    ),
    "public/rohan-ekam-balewadi/guides/it-commute-balewadi.html": (
        "Balewadi IT Commute Guide | Rohan Ekam to Hinjawadi & Baner",
        "Daily commute guide from Rohan Ekam Balewadi to Hinjawadi Phases 1–3, Baner tech parks, Balewadi High Street MNCs & Metro Line 3 stations →",
    ),
    "public/rohan-ekam-balewadi/guides/riverfront-microclimate-living.html": (
        "Mula Riverfront Living at Rohan Ekam | Flood-Line & Cooling",
        "How Rohan Ekam Balewadi combines Mula Riverfront flood-line setbacks, 1.2 km green riparian buffer & Rohan PLUS cross-ventilation for cooler living →",
    ),
    "public/rohan-ekam-balewadi/location-map.html": (
        "Rohan Ekam Balewadi Address, Location Map & PIN 411045",
        "Verified Rohan Ekam address behind Balewadi High Street (18.5772, 73.7661): 4 mins Metro Line 3, 5 mins NH-48 & 12 mins Hinjawadi IT Park. View Map →",
    ),
    "public/rohan-ekam-balewadi/rohan-builders.html": (
        "Rohan Builders Pune | CRISIL DA2+ Projects & Ekam [2026]",
        "30+ years of CRISIL DA2+ delivery by Rohan Builders Pune (Rohan Ekam Balewadi, Leher, Ananta, Nidita). Verify track record, ratings & ₹1.45 Cr* homes →",
    ),
    "public/rohan-ekam-balewadi/baner-balewadi.html": (
        "Luxury Flats in Baner Balewadi | Rohan Ekam ₹1.45 Cr*",
        "Compare luxury flats in Baner–Balewadi at Rohan Ekam: 13-acre PMC Mula riverfront, Level 14 Sky Ground & Ar. Sanjay Mohe design (P52100052298). View Plans →",
    ),
    "public/rohan-ekam-balewadi/mula-riverfront.html": (
        "Riverfront Flats in Pune | Rohan Ekam 13-Acre Sanctuary",
        "Rare 13-acre Mula riverfront flats in Balewadi, West Pune with 1.2 km boardwalk & Level 14 Sky Ground by Ar. Sanjay Mohe. 2/3/4 BHK from ₹1.45 Cr* →",
    ),
    "public/rohan-ekam-balewadi/baner-pashan-link-road.html": (
        "Flats in Baner Pashan Link Road | Rohan Ekam ₹1.45 Cr*",
        "Upgrading near Baner–Pashan Link Road? Compare Rohan Ekam 13-acre riverfront homes 7 mins away with PMC water & Level 14 Sky Ground. Explore Layouts →",
    ),
    "public/rohan-ekam-balewadi/baner-corridor.html": (
        "Flats in Baner Pune | 2, 3 & 4 BHK Luxury From ₹1.45 Cr*",
        "Searching luxury flats in Baner Pune? Rohan Ekam lies 7 mins off Baner Road on 13 riverfront acres with Ar. Sanjay Mohe Sky Ground. Explore Layouts →",
    ),
    "public/rohan-ekam-balewadi/hinjawadi-it-park.html": (
        "Flats Near Hinjawadi IT Park | 12 Mins to Rohan Ekam",
        "Skip highway bottlenecks—12 mins from Hinjawadi Phase 1 IT Park to Rohan Ekam Balewadi riverfront. PMC water, 2/3/4 BHK from ₹1.45 Cr*. View Commute →",
    ),
    "public/rohan-ekam-balewadi/mahalunge-corridor.html": (
        "Flats Near Mahalunge Pune | PMC Balewadi Homes ₹1.45 Cr*",
        "Compare PMRDA Mahalunge townships vs PMC Rohan Ekam Balewadi: municipal water, 13 riverfront acres & 0% waste PLUS homes from ₹1.45 Cr*. Compare Now →",
    ),
    "public/rohan-ekam-balewadi/stadium-wakad-aundh.html": (
        "Flats Near Balewadi Stadium, Wakad & Aundh | Ekam",
        "Check 5–12 min commute from Rohan Ekam Balewadi to Sports Complex, Metro Line 3, Wakad, Aundh & top ICSE/IB schools. 2, 3 & 4 BHK from ₹1.45 Cr* →",
    ),
    "public/rohan-ekam-balewadi/new-launch.html": (
        "New Launch Projects in Balewadi Baner 2026 | ₹1.45 Cr*+",
        "Compare 2026 new launch luxury projects in Balewadi–Baner inside PMC limits. Rohan Ekam Phase 1 & 2 (P52100052298) escrow-protected homes ₹1.45 Cr*+ →",
    ),
    "public/rohan-ekam-balewadi/pune-luxury.html": (
        "Pune Luxury Real Estate 2026 | Rohan Ekam Riverfront",
        "Why West Pune HNIs choose Rohan Ekam Balewadi over congested city plots: 13 riverfront acres, Level 14 Sky Ground & CRISIL DA2+ builder from ₹1.45 Cr* →",
    ),
    "public/rohan-ekam-balewadi/guides.html": (
        "Rohan Ekam Real Estate Guides & Pune Research [2026]",
        "Read 12 data-backed guides on Baner–Balewadi luxury apartments, Metro Line 3 ROI, Pune stamp duty, NRI FEMA rules & Rohan Ekam architecture →",
    ),
    "public/rohan-ekam-balewadi/guides/top-luxury-projects.html": (
        "Top Luxury Projects in Baner-Balewadi 2026 | Benchmark",
        "Unbiased 2026 comparison of top luxury projects in Baner & Balewadi: Rohan Ekam vs Kasturi Balmoral vs Supreme Estia vs ANP. Price & RERA Matrix →",
    ),
    "public/rohan-ekam-balewadi/guides/baner-vs-balewadi.html": (
        "Baner vs Balewadi Investment 2026 | Price, Yield & ROI",
        "Baner vs Balewadi real estate comparison: price per sq.ft, 4.2% rental yield, PMC water supply, Mula riverfront scarcity & High Street growth →",
    ),
    "public/rohan-ekam-balewadi/guides/west-vs-east-pune.html": (
        "West vs East Pune 2026 | Baner-Balewadi vs Kharadi ROI",
        "Data-backed 2026 Pune ROI study: Baner–Balewadi (Metro Line 3, Expressway, 4.2% yield) vs Kharadi–Viman Nagar prices, supply & appreciation forecast →",
    ),
    "public/rohan-ekam-balewadi/guides/stamp-duty-rera.html": (
        "Pune Stamp Duty, Registration & GST Guide [2026]",
        "Complete 2026 Maharashtra tax guide: 6% Pune stamp duty (1% women rebate), ₹30,000 registration cap, 5% GST, TDS Form 26QB & MahaRERA checklist →",
    ),
    "public/rohan-ekam-balewadi/guides/level-14-sky-ground.html": (
        "Level 14 Ground Floor in the Sky | Ar. Sanjay Mohe",
        "Architectural monograph on Rohan Ekam's suspended Level 14 Sky Ground connecting 9 towers 140+ ft overhead with breeze corridors & yoga decks →",
    ),
    "public/rohan-ekam-balewadi/guides/rohan-plus-homes.html": (
        "Rohan PLUS Homes Design Science | Zero-Waste Plans",
        "How Rohan PLUS architecture delivers abundant daylight, Venturi cross-ventilation & zero corridor wastage across 2, 3 & 4 BHK flats in Balewadi →",
    ),
    "public/rohan-ekam-balewadi/guides/balewadi-luxury-hub.html": (
        "Why Balewadi is Pune's #1 Luxury Real Estate Hub [2026]",
        "How Balewadi High Street, PMC civic limits, Metro Line 3 & Mula River proximity transformed Balewadi into West Pune's top luxury growth hub →",
    ),
    "public/rohan-ekam-balewadi/guides/balewadi-high-street-metro.html": (
        "Balewadi High Street & Metro Line 3 Price Impact [2026]",
        "How Pune Metro Line 3 Balewadi Station & Hinjawadi IT bypass drive residential appreciation & rental demand along Balewadi High Street →",
    ),
    "public/rohan-ekam-balewadi/guides/carpet-area-price.html": (
        "2, 3 & 4 BHK Carpet Area & Price Guide Balewadi [2026]",
        "Compare RERA carpet areas, room dimensions, loading ratios & all-in budgets for 2, 3 & 4 BHK flats in Balewadi & Baner (₹1.45 Cr*+) →",
    ),
    "public/rohan-ekam-balewadi/guides/nri-investment.html": (
        "NRI Guide to Buying Flats in Balewadi Pune | FEMA & Tax",
        "Step-by-step 2026 NRI property manual: NRE/NRO remittance, principal repatriation, Embassy PoA execution & 4% IT-corridor rental yields in Balewadi →",
    ),
    "public/rohan-ekam-balewadi/guides/luxury-market-trends.html": (
        "Pune Luxury Real Estate Trends 2026–2027 | Market Report",
        "Where are Pune HNIs buying in 2026–2027? Rising demand for 10+ acre riverfront estates, 3/4 BHK sky suites & low-density Baner–Balewadi homes →",
    ),
    "public/rohan-ekam-balewadi/guides/sky-villas-penthouses.html": (
        "Luxury Penthouses & Sky Villas in Baner-Balewadi [2026]",
        "Inside West Pune's finest 4 & 4.5 BHK sky suites & duplex penthouses along the Mula River. Double-height decks, private foyers & Level 14 access →",
    ),
    "public/rohan-ekam-balewadi/guides/balewadi-stadium-sports-ecosystem.html": (
        "Balewadi Stadium Sports Ecosystem & Rohan Ekam [2026]",
        "Explore living 5 mins from Shree Shiv Chhatrapati Sports Complex (Balewadi Stadium) at Rohan Ekam. Olympic pools, tracks & active family living →",
    ),
    "public/rohan-ekam-balewadi/guides/mivan-aluform-construction-quality.html": (
        "Mivan ALUFORM Quality at Rohan Ekam Balewadi [2026]",
        "Technical analysis of monolithic Mivan (ALUFORM) construction at Rohan Ekam Balewadi: seismic Zone III safety, zero seepage & lower maintenance →",
    ),
    "public/rohan-ekam-balewadi/guides/balewadi-corporate-tech-parks.html": (
        "Balewadi Corporate Ecosystem & High Street MNCs [2026]",
        "Map West Pune's employment engine around Rohan Ekam Balewadi: High Street MNCs, Cummins, Baner Biz Hub & Hinjawadi IT Park commute times & ROI →",
    ),
    "public/rohan-ekam-balewadi/guides/vastu-sunlight-cross-ventilation.html": (
        "Vastu, Sunlight & Cross-Ventilation at Rohan Ekam",
        "Discover how Ar. Sanjay Mohe's staggered tower geometry at Rohan Ekam Balewadi delivers Vastu compliance, 3-side daylight & Mula River breeze →",
    ),
    "public/rohan-ekam-balewadi/guides/pmc-water-civic-infrastructure.html": (
        "PMC Water, DP Roads & Balewadi Civic Advantage [2026]",
        "Why Balewadi PIN 411045 PMC municipal water, 24m/30m DP roads & underground power beat outer-ring tanker-dependent suburbs for Rohan Ekam buyers →",
    ),
    "public/rohan-ekam-balewadi/guides/balewadi-dining-retail-social-life.html": (
        "Balewadi High Street Dining, Malls & Social Life",
        "Discover the walkable lifestyle around Rohan Ekam Balewadi: 1.2 km to Balewadi High Street cafes, dining, Westend Mall Aundh & Phoenix Wakad →",
    ),
    "public/rohan-ekam-balewadi/home-loan-emi-calculator.html": (
        "Rohan Ekam Home Loan, APF Banks & EMI Guide [2026]",
        "Compare SBI, HDFC, ICICI & Axis APF home loans for Rohan Ekam Balewadi. Check 2, 3 & 4 BHK EMI scenarios, 80:20 LTV & 1% women stamp duty rebate →",
    ),
    "public/rohan-ekam-balewadi/vasant-nagar-pancard-club-road.html": (
        "Balewadi Riverfront vs Pancard Club Road & Baner",
        "Hyper-local comparison of Rohan Ekam Mula Riverfront Balewadi vs Pancard Club Road & Baner Hill slopes: flat terrain, PMC water & carpet ROI →",
    ),
    "public/rohan-ekam-balewadi/family-senior-friendly-living.html": (
        "Family, Kid-Safe & Senior Living at Rohan Ekam Pune",
        "Explore multi-generational living at Rohan Ekam Balewadi: vehicle-free Level 14 Sky Ground, step-free access, schools & Jupiter/Manipal hospitals →",
    ),
    "public/rohan-ekam-balewadi/ev-sustainability-green-building.html": (
        "Rohan Ekam Green Building, Solar & EV Charging [2026]",
        "Explore sustainable engineering at Rohan Ekam Balewadi: EV-ready parking, rooftop solar lighting, rainwater harvesting, STP recycling & 80% greens →",
    ),
    "public/rohan-ekam-balewadi/phase-1-towers-maharera-p52100052298.html": (
        "Rohan Ekam Phase 1 Towers | MahaRERA P52100052298",
        "Explore Rohan Ekam Phase 1 towers (P52100052298) in Balewadi: Dec 2027 target possession, 2 & 3 BHK PLUS inventory, Mivan progress & CLP schedule →",
    ),
    "public/rohan-ekam-balewadi/phase-2-riverfront-towers.html": (
        "Rohan Ekam Phase 2 Riverfront Towers | PR1261012502532",
        "Explore Rohan Ekam Phase 2 riverfront towers (PR1261012502532) in Balewadi: Dec 2028 handover, 3 & 4.5 BHK Sky Suites & Mula River vistas →",
    ),
    "public/rohan-ekam-balewadi/sky-club-level-14-amenities.html": (
        "Rohan Ekam Level 14 Sky Club, Bridges & Decks [2026]",
        "Explore Rohan Ekam's signature Level 14 Sky Club & suspended bridges connecting 9 towers in Balewadi: co-working pods, yoga decks & river views →",
    ),
    "public/rohan-ekam-balewadi/mula-riverfront-promenade-boardwalk.html": (
        "Rohan Ekam 1.2 km Mula Riverfront Promenade & Park",
        "Explore Rohan Ekam's private 1.2 km Mula Riverfront boardwalk in Balewadi: jogging trails, amphitheatre, native tree canopy & floodline compliance →",
    ),
    "public/rohan-ekam-balewadi/rohan-ekam-2-bhk-plus-type-1.html": (
        "Rohan Ekam 2 BHK PLUS Type 1 Blueprint & Carpet [2026]",
        "Inspect Rohan Ekam 2 BHK PLUS Type 1 floor plan artifact in Balewadi: 850–920 sq.ft. carpet, 21'×12.5' living salon, Vastu entry & ₹1.45 Cr* cost →",
    ),
    "public/rohan-ekam-balewadi/rohan-ekam-3-bhk-type-1-vs-type-2.html": (
        "Rohan Ekam 3 BHK Type 1 vs Type 2 Grand Plan [2026]",
        "Compare Rohan Ekam 3 BHK Type 1 (1,180–1,280 sq.ft., ₹1.95 Cr*) vs Type 2 Grand Corner (1,350–1,450 sq.ft., ₹2.25 Cr*) in Balewadi Pune →",
    ),
    "public/rohan-ekam-balewadi/rohan-ekam-penthouses-duplex-artifacts.html": (
        "Rohan Ekam 4 & 4.5 BHK Duplex Penthouses & Sky Villas",
        "Inspect Rohan Ekam 4 & 4.5 BHK Sky Suites & duplex penthouses in Balewadi (1,850–2,200 sq.ft., ₹2.75 Cr*–₹3.55 Cr*+): 2 units/floor & 270° decks →",
    ),
    "public/rohan-ekam-balewadi/rohan-ekam-parking-ev-security-systems.html": (
        "Rohan Ekam Parking, EV Charging & 3-Tier Security",
        "Verify Rohan Ekam Balewadi internal infrastructure: multi-level podium parking, EV charging bays, boom barriers, video door phones & stretcher lifts →",
    ),
    "public/rohan-ekam-balewadi/guides/rohan-ekam-vs-kasturi-balmoral-supreme-estia.html": (
        "Rohan Ekam vs Kasturi Balmoral, Supreme Estia [2026]",
        "Unbiased 2026 comparison of Rohan Ekam Balewadi vs Kasturi Balmoral, Supreme Estia & ANP: 13-acre riverfront, Level 14 Sky Ground, PMC water & ROI →",
    ),
    "public/rohan-ekam-balewadi/guides/rohan-ekam-all-in-cost-breakdown-2026.html": (
        "Rohan Ekam 2026 All-In Cost Breakdown: Tax & GST",
        "Exact 2026 Rohan Ekam Balewadi all-in cost sheet guide: base price + 6%/5% PMC stamp duty + ₹30k registration + 5% GST + CLP slab milestones →",
    ),
    "public/rohan-ekam-balewadi/guides/balewadi-property-rates-price-trends-2026.html": (
        "Balewadi Property Rates & Price Trends 2021–2027",
        "Data-backed 2026 Balewadi PIN 411045 property rate analysis: historical 8.5–11.5% appreciation, High Street vs Riverfront pricing & 2030 forecast →",
    ),
    "public/rohan-ekam-balewadi/guides/mula-river-rejuvenation-riverfront-value.html": (
        "Mula Riverfront Rejuvenation & Balewadi Value [2026]",
        "How Pune's Mula-Mutha riverfront development, floodline engineering & Rohan Ekam's 1.2 km boardwalk elevate Balewadi waterfront home values →",
    ),
    "public/rohan-ekam-balewadi/guides/pune-ring-road-metro-line-3-impact.html": (
        "Pune Ring Road & Metro Line 3 Impact on Balewadi",
        "How the 170 km Pune Ring Road & 23.2 km Metro Line 3 (Hinjawadi–Shivajinagar) slash commute times & boost Rohan Ekam Balewadi property ROI →",
    ),
    "public/rohan-ekam-balewadi/guides/rohan-ekam-nri-tax-fema-checklist.html": (
        "NRI & OCI Checklist for Rohan Ekam Balewadi: FEMA",
        "Step-by-step 2026 NRI & OCI buying checklist for Rohan Ekam Balewadi: NRE/NRO banking, Form 15CA/15CB, Embassy PoA & 20% TDS compliance rules →",
    ),
    "public/rohan-ekam-balewadi/guides/rohan-builders-30-year-legacy-pune.html": (
        "Rohan Builders 30+ Year Pune Legacy & CRISIL DA2+",
        "Evaluate Rohan Builders (Est. 1993, CRISIL DA2+) track record in Pune: Nidita, Harita, Viti, Abhilasha, Mithila, Leher & flagship Rohan Ekam →",
    ),
    "public/rohan-ekam-balewadi/guides/balewadi-411045-rental-demand-corporate-tenants.html": (
        "Balewadi PIN 411045 Corporate Rental & Yield [2026]",
        "2026 rental yield analysis for Rohan Ekam Balewadi: ₹40k–₹80k+ monthly rents, Cummins/Hinjawadi/GCC tenant profiles & Metro Line 3 demand boost →",
    ),
    "public/disclaimer.html": (
        "MahaRERA Disclaimer & Partner Disclosure | Rohan Ekam",
        "Official MahaRERA registration details (P52100052298, PR1261012502532), buyer verification steps & Authorised Channel Partner disclosure (A031262401295) →",
    ),
    "public/privacy-policy.html": (
        "Privacy Policy & DPDP 2023 Compliance | Rohan Ekam Pune",
        "Read our DPDP Act 2023 privacy policy, data retention matrix & opt-out rights for the Rohan Ekam Balewadi Authorised Relationship Desk →",
    ),
    "public/terms.html": (
        "Terms & Conditions | Rohan Ekam Balewadi Advisory Portal",
        "Review allotment governance, RERA pricing disclosures, statutory taxes & fair-use guidelines for the Rohan Ekam Balewadi Authorised Advisory Portal →",
    ),
}


def replace_meta_tags(content: str, new_title: str, new_desc: str) -> str:
    safe_title_html = new_title.replace("&", "&amp;")
    safe_desc_html = new_desc.replace("&", "&amp;")

    content = re.sub(
        r"<title>.*?</title>",
        f"<title>{safe_title_html}</title>",
        content,
        count=1,
        flags=re.S,
    )
    content = re.sub(
        r'<meta\s+name="description"\s+content="[^"]*"\s*/?>',
        f'<meta name="description" content="{safe_desc_html}" />',
        content,
        count=1,
        flags=re.I,
    )
    content = re.sub(
        r'<meta\s+property="og:title"\s+content="[^"]*"\s*/?>',
        f'<meta property="og:title" content="{safe_title_html}" />',
        content,
        count=1,
        flags=re.I,
    )
    content = re.sub(
        r'<meta\s+property="og:description"\s+content="[^"]*"\s*/?>',
        f'<meta property="og:description" content="{safe_desc_html}" />',
        content,
        count=1,
        flags=re.I,
    )
    content = re.sub(
        r'<meta\s+name="twitter:title"\s+content="[^"]*"\s*/?>',
        f'<meta name="twitter:title" content="{safe_title_html}" />',
        content,
        count=1,
        flags=re.I,
    )
    content = re.sub(
        r'<meta\s+name="twitter:description"\s+content="[^"]*"\s*/?>',
        f'<meta name="twitter:description" content="{safe_desc_html}" />',
        content,
        count=1,
        flags=re.I,
    )
    return content


def main() -> None:
    updated = 0
    for path, (title, desc) in SERP_MAP.items():
        assert 45 <= len(title) <= 59, f"Title out of range ({len(title)}): {title} [{path}]"
        assert 130 <= len(desc) <= 159, f"Desc out of range ({len(desc)}): {desc} [{path}]"
        assert os.path.exists(path), f"Missing SERP target file: {path}"
        txt = open(path, "r", encoding="utf-8").read()
        new_txt = replace_meta_tags(txt, title, desc)
        new_txt = re.sub(r'"dateModified":\s*"2026-\d{2}-\d{2}T[^"]+"', f'"dateModified": "{FRESH_ISO}"', new_txt)
        new_txt = re.sub(r'"datePosted":\s*"2026-\d{2}-\d{2}T[^"]+"', f'"datePosted": "{FRESH_ISO}"', new_txt)
        if new_txt != txt:
            open(path, "w", encoding="utf-8").write(new_txt)
        updated += 1

    # Enrich index.html VideoObject Key Moments & Offer priceValidUntil cleanly
    idx_html = open("index.html", "r", encoding="utf-8").read()
    ld_match = re.search(r'(<script type="application/ld\+json">\s*)(\{.*?\})(\s*</script>)', idx_html, re.S)
    assert ld_match, "Could not find JSON-LD in index.html"
    graph_data = json.loads(ld_match.group(2))

    clips_by_vid = {
        "5Z1m4PUAnhM": [
            {"@type": "Clip", "name": "Balewadi High Street & Mula River Corridor", "startOffset": 0, "endOffset": 45, "url": "https://www.youtube.com/watch?v=5Z1m4PUAnhM&t=0"},
            {"@type": "Clip", "name": "Pune Metro Line 3 & Hinjawadi IT Park Bypass", "startOffset": 45, "endOffset": 95, "url": "https://www.youtube.com/watch?v=5Z1m4PUAnhM&t=45"},
        ],
        "TMtQ0Jlb5kQ": [
            {"@type": "Clip", "name": "Ar. Sanjay Mohe Masterplan Vision", "startOffset": 0, "endOffset": 55, "url": "https://www.youtube.com/watch?v=TMtQ0Jlb5kQ&t=0"},
            {"@type": "Clip", "name": "Level 14 Ground Floor in the Sky Suspension Concept", "startOffset": 55, "endOffset": 130, "url": "https://www.youtube.com/watch?v=TMtQ0Jlb5kQ&t=55"},
        ],
        "UdA6Qm7GVsI": [
            {"@type": "Clip", "name": "13-Acre Riverfront Entrance Plaza", "startOffset": 0, "endOffset": 50, "url": "https://www.youtube.com/watch?v=UdA6Qm7GVsI&t=0"},
            {"@type": "Clip", "name": "Level 14 Sky Bridges & Amenities Deck", "startOffset": 50, "endOffset": 120, "url": "https://www.youtube.com/watch?v=UdA6Qm7GVsI&t=50"},
            {"@type": "Clip", "name": "2, 3 & 4 BHK PLUS Homes Interior Walkthrough", "startOffset": 120, "endOffset": 210, "url": "https://www.youtube.com/watch?v=UdA6Qm7GVsI&t=120"},
        ],
    }

    for node in graph_data.get("@graph", []):
        if node.get("@type") == "Product":
            node["@type"] = "RealEstateListing"
            node.pop("brand", None)
            node.setdefault("datePosted", FRESH_ISO)
            if isinstance(node.get("offers"), dict):
                node["offers"]["priceValidUntil"] = "2026-12-31"
        elif node.get("@type") == "ApartmentComplex":
            node.setdefault("hasMap", "https://maps.google.com/?q=18.5772,73.7661")
            node.setdefault(
                "sameAs",
                [
                    "https://rohanbuilders.com/pune-homes/ekam/",
                    "https://rohanbuilders.com/",
                ],
            )
            node.setdefault(
                "about",
                [
                    {"@type": "Place", "name": "Balewadi, Pune", "sameAs": "https://en.wikipedia.org/wiki/Balewadi"},
                    {"@type": "Place", "name": "Pune", "sameAs": "https://en.wikipedia.org/wiki/Pune"},
                    {"@type": "Place", "name": "Mula River", "sameAs": "https://en.wikipedia.org/wiki/Mula_River_(Maharashtra)"},
                ],
            )
        elif node.get("@type") == "VideoObject":
            embed = node.get("embedUrl", "")
            for vid_id, clips in clips_by_vid.items():
                if vid_id in embed:
                    node["hasPart"] = clips
        elif node.get("@type") == "RealEstateListing":
            node["datePosted"] = FRESH_ISO

    new_ld = json.dumps(graph_data, indent=2, ensure_ascii=False)
    idx_html = idx_html[: ld_match.start(2)] + new_ld + idx_html[ld_match.end(2) :]
    open("index.html", "w", encoding="utf-8").write(idx_html)

    print(f"SERP CTR HARDENING PASSED: {updated}/{len(SERP_MAP)} canonical URLs strictly length-checked & refreshed to {FRESH_ISO}!")


if __name__ == "__main__":
    main()
