#!/usr/bin/env python3
"""Unified programmatic hardening, verification, build, and search-engine ping orchestrator."""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys

PIPELINE_STAGES: list[tuple[str, list[str]]] = [
    ("0/6 Balewadi Ecosystem Programmatic Expansion", [sys.executable, "scripts/expand-balewadi-ecosystem.py"]),
    ("1/7 Keyword Ecosystem & FAQ/Schema Parity", [sys.executable, "scripts/harden-keywords-content.py"]),
    ("2/7 Pune Real Estate Market & Balewadi Ecosystem", [sys.executable, "scripts/harden-pune-market-ecosystem.py"]),
    ("2/6 Content Depth, E-E-A-T, Query Sweep & UI Privacy", [sys.executable, "scripts/harden-content-depth.py"]),
    ("3/7 Google SERP #1 Content Strategy, Pillars & HowTo", [sys.executable, "scripts/harden-google-serp-strategy.py"]),
    ("3/6 SERP CTR Titles, Descriptions & Rich Results", [sys.executable, "scripts/optimize-serp-ctr.py"]),
    ("4/6 Clean URLs, Breadcrumbs & Structural Integrity", [sys.executable, "scripts/restructure-clean-urls.py"]),
    ("5/6 Enterprise Indexing, Sitemaps, Headers & Redirects", [sys.executable, "scripts/harden-enterprise-indexing.py"]),
    ("6/6 JSX & Static HTML Accessibility Audit", [sys.executable, "scripts/audit-jsx-a11y.py"]),
]


def run_stage(label: str, cmd: list[str]) -> None:
    print(f"\n==> [{label}] {' '.join(cmd)}")
    res = subprocess.run(cmd, check=False)
    if res.returncode != 0:
        raise SystemExit(f"Stage failed ({res.returncode}): {label}")


def verify_dist_bundle() -> None:
    """Audit the compiled production dist/ directory before deployment."""
    print("\n==> [DIST VERIFICATION] Inspecting compiled production bundle...")
    required = [
        "dist/index.html",
        "dist/_headers",
        "dist/_redirects",
        "dist/robots.txt",
        "dist/sitemap.xml",
        "dist/feed.xml",
        "dist/feed.json",
        "dist/404.html",
    ]
    for f in required:
        if not os.path.exists(f):
            raise SystemExit(f"Missing required production artifact: {f}")

    idx_size = os.path.getsize("dist/index.html")
    if idx_size < 180_000:
        raise SystemExit(f"dist/index.html too small ({idx_size} bytes); SSR prerender may have failed.")

    headers_rules = sum(
        1 for ln in open("dist/_headers", encoding="utf-8") if ln.strip() and not ln.startswith(" ") and not ln.startswith("#")
    )
    redirects_rules = sum(
        1 for ln in open("dist/_redirects", encoding="utf-8") if ln.strip() and not ln.startswith("#")
    )
    if headers_rules >= 100 or redirects_rules >= 2000:
        raise SystemExit(f"Cloudflare Pages limit exceeded: _headers={headers_rules}, _redirects={redirects_rules}")

    scanned = 0
    for root, _, files in os.walk("dist"):
        for fn in sorted(files):
            if not fn.endswith((".html", ".js", ".xml", ".json", ".txt")):
                continue
            p = os.path.join(root, fn)
            txt = open(p, encoding="utf-8", errors="replace").read()
            if re.search(r"propsmart", txt, re.I):
                raise SystemExit(f"Privacy leak ('propsmart') in compiled {p}")
            if "propsmartrealty@gmail.com" in txt.lower():
                raise SystemExit(f"Privacy leak (private email) in compiled {p}")
            if "774409295" in txt:
                raise SystemExit(f"Legacy 9-digit phone (774409295) in compiled {p}")
            scanned += 1

    dist_index = open("dist/index.html", encoding="utf-8").read()
    if '<link rel="canonical" href="https://rohanbuildersekam.com/" />' not in dist_index:
        raise SystemExit("dist/index.html missing exact apex canonical link tag.")
    h1_count = len(re.findall(r"<h1\b", dist_index))
    if h1_count != 1:
        raise SystemExit(f"dist/index.html must have exactly 1 <h1> for Google ranking clarity (found {h1_count}).")
    if "<noscript>" in dist_index:
        raise SystemExit("dist/index.html still contains duplicate <noscript> block alongside SSR #root.")
    for jm in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', dist_index, re.S):
        data = json.loads(jm.group(1))
        if not data.get("@graph"):
            raise SystemExit("dist/index.html JSON-LD missing @graph.")

    print(
        f"DIST VERIFICATION PASSED: {scanned} files clean | dist/index.html={idx_size:,} B | "
        f"_headers={headers_rules} | _redirects={redirects_rules}"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Programmatically harden, build, verify, and ping rohanbuildersekam.com.")
    parser.add_argument("--build", action="store_true", help="Run npm run build and verify compiled dist/ output.")
    parser.add_argument("--ping", action="store_true", help="Ping WebSub, IndexNow, and GSC Sitemap endpoints after hardening.")
    args = parser.parse_args()

    for label, cmd in PIPELINE_STAGES:
        run_stage(label, cmd)

    if args.build:
        run_stage("BUILD", ["npm", "run", "build"])
        verify_dist_bundle()

    if args.ping:
        run_stage("PING WEBSUB", ["node", "scripts/ping-websub.js"])
        run_stage("PING INDEXNOW", ["node", "scripts/ping-indexnow.js"])
        run_stage("PING GSC SITEMAP", ["node", "scripts/ping-gsc-sitemap.mjs"])

    print("\nALL PROGRAMMATIC HARDENING STAGES COMPLETED SUCCESSFULLY.")


if __name__ == "__main__":
    main()
