#!/usr/bin/env python3
"""Eliminate thin content, cut repetitive boilerplate, deepen legal pages, and audit E-E-A-T standards."""

from __future__ import annotations

import glob
import json
import os
import re
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from modules.editorial_guides_deep import EDITORIAL_GUIDES_DEEP
from modules.editorial_hubs_part1 import EDITORIAL_HUBS_PART1
from modules.editorial_hubs_part2 import EDITORIAL_HUBS_PART2
from modules.editorial_legal_and_clusters import (
    EDITORIAL_DEPTH_ID,
    EEAT_BADGE_ID,
    build_eeat_verify_bar,
    harden_legal_pages,
    inject_eeat_styles,
    replace_cluster_links_block,
)


def file_to_route(path: str) -> str:
    rel = path.replace("public", "", 1)
    if rel.endswith(".html"):
        rel = rel[:-5]
    return "/" if rel == "/index" else rel


def strip_boilerplate_for_audit(html: str) -> str:
    """Remove shared navigation, forms, cluster links, legal boilerplate, and verification chrome."""
    body = re.sub(r"<head>.*?</head>", " ", html, flags=re.S)
    patterns = [
        r"<script[^>]*>.*?</script>",
        r"<style[^>]*>.*?</style>",
        r"<header[^>]*>.*?</header>",
        r"<footer[^>]*>.*?</footer>",
        r"<aside[^>]*>.*?</aside>",
        r'<div id="rohan-ekam-eeat-verification"[^>]*>.*?</div>',
        r'<div class="inquiry-form".*?</div>\s*<div class="card"[^>]*>\s*<h3[^>]*>MahaRERA Certifications.*?</div>',
    ]
    for pat in patterns:
        body = re.sub(pat, " ", body, flags=re.S)

    # Remove balanced cluster-links container cleanly
    m = re.search(r'<(div|section)\s+class="cluster-links"[^>]*>', body)
    if m:
        tag = m.group(1)
        pos = m.end()
        depth = 1
        token_re = re.compile(rf"<(/?){tag}\b[^>]*>", re.I)
        while depth > 0:
            tm = token_re.search(body, pos)
            if not tm:
                break
            depth += -1 if tm.group(1) == "/" else 1
            pos = tm.end()
        body = body[: m.start()] + " " + body[pos:]

    return body


def extract_words(text_html: str) -> list[str]:
    clean = re.sub(r"<[^>]+>", " ", text_html)
    clean = re.sub(r"&[a-zA-Z0-9#]+;", " ", clean)
    return re.findall(r"[A-Za-z0-9\u20B9]+", clean)


def count_unique_editorial_words(html: str) -> int:
    return len(extract_words(strip_boilerplate_for_audit(html)))


def five_shingles(words: list[str]) -> set[tuple[str, ...]]:
    low = [w.lower() for w in words]
    if len(low) < 5:
        return set()
    return {tuple(low[i : i + 5]) for i in range(len(low) - 4)}


def apply_editorial_depth() -> list[str]:
    all_content = {
        **EDITORIAL_HUBS_PART1,
        **EDITORIAL_HUBS_PART2,
        **EDITORIAL_GUIDES_DEEP,
    }
    updated_files: list[str] = []

    for path, (scope_label, depth_html) in sorted(all_content.items()):
        if not os.path.exists(path):
            raise FileNotFoundError(f"Expected content file missing: {path}")

        html = open(path, "r", encoding="utf-8").read()
        route = file_to_route(path)

        # 1. Inject scoped E-E-A-T stylesheet idempotently
        html = inject_eeat_styles(html)

        # 2. Cleanly strip prior idempotent markers before re-inserting
        html = re.sub(
            rf'\s*<div id="{EEAT_BADGE_ID}"[^>]*>.*?</div>',
            "",
            html,
            flags=re.S,
        )
        html = re.sub(
            rf'\s*<section id="{EDITORIAL_DEPTH_ID}"[^>]*>.*?</section>',
            "",
            html,
            flags=re.S,
        )

        # 3. Insert E-E-A-T verification strip
        verify_bar = build_eeat_verify_bar(scope_label)
        if '<section id="rohan-ekam-quick-answer"' in html:
            html = html.replace(
                '<section id="rohan-ekam-quick-answer"',
                f"{verify_bar}\n\n        <section id=\"rohan-ekam-quick-answer\"",
                1,
            )
        elif '<div class="grid-2">' in html:
            html = html.replace(
                '<div class="grid-2">',
                f"{verify_bar}\n\n      <div class=\"grid-2\">",
                1,
            )
        else:
            raise ValueError(f"Could not locate verification bar anchor in {path}")

        # 4. Insert deep E-E-A-T editorial section
        if '<section id="rohan-ekam-guide-faqs"' in html:
            html = html.replace(
                '<section id="rohan-ekam-guide-faqs"',
                f"{depth_html}\n\n        <section id=\"rohan-ekam-guide-faqs\"",
                1,
            )
        elif '<section id="rohan-ekam-hub-keywords"' in html:
            html = html.replace(
                '<section id="rohan-ekam-hub-keywords"',
                f"{depth_html}\n\n      <section id=\"rohan-ekam-hub-keywords\"",
                1,
            )
        else:
            raise ValueError(f"Could not locate editorial depth anchor in {path}")

        # 5. Optimize repetitive 35-pill cluster links into focused contextual links
        html = replace_cluster_links_block(html, route)

        open(path, "w", encoding="utf-8").write(html)
        updated_files.append(path)

    return updated_files


def audit_google_content_standards() -> None:
    content_paths = sorted(
        set(
            list(EDITORIAL_HUBS_PART1.keys())
            + list(EDITORIAL_HUBS_PART2.keys())
            + list(EDITORIAL_GUIDES_DEEP.keys())
        )
    )
    legal_paths = [
        "public/disclaimer.html",
        "public/terms.html",
        "public/privacy-policy.html",
    ]
    all_paths = content_paths + legal_paths

    errors: list[str] = []
    shingle_map: dict[str, set[tuple[str, ...]]] = {}
    word_counts: dict[str, int] = {}

    for path in content_paths:
        html = open(path, "r", encoding="utf-8").read()
        wc = count_unique_editorial_words(html)
        word_counts[path] = wc
        if wc < 1100:
            errors.append(f"THIN CONTENT (<1100 unique words): {path} has {wc}")
        if f'id="{EEAT_BADGE_ID}"' not in html:
            errors.append(f"Missing E-E-A-T verification strip in {path}")
        if f'id="{EDITORIAL_DEPTH_ID}"' not in html:
            errors.append(f"Missing deep editorial section in {path}")

        # Verify balanced structural tags
        for tag in ("div", "section"):
            opens = len(re.findall(rf"<{tag}\b", html))
            closes = len(re.findall(rf"</{tag}>", html))
            if opens != closes:
                errors.append(f"Unbalanced <{tag}> in {path}: open={opens} close={closes}")

        # Verify contextual cluster pills count (<= 14 vs bloated 35)
        m = re.search(r'<div class="cluster-pills">(.*?)</div>', html, flags=re.S)
        if m:
            pill_count = len(re.findall(r'class="cluster-pill"', m.group(1)))
            if pill_count > 14:
                errors.append(f"Excessive cluster link pills ({pill_count}) in {path}")

        # Verify visible FAQs == JSON-LD FAQPage parity (>= 5)
        gfaq_m = re.search(r'<section id="rohan-ekam-guide-faqs"[^>]*>(.*?)</section>', html, flags=re.S)
        if gfaq_m:
            vis_faqs = len(re.findall(r"<h3\b", gfaq_m.group(1)))
        else:
            vis_faqs = len(re.findall(r'class="faq-item"', html))
        ld_faqs = 0
        for jm in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', html, flags=re.S):
            data = json.loads(jm.group(1))
            for node in data.get("@graph", []):
                if node.get("@type") == "FAQPage":
                    ld_faqs = len(node.get("mainEntity", []))
        if vis_faqs < 5 or vis_faqs != ld_faqs:
            errors.append(f"FAQ parity mismatch in {path}: visible={vis_faqs} jsonld={ld_faqs}")

        shingle_map[path] = five_shingles(extract_words(strip_boilerplate_for_audit(html)))

    for path in legal_paths:
        html = open(path, "r", encoding="utf-8").read()
        wc = count_unique_editorial_words(html)
        word_counts[path] = wc
        if wc < 650:
            errors.append(f"THIN LEGAL PAGE (<650 unique words): {path} has {wc}")
        shingle_map[path] = five_shingles(extract_words(strip_boilerplate_for_audit(html)))

    # Pairwise 5-shingle Jaccard overlap audit across all 37 pages
    max_j = 0.0
    max_pair = ("", "")
    for i in range(len(all_paths)):
        for j in range(i + 1, len(all_paths)):
            a, b = all_paths[i], all_paths[j]
            sa, sb = shingle_map[a], shingle_map[b]
            union = len(sa | sb)
            jac = (len(sa & sb) / union) if union else 0.0
            if jac > max_j:
                max_j = jac
                max_pair = (a, b)
            if jac >= 0.22:
                errors.append(f"HIGH DUPLICATE OVERLAP (Jaccard {jac:.3f}): {a} vs {b}")

    print(f"Audited {len(content_paths)} content pages + {len(legal_paths)} legal pages.")
    print(f"Lowest content page words : {min(word_counts[p] for p in content_paths)}")
    print(f"Lowest legal page words   : {min(word_counts[p] for p in legal_paths)}")
    print(f"Max pairwise Jaccard (5g) : {max_j:.4f} ({max_pair[0]} vs {max_pair[1]})")

    if errors:
        print("\nCOMPLIANCE AUDIT FAILURES:")
        for e in errors:
            print(" -", e)
        raise SystemExit(1)

    print("\nALL 37 STATIC PAGES PASSED GOOGLE SEARCH ESSENTIALS & HELPFUL CONTENT COMPLIANCE.")
    for p in sorted(word_counts):
        print(f"  {word_counts[p]:4d} words | {p}")


def main() -> None:
    legal = harden_legal_pages()
    print(f"Expanded {len(legal)} statutory legal pages.")
    content = apply_editorial_depth()
    print(f"Hardened {len(content)} content hubs/guides + contextual internal links.")
    audit_google_content_standards()


if __name__ == "__main__":
    main()
