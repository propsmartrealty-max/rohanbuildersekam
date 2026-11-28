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
              <RohanEkamLogo variant="lockup" />
            </div>
            <p className="text-xs text-stone-600 leading-relaxed max-w-2xl">
              <strong>Rohan Ekam</strong> is the flagship 13-acre riverfront residential development by <strong>Rohan Builders (India) Pvt. Ltd.</strong> (30+ years, CRISIL DA2+) along the Mula River behind Balewadi High Street, Pune 411045 (PMC limits), conceptualized by <strong>Ar. Sanjay Mohe</strong> (Mindspace Architects). Featuring India’s first Level 14 <em>Ground Floor in the Sky (Double Ground Delight)</em>, Rohan PLUS zero-wastage layouts, and 2, 3, 4 &amp; 4.5 BHK homes from ₹1.45 Cr*. Explore <a href="/rohan-builders-pune-projects" className="text-emerald-900 font-semibold underline hover:text-stone-900">all Rohan Builders Pune projects</a> (Nidita, Harita, Viti, Saroha, Ananta, Abhilasha, Mithila, Leher, Garima &amp; Ishan).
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
                href="https://wa.me/91774409295?text=Hello%20Rohan%20Builders,%20I%20would%20like%20to%20enquire%20about%20Rohan%20Ekam%20Balewadi."
                target="_blank"
                rel="noreferrer"
                className="font-mono font-semibold text-emerald-800 hover:text-emerald-950 transition-colors inline-flex items-center min-h-[44px] py-1"
              >
                WhatsApp: +91 774409295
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
                Micro-Market Clusters
              </h4>
              <ul className="space-y-1.5 text-xs text-stone-700">
                <li><a href="/luxury-flats-in-baner-balewadi" className="inline-block py-1 hover:text-stone-900 font-semibold text-emerald-900">Luxury Flats in Baner Balewadi</a></li>
                <li><a href="/riverfront-flats-in-pune" className="inline-block py-1 hover:text-stone-900 font-semibold text-emerald-900">Riverfront Flats in Pune</a></li>
                <li><a href="/flats-in-baner-pashan-link-road" className="inline-block py-1 hover:text-stone-900 font-semibold text-emerald-900">Flats in Baner Pashan Link Road</a></li>
                <li><a href="/flats-in-baner" className="inline-block py-1 hover:text-stone-900 font-semibold text-emerald-900">Flats in Baner Pune</a></li>
                <li><a href="/flats-in-balewadi" className="inline-block py-1 hover:text-stone-900 font-semibold text-emerald-900">Flats in Balewadi</a></li>
                <li><a href="/flats-near-hinjawadi-it-park" className="inline-block py-1 hover:text-stone-900 font-semibold text-emerald-900">Flats Near Hinjawadi IT Park</a></li>
                <li><a href="/flats-in-mahalunge-pune" className="inline-block py-1 hover:text-stone-900 font-semibold text-emerald-900">Flats in Mahalunge Pune</a></li>
                <li><a href="/pune-luxury-real-estate" className="inline-block py-1 hover:text-stone-900 font-semibold text-emerald-900">Pune Luxury Real Estate</a></li>
                <li><a href="/flats-near-balewadi-stadium-wakad-aundh" className="inline-block py-1 hover:text-stone-900 font-semibold text-emerald-900">Flats Near Stadium, Wakad &amp; Aundh</a></li>
              </ul>
            </div>

            <div>
              <h4 className="font-serif font-bold text-stone-900 text-xs uppercase tracking-wider mb-2.5">
                Rohan Ekam Units &amp; Dossier
              </h4>
              <ul className="space-y-1.5 text-xs text-stone-700">
                <li><a href="/2-bhk-flats-in-balewadi" className="inline-block py-1 hover:text-stone-900 font-medium">Rohan Ekam 2 BHK Price &amp; Plan</a></li>
                <li><a href="/3-bhk-flats-in-balewadi" className="inline-block py-1 hover:text-stone-900 font-medium">Rohan Ekam 3 BHK Floor Plans</a></li>
                <li><a href="/4-bhk-flats-in-balewadi" className="inline-block py-1 hover:text-stone-900 font-medium">Rohan Ekam 4 BHK Sky Suites</a></li>
                <li><a href="/price-and-cost-sheet" className="inline-block py-1 hover:text-stone-900 font-medium">Rohan Ekam Price &amp; Cost Sheet</a></li>
                <li><a href="/rohan-ekam-brochure-floor-plans" className="inline-block py-1 hover:text-stone-900 font-medium">Rohan Ekam Brochure PDF &amp; Plans</a></li>
                <li><a href="/rohan-ekam-possession-reviews-rera" className="inline-block py-1 hover:text-stone-900 font-medium">Rohan Ekam RERA &amp; Possession Date</a></li>
                <li><a href="/rohan-ekam-amenities-specifications" className="inline-block py-1 hover:text-stone-900 font-medium">Rohan Ekam Amenities &amp; Specs</a></li>
                <li><a href="/rohan-ekam-comparison-pros-cons" className="inline-block py-1 hover:text-stone-900 font-medium">Rohan Ekam Comparison &amp; Reviews</a></li>
                <li><a href="/rohan-ekam-videos-sample-flat-updates" className="inline-block py-1 hover:text-stone-900 font-medium">Rohan Ekam Sample Flat &amp; Videos</a></li>
                <li><a href="/location-balewadi-high-street" className="inline-block py-1 hover:text-stone-900 font-medium">Rohan Ekam Balewadi Address &amp; Map</a></li>
                <li><a href="/rohan-builders-pune-projects" className="inline-block py-1 hover:text-stone-900 font-semibold text-emerald-900">Rohan Builders Pune Projects</a></li>
                <li><a href="/new-launch-projects-in-balewadi-baner" className="inline-block py-1 hover:text-stone-900 font-medium">New Launch Projects Balewadi-Baner</a></li>
              </ul>
            </div>

            <div>
              <h4 className="font-serif font-bold text-stone-900 text-xs uppercase tracking-wider mb-2.5">
                Real Estate Research
              </h4>
              <ul className="space-y-1.5 text-xs text-stone-700">
                <li><a href="/blog" className="inline-block py-1 hover:text-stone-900 font-semibold text-emerald-900">Knowledge Hub Index &rarr;</a></li>
                <li><a href="/blog/top-luxury-projects-baner-balewadi" className="inline-block py-1 hover:text-stone-900">Top Luxury Projects Benchmark</a></li>
                <li><a href="/blog/pune-real-estate-west-vs-east-market-analysis" className="inline-block py-1 hover:text-stone-900">West vs East Pune Market Analysis</a></li>
                <li><a href="/blog/pune-real-estate-stamp-duty-taxes-rera-guide" className="inline-block py-1 hover:text-stone-900">Pune Stamp Duty &amp; MahaRERA Guide</a></li>
                <li><a href="/blog/baner-vs-balewadi-real-estate-investment-comparison" className="inline-block py-1 hover:text-stone-900">Baner vs Balewadi Investment ROI</a></li>
                <li><a href="/blog/pune-luxury-real-estate-market-trends-2026-2027" className="inline-block py-1 hover:text-stone-900">Pune Luxury Trends 2026-2027</a></li>
                <li><a href="/blog/luxury-penthouses-sky-villas-baner-balewadi" className="inline-block py-1 hover:text-stone-900">Penthouses &amp; Sky Villas</a></li>
              </ul>
            </div>

            <div>
              <h4 className="font-serif font-bold text-stone-900 text-xs uppercase tracking-wider mb-2.5">
                Architecture &amp; NRI Guides
              </h4>
              <ul className="space-y-1.5 text-xs text-stone-700">
                <li><a href="/blog/why-balewadi-is-pune-top-luxury-real-estate-hub" className="inline-block py-1 hover:text-stone-900">Why Balewadi is #1 Luxury Hub</a></li>
                <li><a href="/blog/ground-floor-in-the-sky-architectural-monograph" className="inline-block py-1 hover:text-stone-900">Ground Floor in the Sky Architecture</a></li>
                <li><a href="/blog/rohan-plus-homes-design-science-cross-ventilation" className="inline-block py-1 hover:text-stone-900">Rohan PLUS Science (Air &amp; Light)</a></li>
                <li><a href="/blog/nri-real-estate-investment-guide-pune-balewadi" className="inline-block py-1 hover:text-stone-900">NRI Investment Guide: West Pune</a></li>
                <li><a href="/blog/balewadi-high-street-metro-line-3-connectivity-boom" className="inline-block py-1 hover:text-stone-900">Metro Line 3 &amp; High Street Boom</a></li>
                <li><a href="/blog/2-bhk-3-bhk-4-bhk-carpet-area-price-comparison-balewadi" className="inline-block py-1 hover:text-stone-900">2, 3 &amp; 4 BHK Carpet &amp; Price Guide</a></li>
                <li><a href="#documents" className="inline-block py-1 hover:text-stone-900 font-semibold text-emerald-900">Partner RERA: A031262401295</a></li>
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
            <strong>Disclaimer:</strong> This website is an informational marketing showcase operated by <strong>Propsmart Realty</strong> (MahaRERA Channel Partner Reg: <strong>A031262401295</strong>), an authorized real estate channel partner for <strong>Rohan Ekam</strong>, developed by <strong>Rohan Builders (India) Pvt. Ltd.</strong> (Project MahaRERA Registration: Phase 1: <strong>P52100052298</strong> | Phase 2: <strong>PR1261012502532</strong>). Project details, sanction plans, and certificates are verifiable at <a href="https://maharera.mahaonline.gov.in" target="_blank" rel="noreferrer" className="text-emerald-800 underline font-semibold">maharera.mahaonline.gov.in</a>.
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
            <a href="mailto:propsmartrealty@gmail.com?subject=Data%20Opt-Out%20Request" className="hover:text-amber-800 underline text-stone-800 py-2 px-1 min-h-[44px] inline-flex items-center">Data Privacy Opt-Out</a>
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
