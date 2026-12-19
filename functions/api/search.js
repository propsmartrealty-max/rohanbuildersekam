/**
 * Cloudflare Pages Function — Agent & OpenSearch Query Endpoint
 * Route: https://rohanbuildersekam.com/api/search?q=<query>
 */

const CORS_HEADERS = {
  'Access-Control-Allow-Origin': '*',
  'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
  'Access-Control-Allow-Headers': 'Content-Type, Accept',
  'Content-Type': 'application/json; charset=utf-8',
  'Cache-Control': 'public, max-age=300, stale-while-revalidate=1800',
  'X-Robots-Tag': 'noindex, follow',
};

const INDEX_ENTRIES = [
  {
    title: 'Rohan Ekam Balewadi Official 3D Showcase',
    url: 'https://rohanbuildersekam.com/',
    summary: '13-acre Mula riverfront 2, 3 & 4 BHK residences by Rohan Builders & Ar. Sanjay Mohe from ₹1.45 Cr*.',
    tags: 'overview 2bhk 3bhk 4bhk balewadi riverfront maharera',
  },
  {
    title: 'Flats in Balewadi Pune | Rohan Ekam Hub',
    url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi',
    summary: 'Master hub for flats in Balewadi behind High Street (PIN 411045) with PMC water & Dec 2027 possession.',
    tags: 'balewadi flats 411045 pmc overview',
  },
  {
    title: 'Rohan Ekam 2 BHK Price & Floor Plan (₹1.45 Cr*)',
    url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/2-bhk',
    summary: '850–920 sq.ft. RERA carpet area Rohan PLUS 2 BHK apartments from ₹1.45 Cr*.',
    tags: '2bhk 2 bhk price floor plan 1.45 cr',
  },
  {
    title: 'Rohan Ekam 3 BHK Price & Floor Plans (₹1.95 Cr*+)',
    url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/3-bhk',
    summary: '1,180–1,450 sq.ft. Type 1/2/3 corner 3 BHK flats in Balewadi from ₹1.95 Cr*.',
    tags: '3bhk 3 bhk price floor plan 1.95 cr 2.25 cr',
  },
  {
    title: 'Rohan Ekam 4 & 4.5 BHK Sky Suites & Penthouses',
    url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/4-bhk',
    summary: '1,850–2,200 sq.ft. duplex penthouses & 4.5 BHK sky villas from ₹2.75 Cr* to ₹3.55 Cr*+.',
    tags: '4bhk 4.5bhk penthouse sky villa duplex 2.75 cr 3.55 cr',
  },
  {
    title: '2026 Price List, Stamp Duty & CLP Cost Sheet',
    url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/price-cost-sheet',
    summary: 'Complete 2026 cost sheet with 6%/5% PMC stamp duty, ₹30,000 registration, 5% GST & CLP milestones.',
    tags: 'price cost sheet stamp duty gst clp budget',
  },
  {
    title: 'Home Loan, APF Banks & EMI Guide',
    url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/home-loan-emi-calculator',
    summary: 'SBI, HDFC, ICICI, Axis, Kotak & Tata Capital APF approvals and 80% LTV EMI tables.',
    tags: 'home loan emi sbi hdfc icici axis apf banks',
  },
  {
    title: 'MahaRERA P52100052298 / PR1261012502532 & Possession',
    url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/rera-possession',
    summary: 'Verified MahaRERA Phase 1 (Dec 2027+) & Phase 2 (Dec 2028+) timelines and SEIAA EC.',
    tags: 'rera maharera p52100052298 pr1261012502532 possession dec 2027',
  },
  {
    title: 'Level 14 Ground Floor in the Sky Architecture',
    url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/guides/level-14-sky-ground',
    summary: 'Ar. Sanjay Mohe suspended sky bridge connecting 9 towers 140+ ft overhead.',
    tags: 'level 14 sky ground sanjay mohe double ground',
  },
  {
    title: 'Mivan ALUFORM Monolithic Construction Quality',
    url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/guides/mivan-aluform-construction-quality',
    summary: 'Seismic Zone III shear-wall RCC construction with zero brick joints and lower society maintenance.',
    tags: 'mivan aluform construction seismic quality',
  },
  {
    title: 'Balewadi High Street & Pune Metro Line 3 Connectivity',
    url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/guides/balewadi-high-street-metro',
    summary: '1.2 km to Balewadi High Street, 1.5 km to Metro Line 3 Station, 12–15 mins to Hinjawadi IT Park.',
    tags: 'metro line 3 high street hinjawadi commute connectivity',
  },
  {
    title: 'Balewadi Stadium Sports Ecosystem',
    url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/guides/balewadi-stadium-sports-ecosystem',
    summary: '5 mins to 140-acre Shree Shiv Chhatrapati Sports Complex & 50m Olympic pool on-site.',
    tags: 'stadium sports swimming athletics complex',
  },
  {
    title: 'PMC Municipal Water & Balewadi Civic Advantage',
    url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/guides/pmc-water-civic-infrastructure',
    summary: 'Piped PMC municipal water & 24m/30m DP roads in Balewadi PIN 411045 vs outer tanker suburbs.',
    tags: 'pmc water tanker dp road civic infrastructure',
  },
  {
    title: 'EV-Ready Parking & Green Building Engineering',
    url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/ev-sustainability-green-building',
    summary: 'EV charging bays, rooftop solar, 100% STP greywater recycling & rainwater harvesting.',
    tags: 'ev charging solar stp rainwater green sustainability',
  },
  {
    title: 'Family, Kid-Safe & Senior-Friendly Living',
    url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/family-senior-friendly-living',
    summary: 'Vehicle-free Level 14 Sky Ground, Jupiter/Manipal hospitals & Orchid/VIBGYOR schools.',
    tags: 'family kids senior schools hospitals jupiter manipal',
  },
];

export async function onRequest(context) {
  const { request } = context;

  if (request.method === 'OPTIONS') {
    return new Response(null, { status: 204, headers: CORS_HEADERS });
  }

  let q = '';
  if (request.method === 'GET') {
    const url = new URL(request.url);
    q = url.searchParams.get('q') || url.searchParams.get('query') || url.searchParams.get('topic') || '';
  } else if (request.method === 'POST') {
    try {
      const body = await request.json();
      q = String(body?.q || body?.query || body?.topic || '');
    } catch {
      q = '';
    }
  } else {
    return new Response(JSON.stringify({ error: 'Method Not Allowed' }), { status: 405, headers: CORS_HEADERS });
  }

  const cleanQ = q.trim().toLowerCase();
  const terms = cleanQ.split(/\s+/).filter(Boolean);
  const results = terms.length
    ? INDEX_ENTRIES.filter((item) => {
        const hay = `${item.title} ${item.summary} ${item.tags}`.toLowerCase();
        return terms.some((t) => hay.includes(t));
      })
    : INDEX_ENTRIES;

  return new Response(
    JSON.stringify(
      {
        query: q.trim(),
        total: results.length,
        results: (results.length ? results : INDEX_ENTRIES.slice(0, 5)).map(({ title, url, summary }) => ({
          title,
          url,
          summary,
        })),
      },
      null,
      2
    ),
    { status: 200, headers: CORS_HEADERS }
  );
}
