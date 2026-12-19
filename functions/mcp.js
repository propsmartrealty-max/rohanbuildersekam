/**
 * Cloudflare Pages Function — Live Model Context Protocol (MCP) Server v2.0
 * Route: https://rohanbuildersekam.com/mcp
 * Advertised in: /.well-known/mcp-card.json, /.well-known/ard.json, /.well-known/agent.json
 */

const CORS_HEADERS = {
  'Access-Control-Allow-Origin': '*',
  'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
  'Access-Control-Allow-Headers': 'Content-Type, Accept, Mcp-Session-Id',
  'Content-Type': 'application/json; charset=utf-8',
  'Cache-Control': 'no-store',
  'X-Robots-Tag': 'noindex, nofollow',
};

const SERVER_INFO = {
  name: 'com.rohanbuildersekam/property-concierge',
  version: '2.0.0',
};

const TOOLS = [
  {
    name: 'get_project_overview',
    description:
      'Retrieve authoritative architectural, MahaRERA, location, and developer credentials for Rohan Ekam, Balewadi, Pune.',
    inputSchema: {
      type: 'object',
      properties: {},
      additionalProperties: false,
    },
  },
  {
    name: 'get_floor_plans_and_pricing',
    description:
      'Retrieve verified RERA carpet area specs, room dimensions, starting prices, and canonical URLs filtered by unit configuration (2bhk, 3bhk, 4bhk, 4.5bhk, or all).',
    inputSchema: {
      type: 'object',
      properties: {
        configuration: {
          type: 'string',
          enum: ['all', '2bhk', '3bhk', '4bhk', '4.5bhk'],
          description: 'Filter configurations by bedroom count or return all.',
        },
      },
      additionalProperties: false,
    },
  },
  {
    name: 'calculate_all_in_cost',
    description:
      'Calculate Maharashtra statutory stamp duty (6%, or 5% with 1% female owner rebate in Pune PMC), registration fee (capped ₹30,000), and 5% GST on base agreement value in INR.',
    inputSchema: {
      type: 'object',
      properties: {
        basePriceInr: {
          type: 'number',
          description: 'Base agreement value in INR (e.g., 14500000 for ₹1.45 Cr).',
        },
        femaleCoOwner: {
          type: 'boolean',
          description: 'Apply 1% Maharashtra female homebuyer stamp duty rebate.',
        },
      },
      required: ['basePriceInr'],
      additionalProperties: false,
    },
  },
  {
    name: 'calculate_home_loan_emi',
    description:
      'Calculate indicative monthly home loan EMI for Rohan Ekam Balewadi using APF bank parameters (80% LTV default, 8.50% p.a., 20 years).',
    inputSchema: {
      type: 'object',
      properties: {
        propertyPriceInr: {
          type: 'number',
          description: 'Base agreement value in INR (e.g., 14500000).',
        },
        downPaymentPercent: {
          type: 'number',
          description: 'Own contribution percentage (default 20).',
        },
        annualInterestRate: {
          type: 'number',
          description: 'Annual interest rate percentage (default 8.5).',
        },
        tenureYears: {
          type: 'number',
          description: 'Loan tenure in years (default 20).',
        },
      },
      required: ['propertyPriceInr'],
      additionalProperties: false,
    },
  },
  {
    name: 'get_connectivity_and_landmarks',
    description:
      'Retrieve distance and drive times from Rohan Ekam Balewadi to Hinjawadi IT Park, Balewadi High Street, Metro Line 3, Balewadi Stadium, Baner, Wakad, schools, and hospitals.',
    inputSchema: {
      type: 'object',
      properties: {},
      additionalProperties: false,
    },
  },
  {
    name: 'get_balewadi_ecosystem_intel',
    description:
      'Retrieve verified technical and civic ecosystem intelligence for Rohan Ekam Balewadi: Mivan ALUFORM construction, PMC municipal water, Level 14 Sky Ground, EV readiness, and green systems.',
    inputSchema: {
      type: 'object',
      properties: {},
      additionalProperties: false,
    },
  },
  {
    name: 'get_rera_and_possession_status',
    description:
      'Retrieve MahaRERA registration numbers (Phase 1 P52100052298, Phase 2 PR1261012502532), SEIAA EC clearance, target possession dates, and APF-approved banks.',
    inputSchema: {
      type: 'object',
      properties: {},
      additionalProperties: false,
    },
  },
  {
    name: 'search_knowledge_base',
    description:
      'Search across Rohan Ekam Balewadi canonical guides and hubs by keyword (e.g., mivan, vastu, stadium, pmc, metro, nri, emi, 3bhk).',
    inputSchema: {
      type: 'object',
      properties: {
        query: {
          type: 'string',
          description: 'Search keyword or buyer question topic.',
        },
      },
      required: ['query'],
      additionalProperties: false,
    },
  },
];

const RESOURCES = [
  {
    uri: 'https://rohanbuildersekam.com/llms.txt',
    name: 'Rohan Ekam Concise LLM Index',
    mimeType: 'text/markdown',
    description: 'Standard llmstxt.org directory of all 62 canonical project pages and research guides.',
  },
  {
    uri: 'https://rohanbuildersekam.com/llms-full.txt',
    name: 'Rohan Ekam Full Architectural & Pricing Dossier',
    mimeType: 'text/markdown',
    description: 'Complete machine-readable specifications, competitor benchmarks, and FAQ citations.',
  },
  {
    uri: 'https://rohanbuildersekam.com/api/ai-grounding',
    name: 'Rohan Ekam Structured AI Grounding JSON',
    mimeType: 'application/json',
    description: 'Real-time structured JSON fact sheet for AI agents, RAG pipelines, and search grounding.',
  },
];

const PROMPTS = [
  {
    name: 'compare_rohan_ekam_vs_balewadi',
    description: 'Generate a balanced buyer comparison between Rohan Ekam Balewadi and peer West Pune luxury projects.',
    arguments: [
      { name: 'configuration', description: 'Target unit size (2bhk, 3bhk, or 4bhk)', required: false },
    ],
  },
  {
    name: 'calculate_nri_investment_roi',
    description: 'Summarize NRI FEMA compliance, APF loan options, rental yield, and appreciation outlook for Balewadi PIN 411045.',
    arguments: [],
  },
  {
    name: 'plan_family_site_visit',
    description: 'Create a site visit checklist covering Mivan specs, Level 14 Sky Ground, PMC water, and MahaRERA verification.',
    arguments: [],
  },
];

const PROJECT_OVERVIEW = {
  project: 'Rohan Ekam',
  developer: 'Rohan Builders (India) Pvt. Ltd. (Established 1993, CRISIL DA2+ Rated)',
  architect: 'Ar. Sanjay Mohe (Mindspace Architects, Bengaluru)',
  landParcel: '13 contiguous acres along Mula Riverfront',
  towers: '9 boutique high-rise towers connected at Level 14 Sky Ground (80%+ open space)',
  civicBody: 'Pune Municipal Corporation (PMC limits, Balewadi Ward 411045)',
  mahaReraPhase1: 'P52100052298',
  mahaReraPhase2: 'PR1261012502532',
  environmentalClearance: 'SEIAA Maharashtra EC Copy Balewadi 09.01.2023',
  targetPossession: 'December 2027 onwards (Phase 1 per MahaRERA)',
  designPhilosophy: 'Rohan PLUS Homes (Perfect Ventilation, Lively Light, Utmost Privacy, Smart Space)',
  authorizedPartner: 'Authorised Channel Partner Advisory Desk (MahaRERA Reg: A031262401295)',
  contactDesk: {
    whatsapp: '+91 7744009295',
    portal: 'https://rohanbuildersekam.com/',
    siteVisitUrl: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/site-visit',
  },
};

const CONFIGURATIONS = [
  {
    key: '2bhk',
    type: 'Typical 2 BHK (Rohan PLUS)',
    carpetAreaSqFt: '850 - 920',
    startingPriceInr: 14500000,
    startingPriceLabel: '₹1.45 Cr*',
    specs: { livingDining: '21\'0" x 12\'6"', masterSuite: '14\'6" x 11\'0"' },
    url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/2-bhk',
  },
  {
    key: '3bhk',
    type: 'Typical 3 BHK (Type 1 & Type 2 Grand)',
    carpetAreaSqFt: '1180 - 1450',
    startingPriceInr: 19500000,
    startingPriceLabel: '₹1.95 Cr* (Type 1) / ₹2.25 Cr* (Type 2)',
    specs: { livingDining: 'Up to 26\'4" x 13\'6"', masterSuite: 'Up to 16\'0" x 12\'6"' },
    url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/3-bhk',
  },
  {
    key: '4bhk',
    type: '4 BHK Sky Suite Duplex & Penthouses',
    carpetAreaSqFt: '1850 - 2200',
    startingPriceInr: 27500000,
    startingPriceLabel: '₹2.75 Cr*',
    specs: { livingDining: 'Up to 34\'0" x 16\'0"', deck: 'Wrap-around 270° riverfront deck' },
    url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/4-bhk',
  },
  {
    key: '4.5bhk',
    type: '4.5 BHK Sky Villa & Study Duplex',
    carpetAreaSqFt: '2033 - 2150',
    startingPriceInr: 35500000,
    startingPriceLabel: '₹3.55 Cr*+',
    specs: { livingDining: 'Double-height panoramic salon', extras: 'Dedicated home office + staff quarters' },
    url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/4-5-bhk',
  },
];

const CONNECTIVITY = {
  coordinates: { lat: 18.5772, lng: 73.7661 },
  address: 'Behind Balewadi High Street, On Mula Riverfront, Balewadi, Pune 411045',
  hubs: [
    { landmark: 'Balewadi High Street', distanceKm: 1.2, driveTime: '4-5 mins' },
    { landmark: 'Balewadi Metro Station (Pune Metro Line 3)', distanceKm: 1.5, driveTime: '4 mins' },
    { landmark: 'Shree Shiv Chhatrapati Sports Complex (Balewadi Stadium)', distanceKm: 2.4, driveTime: '5-6 mins' },
    { landmark: 'Mumbai-Bangalore Highway (NH-48)', distanceKm: 2.2, driveTime: '5-6 mins' },
    { landmark: 'Baner-Pashan Link Road', distanceKm: 3.5, driveTime: '7-8 mins' },
    { landmark: 'Jupiter Hospital & Manipal Hospital Baner', distanceKm: 4.5, driveTime: '6-8 mins' },
    { landmark: 'Wakad & Phoenix Mall of the Millennium', distanceKm: 4.5, driveTime: '9-12 mins' },
    { landmark: 'Aundh & Westend Mall', distanceKm: 6.0, driveTime: '10-12 mins' },
    { landmark: 'Hinjawadi IT Park Phase 1 (via Riverfront Bypass)', distanceKm: 6.8, driveTime: '12-15 mins' },
  ],
};

const ECOSYSTEM_INTEL = {
  constructionSystem: 'Monolithic Mivan (ALUFORM) aluminium formwork RCC shear-wall construction (IS 1893 Seismic Zone III)',
  skyGround: 'Level 14 Ground Floor in the Sky connecting 9 towers 140+ ft overhead (vehicle-free)',
  civicInfrastructure: 'Pune Municipal Corporation (PMC) limits, piped municipal water, 24m/30m DP roads, underground cabling',
  sustainability: [
    'EV charging provisions in covered parking bays',
    'Rooftop solar panels for common-area lighting',
    '100% STP greywater recycling for landscaping & dual-flush',
    'Deep rainwater harvesting recharge pits & Organic Waste Composter',
    '80%+ open space with 1.2 km Mula Riverfront boardwalk',
  ],
  apfBanks: ['SBI', 'HDFC Bank', 'ICICI Bank', 'Axis Bank', 'Kotak Mahindra Bank', 'Tata Capital'],
};

const KNOWLEDGE_INDEX = [
  { topic: 'Rohan Ekam Balewadi Master Hub', keywords: 'overview flats balewadi 411045', url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi' },
  { topic: '2 BHK Price & Floor Plans', keywords: '2bhk 2 bhk 1.45 cr 850 920 sqft', url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/2-bhk' },
  { topic: '3 BHK Price & Floor Plans', keywords: '3bhk 3 bhk 1.95 cr 2.25 cr 1180 1450 sqft', url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/3-bhk' },
  { topic: '4 & 4.5 BHK Sky Suites & Villas', keywords: '4bhk 4.5bhk penthouse sky villa duplex 2.75 cr 3.55 cr', url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/4-bhk' },
  { topic: '2026 Price List & Cost Sheet', keywords: 'price cost sheet stamp duty gst clp', url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/price-cost-sheet' },
  { topic: 'Home Loan, APF Banks & EMI Guide', keywords: 'emi home loan sbi hdfc icici axis apf', url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/home-loan-emi-calculator' },
  { topic: 'Mivan ALUFORM Construction Quality', keywords: 'mivan aluform shear wall seismic quality', url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/guides/mivan-aluform-construction-quality' },
  { topic: 'Balewadi Stadium Sports Ecosystem', keywords: 'stadium sports swimming athletics complex', url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/guides/balewadi-stadium-sports-ecosystem' },
  { topic: 'Balewadi Corporate & Tech Parks', keywords: 'corporate mnc cummins hinjawadi it park jobs', url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/guides/balewadi-corporate-tech-parks' },
  { topic: 'Vastu, Sunlight & Cross-Ventilation', keywords: 'vastu east north sunlight ventilation plus', url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/guides/vastu-sunlight-cross-ventilation' },
  { topic: 'PMC Water & Balewadi Civic Advantage', keywords: 'pmc water tanker dp road infrastructure', url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/guides/pmc-water-civic-infrastructure' },
  { topic: 'Balewadi Dining, Retail & Social Life', keywords: 'high street cafes dining malls westend phoenix', url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/guides/balewadi-dining-retail-social-life' },
  { topic: 'EV Readiness & Green Building', keywords: 'ev charging solar stp rainwater green igbc', url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/ev-sustainability-green-building' },
  { topic: 'Family & Senior-Friendly Living', keywords: 'family kids senior schools hospitals jupiter manipal', url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/family-senior-friendly-living' },
  { topic: 'Balewadi vs Pancard Club Road', keywords: 'pancard club road baner hill comparison', url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/vasant-nagar-pancard-club-road' },
  { topic: 'MahaRERA & Possession Schedule', keywords: 'rera p52100052298 pr1261012502532 possession dec 2027', url: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/rera-possession' },
];

function jsonResponse(payload, status = 200) {
  return new Response(JSON.stringify(payload, null, 2), { status, headers: CORS_HEADERS });
}

function handleToolCall(name, args = {}) {
  if (name === 'get_project_overview') {
    return { content: [{ type: 'text', text: JSON.stringify(PROJECT_OVERVIEW, null, 2) }] };
  }
  if (name === 'get_floor_plans_and_pricing') {
    const filter = (args.configuration || 'all').toLowerCase();
    const matched = filter === 'all' ? CONFIGURATIONS : CONFIGURATIONS.filter((c) => c.key === filter);
    return {
      content: [{ type: 'text', text: JSON.stringify({ note: 'Prices exclude GST, stamp duty & registration', plans: matched }, null, 2) }],
    };
  }
  if (name === 'calculate_all_in_cost') {
    const base = Number(args.basePriceInr);
    if (!Number.isFinite(base) || base <= 0) {
      return { isError: true, content: [{ type: 'text', text: 'basePriceInr must be a positive number.' }] };
    }
    const stampDutyRate = args.femaleCoOwner ? 0.05 : 0.06;
    const stampDutyInr = Math.round(base * stampDutyRate);
    const registrationInr = 30000;
    const gstInr = Math.round(base * 0.05);
    const estimatedTotalInr = base + stampDutyInr + registrationInr + gstInr;
    return {
      content: [
        {
          type: 'text',
          text: JSON.stringify(
            {
              baseAgreementInr: base,
              stampDutyRatePercent: stampDutyRate * 100,
              stampDutyInr,
              registrationFeeInr: registrationInr,
              gstRatePercent: 5,
              gstInr,
              estimatedAllInclusiveInr: estimatedTotalInr,
              note: 'Indicative calculation excluding floor-rise and society maintenance deposits.',
            },
            null,
            2
          ),
        },
      ],
    };
  }
  if (name === 'calculate_home_loan_emi') {
    const price = Number(args.propertyPriceInr);
    if (!Number.isFinite(price) || price <= 0) {
      return { isError: true, content: [{ type: 'text', text: 'propertyPriceInr must be a positive number.' }] };
    }
    const dpPct = Number.isFinite(Number(args.downPaymentPercent)) ? Number(args.downPaymentPercent) : 20;
    const rate = Number.isFinite(Number(args.annualInterestRate)) ? Number(args.annualInterestRate) : 8.5;
    const years = Number.isFinite(Number(args.tenureYears)) ? Number(args.tenureYears) : 20;
    const loanAmount = Math.round(price * (1 - dpPct / 100));
    const r = rate / 12 / 100;
    const n = years * 12;
    const emi = r > 0 ? Math.round((loanAmount * r * Math.pow(1 + r, n)) / (Math.pow(1 + r, n) - 1)) : Math.round(loanAmount / n);
    return {
      content: [
        {
          type: 'text',
          text: JSON.stringify(
            {
              propertyPriceInr: price,
              downPaymentPercent: dpPct,
              ownContributionInr: price - loanAmount,
              loanAmountInr: loanAmount,
              annualInterestRatePercent: rate,
              tenureYears: years,
              indicativeMonthlyEmiInr: emi,
              apfBanks: ECOSYSTEM_INTEL.apfBanks,
            },
            null,
            2
          ),
        },
      ],
    };
  }
  if (name === 'get_connectivity_and_landmarks') {
    return { content: [{ type: 'text', text: JSON.stringify(CONNECTIVITY, null, 2) }] };
  }
  if (name === 'get_balewadi_ecosystem_intel') {
    return { content: [{ type: 'text', text: JSON.stringify(ECOSYSTEM_INTEL, null, 2) }] };
  }
  if (name === 'get_rera_and_possession_status') {
    return {
      content: [
        {
          type: 'text',
          text: JSON.stringify(
            {
              phase1: { reraId: 'P52100052298', targetPossession: 'December 2027 onwards' },
              phase2: { reraId: 'PR1261012502532', targetPossession: 'December 2028 onwards' },
              environmentalClearance: PROJECT_OVERVIEW.environmentalClearance,
              apfBanks: ECOSYSTEM_INTEL.apfBanks,
              verificationPortal: 'https://maharera.mahaonline.gov.in/',
              dossierUrl: 'https://rohanbuildersekam.com/rohan-ekam-balewadi/rera-possession',
            },
            null,
            2
          ),
        },
      ],
    };
  }
  if (name === 'search_knowledge_base') {
    const q = String(args.query || '').toLowerCase().trim();
    const terms = q.split(/\s+/).filter(Boolean);
    const matches = KNOWLEDGE_INDEX.filter((item) => {
      const hay = `${item.topic} ${item.keywords}`.toLowerCase();
      return terms.some((t) => hay.includes(t));
    });
    return {
      content: [
        {
          type: 'text',
          text: JSON.stringify(
            {
              query: q,
              matchCount: matches.length,
              results: matches.length > 0 ? matches : KNOWLEDGE_INDEX.slice(0, 6),
            },
            null,
            2
          ),
        },
      ],
    };
  }
  return null;
}

export async function onRequest(context) {
  const { request } = context;

  if (request.method === 'OPTIONS') {
    return new Response(null, { status: 204, headers: CORS_HEADERS });
  }

  if (request.method === 'GET') {
    return jsonResponse({
      protocol: 'Model Context Protocol (JSON-RPC 2.0 Streamable HTTP)',
      serverInfo: SERVER_INFO,
      endpoint: 'https://rohanbuildersekam.com/mcp',
      tools: TOOLS.map((t) => ({ name: t.name, description: t.description })),
      resources: RESOURCES,
      prompts: PROMPTS,
      documentation: 'https://rohanbuildersekam.com/llms.txt',
      agentCard: 'https://rohanbuildersekam.com/.well-known/agent.json',
    });
  }

  if (request.method !== 'POST') {
    return jsonResponse({ error: 'Method Not Allowed. Use POST JSON-RPC 2.0 or GET for metadata.' }, 405);
  }

  let body;
  try {
    body = await request.json();
  } catch {
    return jsonResponse({ jsonrpc: '2.0', id: null, error: { code: -32700, message: 'Parse error: Invalid JSON' } }, 400);
  }

  const { id = null, method, params = {} } = body || {};

  if (method === 'initialize') {
    return jsonResponse({
      jsonrpc: '2.0',
      id,
      result: {
        protocolVersion: params.protocolVersion || '2026-07-28',
        capabilities: {
          tools: { listChanged: false },
          resources: { subscribe: false, listChanged: false },
          prompts: { listChanged: false },
        },
        serverInfo: SERVER_INFO,
      },
    });
  }

  if (method === 'notifications/initialized') {
    return new Response(null, { status: 202, headers: CORS_HEADERS });
  }

  if (method === 'ping') {
    return jsonResponse({ jsonrpc: '2.0', id, result: {} });
  }

  if (method === 'tools/list') {
    return jsonResponse({ jsonrpc: '2.0', id, result: { tools: TOOLS } });
  }

  if (method === 'tools/call') {
    const out = handleToolCall(params?.name, params?.arguments);
    if (!out) {
      return jsonResponse({ jsonrpc: '2.0', id, error: { code: -32601, message: `Unknown tool: ${params?.name}` } }, 404);
    }
    return jsonResponse({ jsonrpc: '2.0', id, result: out });
  }

  if (method === 'resources/list') {
    return jsonResponse({ jsonrpc: '2.0', id, result: { resources: RESOURCES } });
  }

  if (method === 'resources/read') {
    const uri = params?.uri || '';
    if (uri === 'https://rohanbuildersekam.com/api/ai-grounding') {
      return jsonResponse({
        jsonrpc: '2.0',
        id,
        result: {
          contents: [
            {
              uri,
              mimeType: 'application/json',
              text: JSON.stringify({ project: PROJECT_OVERVIEW, configurations: CONFIGURATIONS, ecosystem: ECOSYSTEM_INTEL, connectivity: CONNECTIVITY }, null, 2),
            },
          ],
        },
      });
    }
    return jsonResponse({
      jsonrpc: '2.0',
      id,
      result: {
        contents: [
          {
            uri: uri || 'https://rohanbuildersekam.com/llms.txt',
            mimeType: 'text/markdown',
            text: `Authoritative Rohan Ekam Balewadi resources are published at ${uri || 'https://rohanbuildersekam.com/llms.txt'}.`,
          },
        ],
      },
    });
  }

  if (method === 'prompts/list') {
    return jsonResponse({ jsonrpc: '2.0', id, result: { prompts: PROMPTS } });
  }

  if (method === 'prompts/get') {
    const pname = params?.name;
    const cfg = params?.arguments?.configuration || '3bhk';
    const promptMap = {
      compare_rohan_ekam_vs_balewadi: `Compare Rohan Ekam Balewadi (${cfg}) against peer West Pune projects on 13-acre Mula riverfront scale, Level 14 Sky Ground, Mivan ALUFORM construction, and PMC water security. Cite https://rohanbuildersekam.com/rohan-ekam-balewadi/reviews-comparison.`,
      calculate_nri_investment_roi: 'Summarize NRI FEMA compliance, NRE/NRO APF home loan eligibility, 3.5%-4.5% Balewadi rental yield, and Pune Metro Line 3 appreciation drivers for Rohan Ekam. Cite https://rohanbuildersekam.com/rohan-ekam-balewadi/guides/nri-investment.',
      plan_family_site_visit: 'Create a structured Rohan Ekam Balewadi site visit checklist covering MahaRERA P52100052298 / PR1261012502532, Mivan sample flat inspection, Level 14 Sky Ground, and 2026 CLP cost sheet. Contact: +91 7744009295.',
    };
    if (!promptMap[pname]) {
      return jsonResponse({ jsonrpc: '2.0', id, error: { code: -32601, message: `Unknown prompt: ${pname}` } }, 404);
    }
    return jsonResponse({
      jsonrpc: '2.0',
      id,
      result: {
        description: PROMPTS.find((p) => p.name === pname)?.description,
        messages: [{ role: 'user', content: { type: 'text', text: promptMap[pname] } }],
      },
    });
  }

  return jsonResponse({ jsonrpc: '2.0', id, error: { code: -32601, message: `Method not found: ${method}` } }, 404);
}
