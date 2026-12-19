/**
 * Cloudflare Pages Function — Agent & OpenSearch Ranked Query Endpoint
 * Route: https://rohanbuildersekam.com/api/search?q=<query>
 * Indexes all 62 canonical Rohan Ekam Balewadi pages.
 */

import { SEARCH_INDEX } from './search-index.js';

const CORS_HEADERS = {
  'Access-Control-Allow-Origin': '*',
  'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
  'Access-Control-Allow-Headers': 'Content-Type, Accept',
  'Content-Type': 'application/json; charset=utf-8',
  'Cache-Control': 'public, max-age=300, stale-while-revalidate=1800',
  'X-Robots-Tag': 'noindex, follow',
};

function scoreEntry(entry, terms) {
  const title = entry.title.toLowerCase();
  const summary = entry.summary.toLowerCase();
  const tags = entry.tags.toLowerCase();
  const url = entry.url.toLowerCase();
  let score = 0;

  for (const t of terms) {
    if (title.includes(t)) score += 5;
    if (url.includes(t)) score += 4;
    if (tags.includes(t)) score += 3;
    if (summary.includes(t)) score += 2;
  }
  return score;
}

export async function onRequest(context) {
  const { request } = context;

  if (request.method === 'OPTIONS') {
    return new Response(null, { status: 204, headers: CORS_HEADERS });
  }

  let q = '';
  let limit = 12;
  if (request.method === 'GET') {
    const url = new URL(request.url);
    q = url.searchParams.get('q') || url.searchParams.get('query') || url.searchParams.get('topic') || '';
    const rawLimit = Number(url.searchParams.get('limit') || '12');
    if (Number.isFinite(rawLimit) && rawLimit > 0 && rawLimit <= 62) limit = rawLimit;
  } else if (request.method === 'POST') {
    try {
      const body = await request.json();
      q = String(body?.q || body?.query || body?.topic || '');
      const rawLimit = Number(body?.limit || '12');
      if (Number.isFinite(rawLimit) && rawLimit > 0 && rawLimit <= 62) limit = rawLimit;
    } catch {
      q = '';
    }
  } else {
    return new Response(JSON.stringify({ error: 'Method Not Allowed' }), { status: 405, headers: CORS_HEADERS });
  }

  const cleanQ = q.trim().toLowerCase();
  const terms = cleanQ.split(/\s+/).filter(Boolean);

  let ranked;
  if (!terms.length) {
    ranked = SEARCH_INDEX.slice(0, limit);
  } else {
    ranked = SEARCH_INDEX.map((item) => ({ item, score: scoreEntry(item, terms) }))
      .filter((x) => x.score > 0)
      .sort((a, b) => b.score - a.score)
      .slice(0, limit)
      .map((x) => x.item);
  }

  const finalResults = ranked.length > 0 ? ranked : SEARCH_INDEX.slice(0, Math.min(limit, 5));

  return new Response(
    JSON.stringify(
      {
        query: q.trim(),
        indexedPages: SEARCH_INDEX.length,
        total: finalResults.length,
        results: finalResults.map(({ title, url, summary }) => ({ title, url, summary })),
      },
      null,
      2
    ),
    { status: 200, headers: CORS_HEADERS }
  );
}
