import React, { useState } from 'react';
import { OFFICIAL_LOCATION } from '../data/projectData';
import { 
  Compass, MapPin, Navigation, Clock, GraduationCap, 
  School, Building2, Cross, ShoppingBag, ExternalLink, Sparkles, Map 
} from 'lucide-react';

export default function LocationCompass() {
  const [activeCategory, setActiveCategory] = useState('schools');
  const [viewMode, setViewMode] = useState('map'); // 'map' or 'radar'
  const [mapActivated, setMapActivated] = useState(false);

  const categories = [
    { key: 'schools', label: 'Schools', icon: GraduationCap },
    { key: 'colleges', label: 'Colleges & Universities', icon: School },
    { key: 'hospitals', label: 'Healthcare & Hospitals', icon: Cross },
    { key: 'malls', label: 'Shopping & High Street', icon: ShoppingBag },
  ];

  const currentList = OFFICIAL_LOCATION[activeCategory] || OFFICIAL_LOCATION.schools;

  return (
    <section id="location" className="py-20 relative overflow-hidden bg-[#F5F2EB] border-t border-b border-stone-300/80 section-glass-ambient">

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10" data-glass-reveal="visible">
        {/* Section Header */}
        <div className="flex flex-col md:flex-row md:items-end justify-between mb-10 gap-6">
          <div className="max-w-2xl">
            <div className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full glass-panel glass-prism text-stone-700 text-xs font-mono uppercase tracking-widest mb-3 shadow-xs glass-shimmer">
              <Compass className="w-3.5 h-3.5 text-amber-700 animate-spin [animation-duration:15s]" />
              <span>Google Maps &amp; Prime Location Highlights</span>
            </div>
            <h2 className="font-serif text-3xl sm:text-5xl font-normal text-stone-900 tracking-tight">
              The <span className="italic font-serif font-medium text-amber-800">Balewadi Network</span>
            </h2>
            <p className="text-stone-600 text-sm sm:text-base mt-2">
              Strategically located in Balewadi behind Balewadi High Street on the Mula riverfront, seamlessly connected to Mumbai-Pune Expressway, Hinjawadi Tech Park, Baner, and Aundh.
            </p>
          </div>

          {/* View Toggle & Category Tabs */}
          <div className="flex flex-col sm:flex-row items-start sm:items-center gap-3">
            <div className="flex glass-panel p-1 rounded-2xl border border-white/90 shadow-xs">
              <button
                onClick={() => setViewMode('map')}
                aria-label="Switch to Google Map view"
                className={`px-3.5 py-2.5 rounded-xl text-xs font-semibold flex items-center gap-1.5 transition-all min-h-[44px] ${
                  viewMode === 'map' ? 'bg-stone-900 text-white shadow-xs' : 'text-stone-700 hover:text-stone-950'
                }`}
              >
                <Map className="w-3.5 h-3.5 text-emerald-400" />
                <span>Google Map</span>
              </button>
              <button
                onClick={() => setViewMode('radar')}
                aria-label="Switch to Radar view"
                className={`px-3.5 py-2.5 rounded-xl text-xs font-semibold flex items-center gap-1.5 transition-all min-h-[44px] ${
                  viewMode === 'radar' ? 'bg-stone-900 text-white shadow-xs' : 'text-stone-700 hover:text-stone-950'
                }`}
              >
                <Compass className="w-3.5 h-3.5 text-amber-400" />
                <span>Radar View</span>
              </button>
            </div>

            <div className="flex flex-wrap glass-panel p-1.5 rounded-2xl border border-white/90 gap-1.5 shadow-sm">
              {categories.map((cat) => (
                  <button
                    key={cat.key}
                    onClick={() => setActiveCategory(cat.key)}
                    aria-label={`Filter landmarks by category: ${cat.label}`}
                    className={`px-3.5 py-2.5 rounded-xl text-xs font-semibold transition-all duration-300 min-h-[44px] ${
                      activeCategory === cat.key
                        ? 'bg-stone-900 text-white shadow-md shadow-stone-900/10'
                        : 'text-stone-700 hover:text-stone-950 hover:bg-white/70'
                    }`}
                  >
                    {cat.label}
                  </button>
              ))}
            </div>
          </div>
        </div>

        {/* Location Display Workspace */}
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
          {/* Left Column: Interactive Map or Radar Canvas */}
          <div className="lg:col-span-6">
            <div className="glass-panel-glow glass-prism glass-gleam rounded-3xl p-4 sm:p-6 border border-white/90 relative overflow-hidden min-h-[440px] flex flex-col justify-between shadow-xl shadow-stone-900/5 glass-card-hover">
              {viewMode === 'map' ? (
                <div className="flex-1 flex flex-col">
                  <div className="relative w-full h-[320px] rounded-2xl overflow-hidden border border-stone-200/80 shadow-inner mb-4 bg-[#E9E4D8] flex flex-col items-center justify-center p-6 text-center">
                    {mapActivated ? (
                      <iframe
                        title="Rohan Ekam Balewadi Google Map"
                        src="https://maps.google.com/maps?q=18.5772,73.7661+(Rohan+Ekam+Balewadi)&t=&z=15&ie=UTF8&iwloc=B&output=embed"
                        width="100%"
                        height="100%"
                        style={{ border: 0 }}
                        allowFullScreen=""
                        loading="lazy"
                        referrerPolicy="no-referrer-when-downgrade"
                        className="w-full h-full"
                      />
                    ) : (
                      <div className="relative z-10 flex flex-col items-center max-w-sm">
                        <div className="w-12 h-12 rounded-2xl bg-stone-900 text-white flex items-center justify-center mb-3 shadow-lg">
                          <MapPin className="w-6 h-6 text-emerald-400" />
                        </div>
                        <h3 className="font-serif text-lg font-bold text-stone-900 mb-1">
                          Rohan Ekam • Balewadi Riverfront
                        </h3>
                        <p className="text-xs text-stone-700 mb-4 leading-relaxed">
                          Behind Balewadi High Street along the Mula River • 4 mins to Metro Line 3 Station • 12 mins to Hinjawadi IT Park
                        </p>
                        <button
                          type="button"
                          onClick={() => setMapActivated(true)}
                          aria-label="Load interactive Google Map for Rohan Ekam Balewadi"
                          className="px-5 py-3 rounded-xl bg-stone-900 hover:bg-stone-800 text-white text-xs font-bold uppercase tracking-wider shadow-md transition-all min-h-[44px] inline-flex items-center gap-2 cursor-pointer"
                        >
                          <Map className="w-4 h-4 text-emerald-400" />
                          <span>Load Interactive Google Map</span>
                        </button>
                      </div>
                    )}
                  </div>
                  <div className="flex flex-wrap items-center justify-between gap-2 pt-2 text-xs">
                    <a
                      href="https://maps.google.com/?q=18.5772,73.7661"
                      target="_blank"
                      rel="noreferrer"
                      className="inline-flex items-center gap-1.5 px-3.5 py-2.5 min-h-[44px] rounded-xl bg-stone-900 text-white font-semibold hover:bg-stone-800 transition-colors shadow-xs"
                    >
                      <Navigation className="w-3.5 h-3.5 text-emerald-400" />
                      <span>Directions in Google Maps</span>
                      <ExternalLink className="w-3 h-3 opacity-70" />
                    </a>
                    <span className="text-xs font-mono text-stone-700 font-semibold">
                      GPS: 18.5772° N, 73.7661° E
                    </span>
                  </div>
                </div>
              ) : (
                <div className="flex-1 flex flex-col justify-between">
                  <div className="relative aspect-square max-h-[300px] w-full mx-auto my-auto flex items-center justify-center">
                    {/* Sonar Rings */}
                    <div className="absolute inset-0 rounded-full border border-stone-200/80" />
                    <div className="absolute inset-10 rounded-full border border-stone-300/60" />
                    <div className="absolute inset-20 rounded-full border border-stone-300/80" />
                    <div className="absolute inset-28 rounded-full border border-amber-800/20" />
                    <div className="absolute w-24 h-24 rounded-full bg-amber-600/15 radar-ring pointer-events-none" />

                    {/* Center Epicenter */}
                    <div className="relative z-20 flex flex-col items-center">
                      <div className="w-16 h-16 rounded-3xl bg-stone-900 p-[2px] shadow-2xl ring-4 ring-amber-400/20">
                        <div className="w-full h-full bg-[#FAF8F5] rounded-3xl flex items-center justify-center">
                          <span className="font-serif font-black text-xl text-stone-900">EKAM</span>
                        </div>
                      </div>
                      <span className="mt-2 text-[10px] font-mono font-bold text-stone-900 glass-panel glass-prism px-3 py-1 rounded-full border border-white shadow-xs">
                        MULA RIVERFRONT
                      </span>
                    </div>
                  </div>

                  <div className="pt-4 border-t border-stone-200/80 flex items-center justify-between text-xs text-stone-600">
                    <span className="flex items-center gap-1.5">
                      <span className="w-2 h-2 rounded-full bg-emerald-600 animate-pulse"></span>
                      <span>Balewadi High Street: <strong>3 mins drive</strong></span>
                    </span>
                    <span className="text-amber-800 font-mono font-bold">PMC Limits</span>
                  </div>
                </div>
              )}
            </div>
          </div>

          {/* Right Column: Scraped Destination Directory */}
          <div className="lg:col-span-6 space-y-4">
            <div className="glass-panel-glow glass-prism glass-gleam glass-card-hover p-6 sm:p-7 rounded-3xl border border-white/90 shadow-xl shadow-stone-900/5">
              <div className="flex items-center justify-between pb-3 border-b border-stone-200/80 mb-3">
                <span className="text-xs font-mono uppercase tracking-wider text-stone-700 font-semibold">
                  {categories.find(c => c.key === activeCategory)?.label}
                </span>
                <span className="text-xs text-amber-800 font-mono font-semibold">Proximity from Rohan Ekam</span>
              </div>

              <ul key={activeCategory} className="space-y-2.5 glass-tab-enter">
                {currentList.map((item, idx) => (
                  <li
                    key={idx}
                    className="p-3.5 rounded-2xl glass-panel glass-prism glass-card-hover border border-white/90 flex items-center justify-between gap-3 shadow-xs text-xs sm:text-sm font-semibold text-stone-900"
                  >
                    <span>{item.name}</span>
                    <span className="text-xs font-mono font-bold text-amber-800 whitespace-nowrap">{item.time}</span>
                  </li>
                ))}
              </ul>

              {/* Transit Highway & Metro Connectivity Strip */}
              <div className="mt-5 p-3.5 rounded-2xl bg-amber-900/5 border border-amber-900/10 text-xs text-stone-700">
                <strong className="text-stone-900 block mb-1">Key Arterial &amp; Transit Milestones</strong>
                <p className="text-[11px] text-stone-700 leading-relaxed">
                  Mumbai-Pune Expressway: <strong>5 Mins</strong> • Pune Metro Line 3: <strong>4 Mins</strong> • Hinjawadi IT Park Phase 1: <strong>12 Mins</strong> • Baner Main Road: <strong>7 Mins</strong>
                </p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
