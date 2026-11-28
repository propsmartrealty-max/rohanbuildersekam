import React, { useState, useEffect } from 'react';
import { Menu, X, Sparkles, ArrowUpRight } from 'lucide-react';
import RohanEkamLogo from './RohanEkamLogo';

const NAV_LINKS = [
  { name: 'Sky Deck', href: '/rohan-ekam-balewadi/guides/level-14-sky-ground', sectionId: 'skyGround' },
  { name: 'Vision', href: '/rohan-ekam-balewadi', sectionId: 'architectNote' },
  { name: 'PLUS', href: '/rohan-ekam-balewadi/guides/rohan-plus-homes', sectionId: 'plusPhilosophy' },
  { name: 'Plans', href: '/rohan-ekam-balewadi/brochure-floor-plans', sectionId: 'floorPlan' },
  { name: 'Amenities', href: '/rohan-ekam-balewadi/amenities', sectionId: 'amenities' },
  { name: 'Location', href: '/rohan-ekam-balewadi/location-map', sectionId: 'location' },
  { name: 'Gallery', href: '/rohan-ekam-balewadi/sample-flat-videos', sectionId: 'gallery' },
  { name: 'Cost', href: '/rohan-ekam-balewadi/price-cost-sheet', sectionId: 'financialSuite' },
  { name: 'Guides', href: '/rohan-ekam-balewadi/guides', sectionId: null },
];

export default function Navbar({ onOpenVipModal }) {
  const [isScrolled, setIsScrolled] = useState(false);
  const [scrollProgress, setScrollProgress] = useState(0);
  const [activeSection, setActiveSection] = useState('skyGround');
  const [isMobileMenuOpen, setIsMobileMenuOpen] = useState(false);

  const handleSectionNavigation = (e, sectionId) => {
    setIsMobileMenuOpen(false);
    if (!sectionId) return;
    const el = document.getElementById(sectionId);
    if (el) {
      e.preventDefault();
      el.scrollIntoView({ behavior: 'smooth' });
      setActiveSection(sectionId);
    }
  };

  useEffect(() => {
    const sectionIds = NAV_LINKS.map((l) => l.sectionId).filter(Boolean);

    const handleScroll = () => {
      const y = window.scrollY;
      setIsScrolled(y > 24);
      const docHeight = document.documentElement.scrollHeight - window.innerHeight;
      setScrollProgress(docHeight > 0 ? Math.min(100, Math.max(0, (y / docHeight) * 100)) : 0);

      let currentActiveId = sectionIds[0];
      let closestTop = -Infinity;
      for (const id of sectionIds) {
        const el = document.getElementById(id);
        if (!el) continue;
        const top = el.getBoundingClientRect().top;
        if (top <= 160 && top > closestTop) {
          closestTop = top;
          currentActiveId = id;
        }
      }
      setActiveSection(currentActiveId);
    };

    handleScroll();
    window.addEventListener('scroll', handleScroll, { passive: true });
    return () => window.removeEventListener('scroll', handleScroll);
  }, []);

  return (
    <header className="fixed top-0 left-0 right-0 z-50 transition-all duration-300 py-2.5 sm:py-3.5 px-3 sm:px-6 pointer-events-none">
      {/* Outer Floating Architectural Pill with Subtle Aurora Hairline & Scroll Telemetry */}
      <div
        className={`pointer-events-auto relative max-w-[1320px] mx-auto rounded-full p-[1px] transition-all duration-500 ${
          isScrolled
            ? 'bg-gradient-to-r from-amber-700/35 via-stone-300/80 to-emerald-700/35 shadow-[0_18px_48px_-12px_rgba(28,25,23,0.22)] scale-[0.99]'
            : 'bg-gradient-to-r from-white/95 via-amber-200/70 to-white/95 shadow-[0_14px_38px_-10px_rgba(28,25,23,0.12)]'
        }`}
      >
        <div
          className={`relative overflow-hidden rounded-full px-2.5 sm:px-4 lg:px-5 py-1.5 flex flex-nowrap items-center justify-between gap-1.5 sm:gap-2 lg:gap-3 backdrop-blur-2xl transition-colors duration-300 ${
            isScrolled ? 'bg-[#FAF8F5]/90' : 'bg-white/85'
          }`}
        >
          {/* Brand Monogram & Lockup */}
          <a
            href="/"
            aria-label="Rohan Ekam Balewadi Home"
            className="flex items-center shrink-0 group transition-transform active:scale-95 min-h-[44px] pr-0.5 sm:pr-1"
          >
            <RohanEkamLogo variant="lockup" />
          </a>

          {/* Single-Line Segmented Orbital Navigation Track */}
          <nav
            aria-label="Primary navigation"
            className="hidden lg:flex flex-nowrap items-center gap-0.5 xl:gap-1 p-1 rounded-full bg-stone-900/[0.045] border border-stone-300/60 shadow-inner whitespace-nowrap"
          >
            {NAV_LINKS.map((link) => {
              const isActive = link.sectionId && activeSection === link.sectionId;
              return (
                <a
                  key={link.name}
                  href={link.href}
                  onClick={(e) => handleSectionNavigation(e, link.sectionId)}
                  className={`shrink-0 whitespace-nowrap rounded-full px-2 xl:px-3 text-[10.5px] xl:text-[11px] font-semibold uppercase tracking-[0.04em] xl:tracking-wider transition-all duration-300 min-h-[44px] inline-flex items-center ${
                    isActive
                      ? 'bg-stone-900 text-amber-300 shadow-sm'
                      : 'text-stone-800 hover:text-stone-950 hover:bg-white/90'
                  }`}
                >
                  {link.name}
                </a>
              );
            })}
          </nav>

          {/* Right Action Capsule */}
          <div className="flex flex-nowrap items-center gap-1.5 sm:gap-2 shrink-0 whitespace-nowrap">
            {/* Compact RERA + Starting Price Telemetry Chip */}
            <a
              href="/rohan-ekam-balewadi/rera-possession"
              onClick={(e) => handleSectionNavigation(e, 'documents')}
              aria-label="Verify MahaRERA registration P52100052298"
              className="hidden 2xl:inline-flex items-center gap-1.5 text-[11px] font-mono font-semibold text-emerald-950 bg-emerald-950/[0.05] hover:bg-emerald-950/[0.1] border border-emerald-700/20 px-3 rounded-full min-h-[44px] whitespace-nowrap transition-colors"
            >
              <span className="w-1.5 h-1.5 rounded-full bg-emerald-600 animate-pulse" />
              <span>RERA • ₹1.45 Cr*</span>
            </a>

            {/* Primary CTA Magnetic Pill */}
            <button
              onClick={onOpenVipModal}
              aria-label="Book VIP Site Tour"
              className="relative group overflow-hidden px-3 sm:px-4 xl:px-5 rounded-full text-[10.5px] sm:text-[11px] font-bold uppercase tracking-wider text-white bg-gradient-to-r from-stone-900 via-stone-800 to-stone-900 hover:from-stone-800 hover:to-stone-950 transition-all duration-300 shadow-md shadow-stone-900/15 active:scale-95 glass-shimmer min-h-[44px] inline-flex items-center justify-center whitespace-nowrap shrink-0 border border-amber-400/25"
            >
              <span className="relative z-10 flex items-center gap-1.5">
                <Sparkles className="w-3.5 h-3.5 text-amber-400 shrink-0" />
                <span>VIP Tour</span>
                <ArrowUpRight className="hidden sm:inline-block w-3.5 h-3.5 text-amber-300 transition-transform duration-300 group-hover:translate-x-0.5 group-hover:-translate-y-0.5" />
              </span>
            </button>

            {/* Mobile Drawer Trigger */}
            <button
              onClick={() => setIsMobileMenuOpen(!isMobileMenuOpen)}
              className="lg:hidden min-w-[44px] min-h-[44px] flex items-center justify-center p-2 rounded-full text-stone-900 bg-stone-900/[0.05] hover:bg-stone-900/[0.1] transition-colors shrink-0"
              aria-label="Toggle navigation menu"
              aria-expanded={isMobileMenuOpen}
            >
              {isMobileMenuOpen ? <X className="w-5 h-5" /> : <Menu className="w-5 h-5" />}
            </button>
          </div>

          {/* Razor-Thin Reading Progress Halo along Pill Base */}
          <div
            aria-hidden="true"
            data-testid="navbar-scroll-progress"
            className="absolute bottom-[1px] left-7 right-7 h-[2.5px] z-20 bg-stone-300/40 rounded-full overflow-hidden pointer-events-none"
          >
            <div
              className="h-full bg-gradient-to-r from-amber-600 via-rose-500 to-emerald-600 transition-[width] duration-150 ease-out"
              style={{ width: `${scrollProgress}%` }}
            />
          </div>
        </div>
      </div>

      {/* Mobile Drawer in Frosted Pill Grid */}
      {isMobileMenuOpen && (
        <div className="pointer-events-auto lg:hidden mt-2.5 max-w-[1320px] mx-auto rounded-3xl glass-panel-glow border border-white/95 p-5 space-y-4 shadow-2xl backdrop-blur-3xl">
          <div className="flex items-center justify-between pb-3 border-b border-stone-200/80">
            <span className="inline-flex items-center gap-1.5 text-[11px] font-mono text-emerald-950 font-bold">
              <span className="w-1.5 h-1.5 rounded-full bg-emerald-600 animate-pulse" />
              <span>MahaRERA: P52100052298</span>
            </span>
            <span className="text-[11px] font-semibold text-amber-900 uppercase tracking-wider">From ₹1.45 Cr*</span>
          </div>

          <div className="grid grid-cols-2 gap-2">
            {NAV_LINKS.map((link, idx) => (
              <a
                key={link.name}
                href={link.href}
                onClick={(e) => handleSectionNavigation(e, link.sectionId)}
                className={`text-xs font-semibold uppercase tracking-wider text-stone-800 hover:text-stone-950 px-3.5 py-2.5 min-h-[44px] flex items-center justify-between rounded-2xl bg-white/80 hover:bg-white border border-stone-200/70 transition-colors whitespace-nowrap ${
                  NAV_LINKS.length % 2 === 1 && idx === NAV_LINKS.length - 1 ? 'col-span-2' : ''
                }`}
              >
                <span>{link.name}</span>
                <ArrowUpRight className="w-3.5 h-3.5 text-amber-800 shrink-0" />
              </a>
            ))}
          </div>

          <button
            onClick={() => {
              setIsMobileMenuOpen(false);
              onOpenVipModal();
            }}
            aria-label="Schedule Private VIP Tour"
            className="w-full py-3.5 min-h-[44px] rounded-full bg-stone-900 hover:bg-stone-800 text-white font-bold text-xs uppercase tracking-wider shadow-md flex items-center justify-center gap-2"
          >
            <Sparkles className="w-4 h-4 text-amber-400" />
            <span>Schedule Private VIP Tour</span>
          </button>
        </div>
      )}
    </header>
  );
}
