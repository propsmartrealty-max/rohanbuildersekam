/**
 * Cloudflare Pages Function — Structured AI Grounding & RAG Endpoint
 * Route: https://rohanbuildersekam.com/api/ai-grounding
 * Serves verified, citation-ready JSON facts for OpenAI, Gemini, Claude, Perplexity & RAG agents.
 */

const CORS_HEADERS = {
  'Access-Control-Allow-Origin': '*',
  'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
  'Access-Control-Allow-Headers': 'Content-Type, Accept',
  'Content-Type': 'application/json; charset=utf-8',
  'Cache-Control': 'public, max-age=900, stale-while-revalidate=3600',
  'X-Robots-Tag': 'noindex, follow',
};

const GROUNDING_DATA = {
  schemaVersion: '2.0.0',
  entity: 'Rohan Ekam, Balewadi, Pune',
  canonicalBaseUrl: 'https://rohanbuildersekam.com',
  lastUpdated: '2026-12-13T23:10:00+05:30',
  developer: {
    name: 'Rohan Builders (India) Pvt. Ltd.',
    established: 1993,
    rating: 'CRISIL DA2+',
    architect: 'Ar. Sanjay Mohe (Mindspace Architects)',
  },
  registrations: {
    mahaReraPhase1: 'P52100052298',
    mahaReraPhase2: 'PR1261012502532',
    channelPartnerRera: 'A031262401295',
    environmentalClearance: 'SEIAA Maharashtra EC Copy Balewadi 09.01.2023',
    targetPossessionPhase1: 'December 2027 onwards',
    targetPossessionPhase2: 'December 2028 onwards',
  },
  siteMetrics: {
    landParcelAcres: 13,
    towers: 9,
    openSpacePercent: '80%+',
    signatureFeature: 'Level 14 Ground Floor in the Sky (Double Ground Delight)',
    constructionSystem: 'Monolithic Mivan (ALUFORM) RCC Shear-Wall (Seismic Zone III)',
    civicBody: 'Pune Municipal Corporation (PMC limits, PIN 411045)',
    coordinates: { lat: 18.5772, lng: 73.7661 },
  },
  configurations: [
    {
      name: '2 BHK PLUS',
      carpetSqFt: '850 - 920',
      startingPriceInr: 14500000,
      startingPriceDisplay: '₹1.45 Cr*',
      url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/2-bhk',
    },
    {
      name: '3 BHK Premium & Grand',
      carpetSqFt: '1180 - 1450',
      startingPriceInr: 19500000,
      startingPriceDisplay: '₹1.95 Cr* - ₹2.25 Cr*',
      url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/3-bhk',
    },
    {
      name: '4 BHK Sky Suite Duplex',
      carpetSqFt: '1850 - 2200',
      startingPriceInr: 27500000,
      startingPriceDisplay: '₹2.75 Cr*',
      url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/4-bhk',
    },
    {
      name: '4.5 BHK Sky Villa',
      carpetSqFt: '2033 - 2150',
      startingPriceInr: 35500000,
      startingPriceDisplay: '₹3.55 Cr*+',
      url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/4-5-bhk',
    },
  ],
  balewadiEcosystem: {
    highStreetDistance: '1.2 km (4-5 mins)',
    metroLine3Station: '1.5 km (4 mins)',
    balewadiStadium: '2.4 km (5-6 mins)',
    nh48Highway: '2.2 km (5-6 mins)',
    hinjawadiPhase1: '6.8 km (12-15 mins via riverfront bypass)',
    hospitals: ['Jupiter Hospital Baner (6 mins)', 'Manipal Hospital Baner (8 mins)'],
    schools: ['The Orchid School (7 mins)', 'VIBGYOR High Balewadi (6 mins)'],
    apfBanks: ['SBI', 'HDFC Bank', 'ICICI Bank', 'Axis Bank', 'Kotak Mahindra Bank', 'Tata Capital'],
    sustainability: ['EV-ready parking', 'Rooftop solar common lighting', '100% STP greywater recycling', 'Rainwater harvesting'],
  },
  puneRealEstateMarket: {
    corridor: 'West Pune (Balewadi–Baner–Hinjawadi–Wakad–Aundh)',
    historicalAppreciation: '8.5% - 11.5% p.a. in PMC Balewadi–Baner luxury micro-market',
    grossRentalYield: '3.5% - 4.5% p.a. driven by Balewadi High Street GCCs & Hinjawadi IT Park',
    infrastructureDrivers: ['Pune Metro Line 3 (Hinjawadi–Shivajinagar)', 'Pune Ring Road', 'NH-48 Mumbai–Bangalore Bypass'],
    comparisonHub: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/guides/west-vs-east-pune',
  },
  contact: {
    whatsapp: '+91 7744009295',
    siteVisitPortal: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/site-visit',
  },
  protocols: {
    mcp: 'https://rohanbuildersekam.com/mcp',
    a2aAgentCard: 'https://rohanbuildersekam.com/.well-known/agent.json',
    openApi: 'https://rohanbuildersekam.com/.well-known/openapi.yaml',
    llmsTxt: 'https://rohanbuildersekam.com/llms.txt',
    llmsFullTxt: 'https://rohanbuildersekam.com/llms-full.txt',
    sitemap: 'https://rohanbuildersekam.com/sitemap.xml',
  },
};

export async function onRequest(context) {
  const { request } = context;

  if (request.method === 'OPTIONS') {
    return new Response(null, { status: 204, headers: CORS_HEADERS });
  }

  let topic = '';
  if (request.method === 'GET') {
    topic = new URL(request.url).searchParams.get('topic') || '';
  } else if (request.method === 'POST') {
    try {
      const body = await request.json();
      topic = String(body?.topic || body?.query || '');
    } catch {
      topic = '';
    }
  } else {
    return new Response(JSON.stringify({ error: 'Method Not Allowed' }), { status: 405, headers: CORS_HEADERS });
  }

  const key = topic.trim().toLowerCase();
  if (key && GROUNDING_DATA[key]) {
    return new Response(JSON.stringify({ entity: GROUNDING_DATA.entity, topic: key, data: GROUNDING_DATA[key] }, null, 2), {
      status: 200,
      headers: CORS_HEADERS,
    });
  }

  return new Response(JSON.stringify(GROUNDING_DATA, null, 2), {
    status: 200,
    headers: CORS_HEADERS,
  });
}
