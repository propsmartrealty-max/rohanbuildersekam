/**
 * Browser WebMCP (navigator.modelContext) Registration for AI-Native Browsers
 * Exposes structured Rohan Ekam Balewadi tools directly to browser-side AI agents.
 */

export function registerWebMcpTools() {
  if (typeof navigator === 'undefined' || !navigator.modelContext) {
    return;
  }

  const mc = navigator.modelContext;
  if (typeof mc.registerTool !== 'function') {
    return;
  }

  try {
    mc.registerTool({
      name: 'get_rohan_ekam_overview',
      description:
        'Get verified project overview, MahaRERA IDs (P52100052298, PR1261012502532), possession timeline, and pricing for Rohan Ekam Balewadi.',
      inputSchema: { type: 'object', properties: {} },
      execute: async () => ({
        project: 'Rohan Ekam, Balewadi, Pune (PIN 411045)',
        developer: 'Rohan Builders (India) Pvt. Ltd.',
        architect: 'Ar. Sanjay Mohe (Mindspace Architects)',
        mahaRera: { phase1: 'P52100052298', phase2: 'PR1261012502532' },
        configurations: [
          { type: '2 BHK PLUS', carpetSqFt: '850-920', price: '₹1.45 Cr*', url: '/rohan-ekam-balewadi/2-bhk' },
          { type: '3 BHK', carpetSqFt: '1180-1450', price: '₹1.95 Cr*+', url: '/rohan-ekam-balewadi/3-bhk' },
          { type: '4 BHK Sky Suite', carpetSqFt: '1850-2200', price: '₹2.75 Cr*', url: '/rohan-ekam-balewadi/4-bhk' },
          { type: '4.5 BHK Sky Villa', carpetSqFt: '2033-2150', price: '₹3.55 Cr*+', url: '/rohan-ekam-balewadi/4-5-bhk' },
        ],
        whatsapp: '+91 7744009295',
      }),
    });

    mc.registerTool({
      name: 'calculate_balewadi_cost_and_emi',
      description:
        'Calculate Maharashtra PMC stamp duty (6% or 5% sole female buyer), ₹30,000 registration, 5% GST, and 80% LTV EMI at 8.50% for 20 years.',
      inputSchema: {
        type: 'object',
        properties: {
          basePriceInr: { type: 'number', description: 'Base agreement value in INR (e.g. 14500000)' },
          femaleCoOwner: { type: 'boolean', description: 'Apply 1% female buyer stamp duty rebate' },
        },
        required: ['basePriceInr'],
      },
      execute: async ({ basePriceInr, femaleCoOwner = false }) => {
        const base = Number(basePriceInr);
        if (!Number.isFinite(base) || base <= 0) {
          return { error: 'basePriceInr must be a positive number' };
        }
        const stampDuty = Math.round(base * (femaleCoOwner ? 0.05 : 0.06));
        const registration = 30000;
        const gst = Math.round(base * 0.05);
        const loan = Math.round(base * 0.8);
        const r = 0.085 / 12;
        const n = 240;
        const emi = Math.round((loan * r * Math.pow(1 + r, n)) / (Math.pow(1 + r, n) - 1));
        return {
          basePriceInr: base,
          stampDutyInr: stampDuty,
          registrationInr: registration,
          gstInr: gst,
          estimatedAllInInr: base + stampDuty + registration + gst,
          indicative80PctLoanEmiInr: emi,
        };
      },
    });
  } catch {
    // Gracefully ignore if browser WebMCP is restricted or already registered
  }
}
