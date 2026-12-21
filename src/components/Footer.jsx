import React, { useState, lazy, Suspense } from 'react';
import { OFFICIAL_PROJECT_DETAILS } from '../data/projectData';
import { ShieldCheck, ExternalLink, ArrowUp, Download } from 'lucide-react';
import RohanEkamLogo from './RohanEkamLogo';

const LegalModal = lazy(() => import('./LegalModal'));

export default function Footer() {
  const [legalModal, setLegalModal] = useState({ isOpen: false, tab: 'privacy' });

  const openLegal = (tab, e) => {
    if (e) e.preventDefault();
    setLegalModal({ isOpen: true, tab });
  };

  const scrollToTop = () => {
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  return (
    <footer className="bg-[#EFECE6] border-t border-stone-300 text-stone-700 text-xs relative overflow-hidden section-glass-ambient">
      <h2 className="sr-only">Rohan Ekam Balewadi Site Directory and MahaRERA Disclosures</h2>
      {/* Top Banner: Official MahaRERA Compliance */}
      <div className="bg-[#FAF8F5]/80 backdrop-blur-md border-b border-stone-200/80 py-6 relative z-10">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 flex flex-col md:flex-row items-center justify-between gap-4">
          <div className="flex items-center gap-3">
            <div className="w-10 h-10 rounded-xl glass-panel glass-prism border border-white/90 flex items-center justify-center text-emerald-700 shadow-xs">
              <ShieldCheck className="w-6 h-6" />
            </div>
            <div>
              <div className="font-semibold text-stone-900 text-sm">
                MahaRERA Registered Project • Pune Municipal Corporation (PMC) Limits
              </div>
              <div className="text-[11px] text-stone-700 font-mono font-medium">
                Phase 1: <strong className="text-stone-900">P52100052298</strong> | Phase 2: <strong className="text-stone-900">PR1261012502532</strong>
              </div>
            </div>
          </div>

          <div className="flex items-center gap-3">
            <a
              href={OFFICIAL_PROJECT_DETAILS.brochures[0].url}
              target="_blank"
              rel="noreferrer"
              className="flex items-center gap-1.5 px-3.5 py-2 rounded-xl bg-white hover:bg-stone-50 border border-stone-300 text-stone-800 text-xs font-semibold transition-colors shadow-xs"
            >
              <Download className="w-3.5 h-3.5 text-amber-700" />
              <span>Project Brochure</span>
            </a>
            <a
              href="https://maharera.mahaonline.gov.in"
              target="_blank"
              rel="noreferrer"
              className="flex items-center gap-1.5 px-3.5 py-2 rounded-xl bg-stone-900 hover:bg-stone-800 text-white text-xs font-medium transition-colors shadow-sm"
            >
              <span>Verify on MahaRERA</span>
              <ExternalLink className="w-3.5 h-3.5" />
            </a>
          </div>
        </div>
      </div>

      {/* Main Directory */}
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
          {/* Brand */}
          <div className="md:col-span-2 space-y-3">
            <div className="mb-2">
              <RohanEkamLogo variant="lockup" size="lg" />
            </div>
            <p className="text-xs text-stone-600 leading-relaxed max-w-2xl">
              <strong>Rohan Ekam</strong> is the flagship 13-acre riverfront residential development by <strong>Rohan Builders (India) Pvt. Ltd.</strong> (30+ years, CRISIL DA2+) along the Mula River behind Balewadi High Street, Pune 411045 (PMC limits), conceptualized by <strong>Ar. Sanjay Mohe</strong> (Mindspace Architects). Featuring India’s first Level 14 <em>Ground Floor in the Sky (Double Ground Delight)</em>, Rohan PLUS zero-wastage layouts, and 2, 3, 4 &amp; 4.5 BHK homes from ₹1.45 Cr*. Explore <a href="/rohan-ekam-balewadi/rohan-builders" className="text-emerald-900 font-semibold underline hover:text-stone-900">all Rohan Builders Pune projects</a> (Nidita, Harita, Viti, Saroha, Ananta, Abhilasha, Mithila, Leher, Garima &amp; Ishan).
            </p>
          </div>

          {/* Site Office */}
          <div className="space-y-2 text-xs">
            <h3 className="font-serif text-sm font-bold text-stone-900 uppercase tracking-wider">
              Site Experience Center
            </h3>
            <p className="text-stone-700 leading-relaxed">
              Rohan Ekam, Behind Balewadi High Street, On Mula Riverfront, Balewadi, Pune - 411045
            </p>
            <div>
              <a
                href="https://wa.me/917744009295?text=Hello%20Rohan%20Builders,%20I%20would%20like%20to%20enquire%20about%20Rohan%20Ekam%20Balewadi."
                target="_blank"
                rel="noreferrer"
                className="font-mono font-semibold text-emerald-800 hover:text-emerald-950 transition-colors inline-flex items-center min-h-[44px] py-1"
              >
                WhatsApp: +91 7744009295
              </a>
            </div>
            <div className="text-stone-700 font-medium">Mon – Sun: 9:30 AM – 7:00 PM</div>
          </div>
        </div>

        {/* Unified Search Engine Ecosystem Directory (All Canonical URLs) */}
        <div className="mt-10 pt-8 border-t border-stone-300/80">
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-8 text-xs">
            <div>
              <h4 className="font-serif font-bold text-stone-900 text-xs uppercase tracking-wider mb-2.5">
                Rohan Ekam Balewadi Hub
              </h4>
              <ul className="space-y-1.5 text-xs text-stone-700">
                <li><a href="/rohan-ekam-balewadi" className="inline-block py-1 hover:text-stone-900 font-semibold text-emerald-900">Rohan Ekam Balewadi Overview</a></li>
                <li><a href="/rohan-ekam-balewadi/baner-balewadi" className="inline-block py-1 hover:text-stone-900 font-semibold text-emerald-900">Baner Balewadi Residences</a></li>
                <li><a href="/rohan-ekam-balewadi/mula-riverfront" className="inline-block py-1 hover:text-stone-900 font-semibold text-emerald-900">Mula Riverfront Homes</a></li>
                <li><a href="/rohan-ekam-balewadi/baner-pashan-link-road" className="inline-block py-1 hover:text-stone-900 font-semibold text-emerald-900">Baner Pashan Link Road</a></li>
                <li><a href="/rohan-ekam-balewadi/baner-corridor" className="inline-block py-1 hover:text-stone-900 font-semibold text-emerald-900">Near Baner Corridor</a></li>
                <li><a href="/rohan-ekam-balewadi/hinjawadi-it-park" className="inline-block py-1 hover:text-stone-900 font-semibold text-emerald-900">Near Hinjawadi IT Park</a></li>
                <li><a href="/rohan-ekam-balewadi/mahalunge-corridor" className="inline-block py-1 hover:text-stone-900 font-semibold text-emerald-900">Near Mahalunge Corridor</a></li>
                <li><a href="/rohan-ekam-balewadi/pune-luxury" className="inline-block py-1 hover:text-stone-900 font-semibold text-emerald-900">Pune Luxury Real Estate</a></li>
                <li><a href="/rohan-ekam-balewadi/stadium-wakad-aundh" className="inline-block py-1 hover:text-stone-900 font-semibold text-emerald-900">Stadium, Wakad &amp; Aundh Access</a></li>
                <li><a href="/rohan-ekam-balewadi/vasant-nagar-pancard-club-road" className="inline-block py-1 hover:text-stone-900 font-semibold text-emerald-900">Balewadi vs Pancard Club Road</a></li>
                <li><a href="/rohan-ekam-balewadi/family-senior-friendly-living" className="inline-block py-1 hover:text-stone-900 font-semibold text-emerald-900">Family &amp; Senior-Friendly Living</a></li>
                <li><a href="/rohan-ekam-balewadi/ev-sustainability-green-building" className="inline-block py-1 hover:text-stone-900 font-semibold text-emerald-900">EV Readiness &amp; Green Building</a></li>
                <li><a href="/rohan-ekam-balewadi/phase-1-towers-maharera-p52100052298" className="inline-block py-1 hover:text-stone-900 font-semibold text-emerald-900">Phase 1 Towers (P52100052298)</a></li>
                <li><a href="/rohan-ekam-balewadi/phase-2-riverfront-towers" className="inline-block py-1 hover:text-stone-900 font-semibold text-emerald-900">Phase 2 Riverfront Towers</a></li>
                <li><a href="/rohan-ekam-balewadi/sky-club-level-14-amenities" className="inline-block py-1 hover:text-stone-900 font-semibold text-emerald-900">Level 14 Sky Club &amp; Bridges</a></li>
                <li><a href="/rohan-ekam-balewadi/mula-riverfront-promenade-boardwalk" className="inline-block py-1 hover:text-stone-900 font-semibold text-emerald-900">1.2 km Riverfront Promenade</a></li>
              </ul>
            </div>

            <div>
              <h4 className="font-serif font-bold text-stone-900 text-xs uppercase tracking-wider mb-2.5">
                Rohan Ekam Units &amp; Dossier
              </h4>
              <ul className="space-y-1.5 text-xs text-stone-700">
                <li><a href="/rohan-ekam-balewadi/2-bhk" className="inline-block py-1 hover:text-stone-900 font-medium">Rohan Ekam 2 BHK Price &amp; Plan</a></li>
                <li><a href="/rohan-ekam-balewadi/3-bhk" className="inline-block py-1 hover:text-stone-900 font-medium">Rohan Ekam 3 BHK Floor Plans</a></li>
                <li><a href="/rohan-ekam-balewadi/4-bhk" className="inline-block py-1 hover:text-stone-900 font-medium">Rohan Ekam 4 BHK Sky Suites</a></li>
                <li><a href="/rohan-ekam-balewadi/price-cost-sheet" className="inline-block py-1 hover:text-stone-900 font-medium">Rohan Ekam Price &amp; Cost Sheet</a></li>
                <li><a href="/rohan-ekam-balewadi/brochure-floor-plans" className="inline-block py-1 hover:text-stone-900 font-medium">Rohan Ekam Brochure PDF &amp; Plans</a></li>
                <li><a href="/rohan-ekam-balewadi/rera-possession" className="inline-block py-1 hover:text-stone-900 font-medium">Rohan Ekam RERA &amp; Possession Date</a></li>
                <li><a href="/rohan-ekam-balewadi/amenities" className="inline-block py-1 hover:text-stone-900 font-medium">Rohan Ekam Amenities &amp; Specs</a></li>
                <li><a href="/rohan-ekam-balewadi/reviews-comparison" className="inline-block py-1 hover:text-stone-900 font-medium">Rohan Ekam Comparison &amp; Reviews</a></li>
                <li><a href="/rohan-ekam-balewadi/sample-flat-videos" className="inline-block py-1 hover:text-stone-900 font-medium">Rohan Ekam Sample Flat &amp; Videos</a></li>
                <li><a href="/rohan-ekam-balewadi/location-map" className="inline-block py-1 hover:text-stone-900 font-medium">Rohan Ekam Balewadi Address &amp; Map</a></li>
                <li><a href="/rohan-ekam-balewadi/rohan-builders" className="inline-block py-1 hover:text-stone-900 font-semibold text-emerald-900">Rohan Builders Pune Projects</a></li>
                <li><a href="/rohan-ekam-balewadi/new-launch" className="inline-block py-1 hover:text-stone-900 font-medium">New Launch Balewadi Residences</a></li>
                <li><a href="/rohan-ekam-balewadi/home-loan-emi-calculator" className="inline-block py-1 hover:text-stone-900 font-medium">Home Loan, APF &amp; EMI Guide</a></li>
                <li><a href="/rohan-ekam-balewadi/rohan-ekam-2-bhk-plus-type-1" className="inline-block py-1 hover:text-stone-900 font-medium">2 BHK PLUS Type 1 Artifact</a></li>
                <li><a href="/rohan-ekam-balewadi/rohan-ekam-3-bhk-type-1-vs-type-2" className="inline-block py-1 hover:text-stone-900 font-medium">3 BHK Type 1 vs Type 2 Plans</a></li>
                <li><a href="/rohan-ekam-balewadi/rohan-ekam-penthouses-duplex-artifacts" className="inline-block py-1 hover:text-stone-900 font-medium">4 &amp; 4.5 BHK Penthouse Artifacts</a></li>
                <li><a href="/rohan-ekam-balewadi/rohan-ekam-parking-ev-security-systems" className="inline-block py-1 hover:text-stone-900 font-medium">Parking, EV &amp; 3-Tier Security</a></li>
              </ul>
            </div>

            <div>
              <h4 className="font-serif font-bold text-stone-900 text-xs uppercase tracking-wider mb-2.5">
                Rohan Ekam Research
              </h4>
              <ul className="space-y-1.5 text-xs text-stone-700">
                <li><a href="/rohan-ekam-balewadi/guides" className="inline-block py-1 hover:text-stone-900 font-semibold text-emerald-900">Balewadi Guides Index &rarr;</a></li>
                <li><a href="/rohan-ekam-balewadi/guides/top-luxury-projects" className="inline-block py-1 hover:text-stone-900">Top Luxury Projects Benchmark</a></li>
                <li><a href="/rohan-ekam-balewadi/guides/west-vs-east-pune" className="inline-block py-1 hover:text-stone-900">West vs East Pune Market Analysis</a></li>
                <li><a href="/rohan-ekam-balewadi/guides/stamp-duty-rera" className="inline-block py-1 hover:text-stone-900">Pune Stamp Duty &amp; MahaRERA Guide</a></li>
                <li><a href="/rohan-ekam-balewadi/guides/baner-vs-balewadi" className="inline-block py-1 hover:text-stone-900">Baner vs Balewadi Investment ROI</a></li>
                <li><a href="/rohan-ekam-balewadi/guides/luxury-market-trends" className="inline-block py-1 hover:text-stone-900">Pune Luxury Trends 2026-2027</a></li>
                <li><a href="/rohan-ekam-balewadi/guides/sky-villas-penthouses" className="inline-block py-1 hover:text-stone-900">Penthouses &amp; Sky Villas</a></li>
                <li><a href="/rohan-ekam-balewadi/guides/balewadi-corporate-tech-parks" className="inline-block py-1 hover:text-stone-900">Balewadi Corporate &amp; Tech Parks</a></li>
                <li><a href="/rohan-ekam-balewadi/guides/pmc-water-civic-infrastructure" className="inline-block py-1 hover:text-stone-900">PMC Water &amp; Civic Infrastructure</a></li>
                <li><a href="/rohan-ekam-balewadi/guides/balewadi-dining-retail-social-life" className="inline-block py-1 hover:text-stone-900">Balewadi Dining &amp; Social Life</a></li>
                <li><a href="/rohan-ekam-balewadi/guides/rohan-ekam-vs-kasturi-balmoral-supreme-estia" className="inline-block py-1 hover:text-stone-900">Rohan Ekam vs Kasturi &amp; Supreme</a></li>
                <li><a href="/rohan-ekam-balewadi/guides/rohan-ekam-all-in-cost-breakdown-2026" className="inline-block py-1 hover:text-stone-900">2026 All-In Cost &amp; Tax Breakdown</a></li>
                <li><a href="/rohan-ekam-balewadi/guides/balewadi-property-rates-price-trends-2026" className="inline-block py-1 hover:text-stone-900">Balewadi Property Rates 2021–2027</a></li>
                <li><a href="/rohan-ekam-balewadi/guides/mula-river-rejuvenation-riverfront-value" className="inline-block py-1 hover:text-stone-900">Mula Riverfront Rejuvenation ROI</a></li>
              </ul>
            </div>

            <div>
              <h4 className="font-serif font-bold text-stone-900 text-xs uppercase tracking-wider mb-2.5">
                Architecture &amp; NRI Guides
              </h4>
              <ul className="space-y-1.5 text-xs text-stone-700">
                <li><a href="/rohan-ekam-balewadi/guides/balewadi-luxury-hub" className="inline-block py-1 hover:text-stone-900">Why Balewadi is #1 Luxury Hub</a></li>
                <li><a href="/rohan-ekam-balewadi/guides/level-14-sky-ground" className="inline-block py-1 hover:text-stone-900">Ground Floor in the Sky Architecture</a></li>
                <li><a href="/rohan-ekam-balewadi/guides/rohan-plus-homes" className="inline-block py-1 hover:text-stone-900">Rohan PLUS Science (Air &amp; Light)</a></li>
                <li><a href="/rohan-ekam-balewadi/guides/nri-investment" className="inline-block py-1 hover:text-stone-900">NRI Investment Guide: Balewadi</a></li>
                <li><a href="/rohan-ekam-balewadi/guides/balewadi-high-street-metro" className="inline-block py-1 hover:text-stone-900">Metro Line 3 &amp; High Street Boom</a></li>
                <li><a href="/rohan-ekam-balewadi/guides/carpet-area-price" className="inline-block py-1 hover:text-stone-900">2, 3 &amp; 4 BHK Carpet &amp; Price Guide</a></li>
                <li><a href="/rohan-ekam-balewadi/guides/balewadi-stadium-sports-ecosystem" className="inline-block py-1 hover:text-stone-900">Balewadi Stadium Sports Ecosystem</a></li>
                <li><a href="/rohan-ekam-balewadi/guides/mivan-aluform-construction-quality" className="inline-block py-1 hover:text-stone-900">Mivan ALUFORM Engineering Guide</a></li>
                <li><a href="/rohan-ekam-balewadi/guides/vastu-sunlight-cross-ventilation" className="inline-block py-1 hover:text-stone-900">Vastu, Sunlight &amp; Ventilation</a></li>
                <li><a href="/rohan-ekam-balewadi/guides/pune-ring-road-metro-line-3-impact" className="inline-block py-1 hover:text-stone-900">Pune Ring Road &amp; Metro Line 3</a></li>
                <li><a href="/rohan-ekam-balewadi/guides/rohan-ekam-nri-tax-fema-checklist" className="inline-block py-1 hover:text-stone-900">NRI Legal, FEMA &amp; PoA Checklist</a></li>
                <li><a href="/rohan-ekam-balewadi/guides/rohan-builders-30-year-legacy-pune" className="inline-block py-1 hover:text-stone-900">Rohan Builders 30-Year Legacy</a></li>
                <li><a href="/rohan-ekam-balewadi/guides/balewadi-411045-rental-demand-corporate-tenants" className="inline-block py-1 hover:text-stone-900">Balewadi 411045 Corporate Rentals</a></li>
                <li>
                  <a
                    href="/rohan-ekam-balewadi/rera-possession"
                    onClick={(e) => {
                      const el = document.getElementById('documents');
                      if (el) {
                        e.preventDefault();
                        el.scrollIntoView({ behavior: 'smooth' });
                      }
                    }}
                    className="inline-block py-1 hover:text-stone-900 font-semibold text-emerald-900"
                  >
                    Partner RERA: A031262401295
                  </a>
                </li>
              </ul>
            </div>
          </div>
        </div>

        {/* Google Ads & MahaRERA Statutory Compliance & Channel Partner Disclosure */}
        <div className="mt-8 p-5 rounded-2xl glass-panel-glow glass-prism glass-gleam border border-white/90 text-[11px] leading-relaxed text-stone-700 space-y-2.5 shadow-sm">
          <div className="text-stone-900 font-bold text-xs uppercase tracking-wider">
            MahaRERA Statutory Compliance &amp; Channel Partner Disclosure
          </div>
          <p>
            <strong>Disclaimer:</strong> This website is an informational marketing showcase operated by an <strong>Authorised Channel Partner</strong> (MahaRERA Channel Partner Reg: <strong>A031262401295</strong>) for <strong>Rohan Ekam</strong>, developed by <strong>Rohan Builders (India) Pvt. Ltd.</strong> (Project MahaRERA Registration: Phase 1: <strong>P52100052298</strong> | Phase 2: <strong>PR1261012502532</strong>). Project details, sanction plans, and certificates are verifiable at <a href="https://maharera.mahaonline.gov.in" target="_blank" rel="noreferrer" className="text-emerald-800 underline font-semibold">maharera.mahaonline.gov.in</a>.
          </p>
          <p>
            All artistic impressions, 3D elevation renders, floor plan dimensions, and price quotes (e.g. Starting ₹1.45 Cr*) are conceptual and subject to change without notice. Government taxes (GST 5%), stamp duty (6% standard / 5% female), and registration charges (₹30,000 cap) are extra.
          </p>

          {/* Legal Compliance Quick Links */}
          <div className="pt-3 border-t border-stone-200/80 flex flex-wrap items-center gap-4 text-xs font-semibold text-stone-800">
            <a href="/privacy-policy" target="_blank" rel="noreferrer" className="hover:text-amber-800 underline py-2 px-1 min-h-[44px] inline-flex items-center">Privacy Policy</a>
            <a href="/terms" target="_blank" rel="noreferrer" className="hover:text-amber-800 underline py-2 px-1 min-h-[44px] inline-flex items-center">Terms of Use</a>
            <a href="/disclaimer" target="_blank" rel="noreferrer" className="hover:text-amber-800 underline py-2 px-1 min-h-[44px] inline-flex items-center">MahaRERA Disclaimer</a>
            <button type="button" onClick={(e) => openLegal('disclaimer', e)} aria-label="Open interactive compliance disclaimer modal" className="hover:text-amber-800 underline py-2 px-1 min-h-[44px] inline-flex items-center">Quick Disclosure</button>
            <button type="button" onClick={(e) => openLegal('privacy', e)} aria-label="Open data privacy opt-out guidance" className="hover:text-amber-800 underline text-stone-800 py-2 px-1 min-h-[44px] inline-flex items-center">Data Privacy Opt-Out</button>
          </div>
        </div>

        {/* Copyright & Project RERA */}
        <div className="mt-6 pt-5 border-t border-stone-200 flex flex-col sm:flex-row items-center justify-between gap-3 text-xs">
          <div className="text-stone-600 text-[11px]">
            © {new Date().getFullYear()} <strong>Rohan Ekam</strong>. All Rights Reserved. • Project MahaRERA: <strong>P52100052298</strong> &amp; <strong>PR1261012502532</strong>
          </div>
          <button
            onClick={scrollToTop}
            aria-label="Scroll back to top of page"
            className="flex items-center gap-1.5 text-xs text-stone-800 hover:text-stone-950 font-medium transition-colors px-3 py-2.5 rounded-xl border border-stone-200/80 bg-white/60 hover:bg-white min-h-[44px]"
          >
            <span>Back to Top</span>
            <ArrowUp className="w-3.5 h-3.5" />
          </button>
        </div>
      </div>

      {legalModal.isOpen && (
        <Suspense fallback={null}>
          <LegalModal
            isOpen={legalModal.isOpen}
            onClose={() => setLegalModal({ ...legalModal, isOpen: false })}
            initialTab={legalModal.tab}
          />
        </Suspense>
      )}
    </footer>
  );
}
