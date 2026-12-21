/**
 * Cloudflare Pages Function — Grounded Gemini AI Property Concierge (78-Page RAG)
 * Route: https://rohanbuildersekam.com/api/gemini
 * Requires Cloudflare Pages Environment Secret: GEMINI_API_KEY (or local .dev.vars)
 */

import { SEARCH_INDEX } from './search-index.js';

const CORS_HEADERS = {
  'Access-Control-Allow-Origin': '*',
  'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
  'Access-Control-Allow-Headers': 'Content-Type, Accept',
  'Content-Type': 'application/json; charset=utf-8',
  'Cache-Control': 'no-store',
  'X-Robots-Tag': 'noindex, nofollow',
};

const SYSTEM_INSTRUCTION = `You are the official AI Property Concierge for Rohan Ekam, Balewadi, Pune (rohanbuildersekam.com).
Answer concisely, accurately, and helpfully using ONLY these verified facts:
- Project: Rohan Ekam by Rohan Builders (India) Pvt. Ltd. (Est. 1993, CRISIL DA2+), conceptualized by Ar. Sanjay Mohe (Mindspace Architects).
- Location: Behind Balewadi High Street, on the Mula Riverfront, Balewadi, Pune 411045 (Pune Municipal Corporation / PMC limits with piped municipal water & wide DP roads).
- Scale: 13 contiguous riverfront acres, 9 boutique high-rise towers, 80%+ open space, India's first Level 14 Ground Floor in the Sky (Double Ground Delight), 1.2 km riverfront boardwalk.
- Construction: Monolithic Mivan (ALUFORM) RCC shear-wall construction (Seismic Zone III).
- Configurations & Indicative Base Prices (excl. taxes):
  * 2 BHK PLUS (850–920 sq.ft. RERA carpet): ₹1.45 Cr* onwards
  * 3 BHK Premium Type 1 (1,180–1,280 sq.ft.): ₹1.95 Cr* onwards
  * 3 BHK Grand Corner Type 2 (1,350–1,450 sq.ft.): ₹2.25 Cr* onwards
  * 4 BHK Sky Suite Duplex (1,850–2,200 sq.ft.): ₹2.75 Cr* onwards
  * 4.5 BHK Sky Villa (2,033–2,150 sq.ft.): ₹3.55 Cr*+
- Statutory & Taxes: 6% PMC Stamp Duty (5% for sole female buyer), ₹30,000 capped registration, 5% GST.
- MahaRERA: Phase 1 P52100052298 (Dec 2027 onwards), Phase 2 PR1261012502532 (Dec 2028 onwards), Partner MahaRERA A031262401295.
- APF Banks: SBI, HDFC Bank, ICICI Bank, Axis Bank, Kotak Mahindra Bank, Tata Capital.
- Connectivity: Balewadi High Street 1.2 km (4-5 mins), Metro Line 3 Station 1.5 km (4 mins), Balewadi Stadium 2.4 km (5-6 mins), NH-48 2.2 km, Hinjawadi IT Park Phase 1 6.8 km (12-15 mins), Jupiter/Manipal Hospitals 6-8 mins.
- Pune Real Estate Market Positioning: Balewadi (PIN 411045) sits in West Pune's premier growth belt alongside Baner, Wakad, Aundh, and Hinjawadi—outperforming East Pune (Kharadi/Viman Nagar/Wagholi) on PMC water reliability, contiguous riverfront scale, 8.5%–11.5% historical annual appreciation, and 3.5%–4.5% gross rental yields powered by Metro Line 3 & Pune Ring Road.
- Official Contact / Site Visit: WhatsApp or Call +91 7744009295, or visit https://rohanbuildersekam.com/rohan-ekam-balewadi/site-visit.
Never invent unverified discounts or possession dates. Keep answers crisp (under 140 words) with bullet points when comparing.`;

const GEMINI_MODELS = ['gemini-3.5-flash-lite', 'gemini-3.5-flash', 'gemini-2.5-flash'];

const TOPIC_CITATIONS = [
  { match: /2\s*bhk|1\.45/i, url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/2-bhk', label: '2 BHK Floor Plans & Price' },
  { match: /3\s*bhk|1\.95|2\.25/i, url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/3-bhk', label: '3 BHK Floor Plans & Price' },
  { match: /4\s*bhk|4\.5\s*bhk|penthouse|sky\s*villa|2\.75|3\.55/i, url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/4-bhk', label: '4 & 4.5 BHK Sky Suites' },
  { match: /cost|price|stamp|gst|clp/i, url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/price-cost-sheet', label: '2026 Price & Cost Sheet' },
  { match: /loan|emi|sbi|hdfc|icici|apf/i, url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/home-loan-emi-calculator', label: 'APF Banks & EMI Guide' },
  { match: /rera|p521|pr126|possession|dec\s*2027/i, url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/rera-possession', label: 'MahaRERA & Possession' },
  { match: /level\s*14|sky\s*ground|mohe|double\s*ground/i, url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/guides/level-14-sky-ground', label: 'Level 14 Sky Ground' },
  { match: /mivan|aluform|construction|seismic/i, url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/guides/mivan-aluform-construction-quality', label: 'Mivan ALUFORM Specs' },
  { match: /metro|hinjawadi|high\s*street|commute/i, url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/guides/balewadi-high-street-metro', label: 'Metro Line 3 & Connectivity' },
  { match: /stadium|sports|swim/i, url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/guides/balewadi-stadium-sports-ecosystem', label: 'Balewadi Stadium Ecosystem' },
  { match: /pmc|water|tanker|dp\s*road/i, url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/guides/pmc-water-civic-infrastructure', label: 'PMC Water & Civic Advantage' },
  { match: /ev|solar|green|stp|rainwater/i, url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/ev-sustainability-green-building', label: 'EV & Green Engineering' },
  { match: /school|hospital|jupiter|manipal|senior|family/i, url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/family-senior-friendly-living', label: 'Family & Senior Living' },
  { match: /pune|west\s*pune|east\s*pune|kharadi|baner|wakad|aundh|mahalunge|appreciation|yield|resale|nri/i, url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/guides/west-vs-east-pune', label: 'West vs East Pune Market ROI' },
];

function retrieveGroundedPages(query, limit = 4) {
  const terms = String(query || '')
    .toLowerCase()
    .replace(/[^a-z0-9\s]/g, ' ')
    .split(/\s+/)
    .filter((t) => t.length > 1);
  if (!terms.length) return SEARCH_INDEX.slice(0, limit);

  return SEARCH_INDEX.map((item) => {
    const title = item.title.toLowerCase();
    const url = item.url.toLowerCase();
    const tags = item.tags.toLowerCase();
    const summary = item.summary.toLowerCase();
    let score = 0;
    for (const t of terms) {
      if (title.includes(t)) score += 5;
      if (url.includes(t)) score += 4;
      if (tags.includes(t)) score += 3;
      if (summary.includes(t)) score += 2;
    }
    return { item, score };
  })
    .filter((x) => x.score > 0)
    .sort((a, b) => b.score - a.score)
    .slice(0, limit)
    .map((x) => x.item);
}

function resolveCitations(query, reply, ragPages = []) {
  const hay = `${query} ${reply}`;
  const matched = TOPIC_CITATIONS.filter((c) => c.match.test(hay))
    .slice(0, 3)
    .map(({ url, label }) => ({ url, label }));
  const seen = new Set(matched.map((m) => m.url));
  for (const p of ragPages) {
    if (matched.length >= 3) break;
    if (!seen.has(p.url)) {
      matched.push({ url: p.url, label: p.title.split('|')[0].trim().slice(0, 44) });
      seen.add(p.url);
    }
  }
  if (matched.length > 0) return matched;
  return [
    { url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi', label: 'Rohan Ekam Balewadi Overview' },
    { url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/price-cost-sheet', label: '2026 Price & Cost Sheet' },
  ];
}

function jsonResponse(payload, status = 200) {
  return new Response(JSON.stringify(payload, null, 2), { status, headers: CORS_HEADERS });
}

export async function onRequest(context) {
  const { request, env } = context;

  if (request.method === 'OPTIONS') {
    return new Response(null, { status: 204, headers: CORS_HEADERS });
  }

  if (request.method === 'GET') {
    return jsonResponse({
      service: 'Rohan Ekam Balewadi Gemini AI Concierge',
      models: GEMINI_MODELS,
      configured: Boolean(env?.GEMINI_API_KEY),
      indexedPages: SEARCH_INDEX.length,
      grounding: 'https://rohanbuildersekam.com/api/ai-grounding',
    });
  }

  if (request.method !== 'POST') {
    return jsonResponse({ error: 'Method Not Allowed. Use POST with { message, history }.' }, 405);
  }

  const apiKey = env?.GEMINI_API_KEY;
  if (!apiKey) {
    return jsonResponse(
      {
        error: 'GEMINI_API_KEY is not configured on the edge environment.',
        fallback: 'Please contact our Authorised Relationship Desk on WhatsApp at +91 7744009295.',
      },
      503
    );
  }

  let body;
  try {
    body = await request.json();
  } catch {
    return jsonResponse({ error: 'Invalid JSON request body.' }, 400);
  }

  const userMessage = String(body?.message || '').trim();
  if (!userMessage) {
    return jsonResponse({ error: 'message is required.' }, 400);
  }

  const rawHistory = Array.isArray(body?.history) ? body.history.slice(-6) : [];
  const contents = rawHistory
    .filter((m) => m && (m.role === 'user' || m.role === 'model') && typeof m.text === 'string')
    .map((m) => ({ role: m.role, parts: [{ text: m.text.slice(0, 1000) }] }));

  contents.push({ role: 'user', parts: [{ text: userMessage.slice(0, 1000) }] });

  const ragPages = retrieveGroundedPages(userMessage, 4);
  const ragContext = ragPages.length
    ? `\n\nRelevant verified pages from rohanbuildersekam.com (${SEARCH_INDEX.length}-page index):\n` +
      ragPages.map((p) => `- ${p.title}: ${p.summary} (${p.url})`).join('\n')
    : '';

  const requestPayload = {
    systemInstruction: { parts: [{ text: SYSTEM_INSTRUCTION + ragContext }] },
    contents,
    generationConfig: {
      temperature: 0.3,
      maxOutputTokens: 420,
    },
  };

  const startedAt = Date.now();
  let lastError = null;
  for (const model of GEMINI_MODELS) {
    try {
      const endpoint = `https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent?key=${encodeURIComponent(apiKey)}`;
      const res = await fetch(endpoint, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(requestPayload),
      });

      const data = await res.json().catch(() => ({}));
      if (res.ok) {
        const reply = data?.candidates?.[0]?.content?.parts?.map((p) => p.text || '').join('').trim();
        if (reply) {
          return jsonResponse({
            reply,
            model,
            latencyMs: Date.now() - startedAt,
            groundedFromPages: SEARCH_INDEX.length,
            citations: resolveCitations(userMessage, reply, ragPages),
          });
        }
      }
      lastError = data?.error?.message || `HTTP ${res.status}`;
    } catch (err) {
      lastError = err?.message || 'Fetch error';
    }
  }

  return jsonResponse(
    {
      error: `Gemini API unavailable: ${lastError}`,
      fallback: 'For immediate verified details on Rohan Ekam Balewadi, WhatsApp +91 7744009295.',
    },
    502
  );
}
