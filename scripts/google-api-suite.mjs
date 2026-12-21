#!/usr/bin/env node
/**
 * Enterprise Google API Automation Suite for rohanbuildersekam.com
 *
 * Integrates:
 *  1. Google Indexing API v3 (urlNotifications:publish)
 *  2. Google Search Console Sitemaps API v3 (PUT submit + GET status)
 *  3. Google Search Console URL Inspection API v1 (index coverage, canonical, rich results)
 *  4. Google Search Console Search Analytics API v3 (28-day top queries & pages)
 *  5. Google PageSpeed Insights API v5 (Mobile & Desktop Core Web Vitals + SEO scores)
 *
 * Usage:
 *   node scripts/google-api-suite.mjs --all
 *   node scripts/google-api-suite.mjs --indexing [--limit=20] [--url=https://...]
 *   node scripts/google-api-suite.mjs --sitemaps --inspect --analytics
 *   node scripts/google-api-suite.mjs --psi [--url=https://rohanbuildersekam.com/]
 */

import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { getGoogleAccessToken } from './lib/google-auth.mjs';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

const BASE_URL = 'https://rohanbuildersekam.com';
const SITE_PROPERTY = process.env.GSC_SITE_URL || 'sc-domain:rohanbuildersekam.com';

const args = process.argv.slice(2);
const hasFlag = (flag) => args.includes(flag);
const getArgVal = (prefix, fallback = null) => {
  const hit = args.find((a) => a.startsWith(`${prefix}=`));
  return hit ? hit.slice(prefix.length + 1) : fallback;
};

const runAll = hasFlag('--all') || args.length === 0;
const runIndexing = runAll || hasFlag('--indexing');
const runSitemaps = runAll || hasFlag('--sitemaps');
const runInspect = runAll || hasFlag('--inspect');
const runAnalytics = runAll || hasFlag('--analytics');
const runPsi = runAll || hasFlag('--psi');
const runGemini = runAll || hasFlag('--gemini');
const runCalibrate = runAll || hasFlag('--calibrate');
const strictMode = hasFlag('--strict');
const targetUrlArg = getArgVal('--url');
const limitArg = Number(getArgVal('--limit', '62'));

function readSitemapUrls() {
  const smPath = path.resolve(__dirname, '../public/sitemap.xml');
  const xml = fs.readFileSync(smPath, 'utf8');
  return [...xml.matchAll(/<loc>(https:\/\/[^<]+)<\/loc>/g)].map((m) => m[1].trim());
}

async function callGoogleJson(url, token, options = {}) {
  const res = await fetch(url, {
    ...options,
    headers: {
      Authorization: `Bearer ${token}`,
      'Content-Type': 'application/json',
      ...(options.headers || {}),
    },
  });
  const text = await res.text();
  let data = {};
  try {
    data = text ? JSON.parse(text) : {};
  } catch {
    data = { raw: text };
  }
  return { ok: res.ok, status: res.status, data };
}

async function executeIndexingApi(urls) {
  console.log('\n=== [1] Google Indexing API v3 (urlNotifications:publish) ===');
  const auth = await getGoogleAccessToken(['https://www.googleapis.com/auth/indexing']);
  if (!auth.token) {
    console.log(`Skipped Indexing API: ${auth.reason}`);
    if (strictMode) process.exit(1);
    return;
  }

  const batch = (targetUrlArg ? [targetUrlArg] : urls).slice(0, limitArg);
  let okCount = 0;
  let errCount = 0;

  for (const url of batch) {
    const res = await callGoogleJson(
      'https://indexing.googleapis.com/v3/urlNotifications:publish',
      auth.token,
      {
        method: 'POST',
        body: JSON.stringify({ url, type: 'URL_UPDATED' }),
      }
    );
    if (res.ok) {
      okCount += 1;
      console.log(`  [OK ${res.status}] ${url}`);
    } else {
      errCount += 1;
      console.warn(`  [ERR ${res.status}] ${url} -> ${res.data?.error?.message || JSON.stringify(res.data)}`);
    }
  }
  console.log(`Indexing API Summary: ${okCount} published, ${errCount} errors.`);
}

async function executeGscSitemaps() {
  console.log('\n=== [2] Google Search Console Sitemaps API v3 ===');
  const auth = await getGoogleAccessToken(['https://www.googleapis.com/auth/webmasters']);
  if (!auth.token) {
    console.log(`Skipped GSC Sitemaps: ${auth.reason}`);
    if (strictMode) process.exit(1);
    return;
  }

  for (const feedUrl of [`${BASE_URL}/sitemap.xml`, `${BASE_URL}/feed.xml`]) {
    const endpoint = `https://www.googleapis.com/webmasters/v3/sites/${encodeURIComponent(SITE_PROPERTY)}/sitemaps/${encodeURIComponent(feedUrl)}`;
    const putRes = await callGoogleJson(endpoint, auth.token, { method: 'PUT' });
    console.log(`  PUT ${feedUrl} -> ${putRes.status}`);

    const getRes = await callGoogleJson(endpoint, auth.token, { method: 'GET' });
    if (getRes.ok) {
      console.log(
        `  GET ${feedUrl} -> pending=${getRes.data.isPending} | warnings=${getRes.data.warnings || 0} | errors=${getRes.data.errors || 0}`
      );
    }
  }
}

async function executeUrlInspection(urls) {
  console.log('\n=== [3] Google Search Console URL Inspection API v1 ===');
  const auth = await getGoogleAccessToken(['https://www.googleapis.com/auth/webmasters.readonly']);
  if (!auth.token) {
    console.log(`Skipped URL Inspection: ${auth.reason}`);
    if (strictMode) process.exit(1);
    return;
  }

  const priorityUrls = targetUrlArg
    ? [targetUrlArg]
    : [
        `${BASE_URL}/`,
        `${BASE_URL}/rohan-ekam-balewadi`,
        `${BASE_URL}/rohan-ekam-balewadi/2-bhk`,
        `${BASE_URL}/rohan-ekam-balewadi/3-bhk`,
        `${BASE_URL}/rohan-ekam-balewadi/4-bhk`,
        `${BASE_URL}/rohan-ekam-balewadi/price-cost-sheet`,
        `${BASE_URL}/rohan-ekam-balewadi/guides`,
        ...urls.slice(0, Math.max(0, limitArg - 7)),
      ].filter((v, i, a) => a.indexOf(v) === i).slice(0, Math.min(limitArg, 15));

  for (const inspectionUrl of priorityUrls) {
    const res = await callGoogleJson(
      'https://searchconsole.googleapis.com/v1/urlInspection/index:inspect',
      auth.token,
      {
        method: 'POST',
        body: JSON.stringify({
          inspectionUrl,
          siteUrl: SITE_PROPERTY,
          languageCode: 'en-IN',
        }),
      }
    );
    if (res.ok) {
      const idx = res.data?.inspectionResult?.indexStatusResult || {};
      const rich = res.data?.inspectionResult?.richResultsResult?.verdict || 'N/A';
      console.log(
        `  [${idx.verdict || 'UNKNOWN'}] ${inspectionUrl} | state=${idx.coverageState || 'N/A'} | canonical=${idx.googleCanonical || 'N/A'} | rich=${rich}`
      );
    } else {
      console.warn(`  [ERR ${res.status}] ${inspectionUrl} -> ${res.data?.error?.message || 'Inspection failed'}`);
    }
  }
}

async function executeSearchAnalytics() {
  console.log('\n=== [4] Google Search Console Search Analytics API v3 (Last 28 Days) ===');
  const auth = await getGoogleAccessToken(['https://www.googleapis.com/auth/webmasters.readonly']);
  if (!auth.token) {
    console.log(`Skipped Search Analytics: ${auth.reason}`);
    if (strictMode) process.exit(1);
    return;
  }

  const endDate = new Date().toISOString().slice(0, 10);
  const startDate = new Date(Date.now() - 28 * 86400 * 1000).toISOString().slice(0, 10);
  const endpoint = `https://www.googleapis.com/webmasters/v3/sites/${encodeURIComponent(SITE_PROPERTY)}/searchAnalytics/query`;

  const queryRes = await callGoogleJson(endpoint, auth.token, {
    method: 'POST',
    body: JSON.stringify({ startDate, endDate, dimensions: ['query'], rowLimit: 15 }),
  });

  if (queryRes.ok) {
    const rows = queryRes.data?.rows || [];
    console.log(`  Top ${rows.length} Queries (${startDate} to ${endDate}):`);
    for (const r of rows) {
      console.log(
        `    - "${r.keys[0]}" | clicks=${r.clicks} | impr=${r.impressions} | ctr=${(r.ctr * 100).toFixed(1)}% | pos=${r.position.toFixed(1)}`
      );
    }
  } else {
    console.warn(`  Search Analytics error (${queryRes.status}): ${queryRes.data?.error?.message || 'Failed'}`);
  }
}

async function executePageSpeedInsights() {
  console.log('\n=== [5] Google PageSpeed Insights API v5 ===');
  const testUrl = targetUrlArg || `${BASE_URL}/`;
  const apiKey = process.env.GOOGLE_PSI_API_KEY || '';

  for (const strategy of ['mobile', 'desktop']) {
    const params = new URLSearchParams({
      url: testUrl,
      strategy,
    });
    params.append('category', 'performance');
    params.append('category', 'seo');
    params.append('category', 'accessibility');
    params.append('category', 'best-practices');
    if (apiKey) params.set('key', apiKey);

    const psiUrl = `https://www.googleapis.com/pagespeedonline/v5/runPagespeed?${params.toString()}`;
    try {
      const res = await fetch(psiUrl);
      const data = await res.json();
      if (!res.ok) {
        console.warn(`  [${strategy.toUpperCase()} ERR ${res.status}] ${data?.error?.message || 'PSI request failed'}`);
        continue;
      }
      const cats = data?.lighthouseResult?.categories || {};
      const audits = data?.lighthouseResult?.audits || {};
      const score = (k) => (cats[k]?.score != null ? Math.round(cats[k].score * 100) : 'N/A');
      console.log(
        `  [${strategy.toUpperCase()}] Perf=${score('performance')} | SEO=${score('seo')} | A11y=${score('accessibility')} | BP=${score('best-practices')} | LCP=${audits['largest-contentful-paint']?.displayValue || 'N/A'} | CLS=${audits['cumulative-layout-shift']?.displayValue || 'N/A'}`
      );
    } catch (err) {
      console.warn(`  [${strategy.toUpperCase()} ERR] ${err.message}`);
    }
  }
}

function executeCalibrationAudit(urls) {
  console.log('\n=== [0] Full-Stack Google, Gemini & Cloudflare Edge Calibration Audit ===');
  const rootDir = path.resolve(__dirname, '..');
  const requiredFiles = [
    'functions/_middleware.js',
    'functions/mcp.js',
    'functions/api/gemini.js',
    'functions/api/search.js',
    'functions/api/ai-grounding.js',
    'public/sitemap.xml',
    'public/sitemap-index.xml',
    'public/sitemap-images.xml',
    'public/sitemap-videos.xml',
    'public/feed.xml',
    'public/feed.json',
    'public/robots.txt',
    'public/_headers',
    'public/_redirects',
    'public/.well-known/agent.json',
    'public/.well-known/agent-skills/index.json',
    'public/.well-known/api-catalog',
    'public/.well-known/http-message-signatures-directory',
    'public/.well-known/mcp-card.json',
    'public/.well-known/mcp/server-card.json',
    'public/.well-known/ai-plugin.json',
    'public/.well-known/ard.json',
    'public/.well-known/openapi.yaml',
    'src/components/GeminiConciergeWidget.jsx',
    'src/utils/webMcp.js',
    'src/utils/analytics.js',
  ];

  const missing = requiredFiles.filter((f) => !fs.existsSync(path.join(rootDir, f)));
  if (missing.length > 0) {
    console.error('  Missing calibrated artifacts:', missing);
    process.exit(1);
  }

  const feedJson = JSON.parse(fs.readFileSync(path.join(rootDir, 'public/feed.json'), 'utf8'));
  const feedXml = fs.readFileSync(path.join(rootDir, 'public/feed.xml'), 'utf8');
  const rssItems = (feedXml.match(/<item>/g) || []).length;
  const jsonItems = Array.isArray(feedJson.items) ? feedJson.items.length : 0;

  console.log(`  Sitemap URLs   : ${urls.length}`);
  console.log(`  RSS Feed Items : ${rssItems}`);
  console.log(`  JSON Feed Items: ${jsonItems}`);
  if (urls.length !== rssItems || urls.length !== jsonItems) {
    console.error(`  Feed sync mismatch: sitemap=${urls.length}, rss=${rssItems}, json=${jsonItems}`);
    process.exit(1);
  }

  const distIdx = path.join(rootDir, 'dist/index.html');
  if (fs.existsSync(distIdx)) {
    const html = fs.readFileSync(distIdx, 'utf8');
    const h1Count = (html.match(/<h1\b/g) || []).length;
    console.log(`  dist/index.html: ${(Buffer.byteLength(html) / 1024).toFixed(1)} kB | H1 count=${h1Count}`);
    if (h1Count !== 1) {
      console.error(`  Expected exactly 1 <h1> in dist/index.html, found ${h1Count}`);
      process.exit(1);
    }
  }
  console.log('  Calibration Audit: PASSED (All Edge, Gemini, Feed & Google API surfaces aligned).');
}

async function executeGeminiEdgeCheck() {
  console.log('\n=== [6] Live Cloudflare Edge Gemini API & AI Search Check ===');
  try {
    const health = await fetch(`${BASE_URL}/api/gemini`).then((r) => r.json());
    console.log(`  GET /api/gemini -> configured=${health.configured} | indexedPages=${health.indexedPages || 'N/A'}`);

    const search = await fetch(`${BASE_URL}/api/search?q=rohan+ekam+balewadi`).then((r) => r.json());
    console.log(`  GET /api/search -> indexedPages=${search.indexedPages} | total=${search.total}`);

    const chat = await fetch(`${BASE_URL}/api/gemini`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ message: 'Summarize Rohan Ekam Balewadi Phase 1 MahaRERA and 2 BHK price.' }),
    });
    const chatData = await chat.json();
    if (chat.ok && chatData.reply) {
      console.log(`  POST /api/gemini -> OK (${chatData.model}, ${chatData.latencyMs}ms, ${chatData.citations?.length || 0} citations)`);
    } else {
      console.warn(`  POST /api/gemini -> ${chat.status}: ${chatData?.error || 'Failed'}`);
    }
  } catch (err) {
    console.warn(`  Gemini Edge Check skipped/failed: ${err.message}`);
  }
}

async function main() {
  const urls = readSitemapUrls();
  console.log(`Google API Suite initialized for ${SITE_PROPERTY} (${urls.length} canonical URLs in sitemap.xml).`);

  if (runCalibrate) executeCalibrationAudit(urls);
  if (runIndexing) await executeIndexingApi(urls);
  if (runSitemaps) await executeGscSitemaps();
  if (runInspect) await executeUrlInspection(urls);
  if (runAnalytics) await executeSearchAnalytics();
  if (runPsi) await executePageSpeedInsights();
  if (runGemini) await executeGeminiEdgeCheck();
}

main().catch((err) => {
  console.error('Google API Suite failed:', err);
  process.exit(1);
});
