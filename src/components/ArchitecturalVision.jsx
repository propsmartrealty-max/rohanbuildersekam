import React, { useState } from 'react';
import { Compass, Quote, Ruler, Maximize2, X, ExternalLink, Sparkles } from 'lucide-react';
import { OFFICIAL_PROJECT_DETAILS } from '../data/projectData';
import { getImageSrcSet } from '../utils/responsiveImage';

export default function ArchitecturalVision() {
  const [isMasterPlanOpen, setIsMasterPlanOpen] = useState(false);

  return (
    <section id="vision" className="py-20 bg-[#F5F2EB] border-t border-b border-stone-300/80 section-glass-ambient">

      <div className="absolute inset-0 arch-grid-pattern opacity-30 pointer-events-none" />

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10" data-glass-reveal="visible">
        {/* Section Header */}
        <div className="text-center max-w-3xl mx-auto mb-12">
          <div className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full glass-panel glass-prism text-stone-700 text-xs font-mono tracking-widest uppercase mb-3 shadow-xs glass-shimmer glass-gleam">
            <Compass className="w-3.5 h-3.5 text-amber-700 animate-spin [animation-duration:12s]" />
            <span>Architectural Concept</span>
          </div>
          <h2 className="font-serif text-3xl sm:text-5xl font-normal text-stone-900 tracking-tight mb-3">
            Architect's <span className="italic font-serif font-medium text-amber-800">Vision & Note</span>
          </h2>
          <p className="text-stone-600 text-sm sm:text-base leading-relaxed">
            Conceived by Ar. Sanjay Mohe (Mindspace Architects) for Rohan Builders across the natural bend of the Mula River in Balewadi.
          </p>
        </div>

        {/* Architect's Note Grid */}
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-center mb-10">
          {/* Left Column: Official Architect Portrait & Quote */}
          <div className="lg:col-span-7 space-y-6">
            <div className="relative pl-6 py-6 pr-6 rounded-3xl glass-panel-glow glass-prism glass-card-hover border-l-4 border-l-stone-900 border border-white/90 shadow-lg shadow-stone-900/5 glass-shimmer glass-gleam">
              <Quote className="w-8 h-8 text-stone-400 absolute top-4 right-4" />
              <p className="font-serif text-lg sm:text-2xl text-stone-900 italic leading-snug">
                "{OFFICIAL_PROJECT_DETAILS.architectNote}"
              </p>
              
              <div className="mt-6 flex items-center gap-4 pt-4 border-t border-stone-200/80">
                <img
                  src={OFFICIAL_PROJECT_DETAILS.architectImage}
                  alt="Ar. Sanjay Mohe, Principal Architect at Mindspace Architects for Rohan Ekam Balewadi Pune"
                  width="56"
                  height="56"
                  loading="lazy"
                  decoding="async"
                  className="w-14 h-14 rounded-full object-cover border-2 border-stone-400 p-0.5 bg-white shadow-sm ring-2 ring-white"
                />
                <div>
                  <div className="text-sm font-bold text-stone-900">Ar. Sanjay Mohe</div>
                  <div className="text-xs text-amber-800 font-mono font-semibold">Principal Architect, Mindspace Architects</div>
                  <div className="text-[11px] text-stone-600 font-medium">Chief Mastermind behind Rohan Ekam</div>
                </div>
              </div>
            </div>

            <div className="grid grid-cols-2 sm:grid-cols-3 gap-3 pt-2">
              <div className="glass-panel glass-card-hover glass-shimmer p-4 rounded-2xl border border-white/90 shadow-xs">
                <div className="text-xl sm:text-2xl font-serif font-bold text-stone-900">13 Acres</div>
                <div className="text-xs text-stone-600 mt-0.5">Riverside Land Parcel</div>
              </div>
              <div className="glass-panel glass-card-hover glass-shimmer p-4 rounded-2xl border border-white/90 shadow-xs">
                <div className="text-xl sm:text-2xl font-serif font-bold text-stone-900">Level 14</div>
                <div className="text-xs text-stone-600 mt-0.5">Sky Ground in the Air</div>
              </div>
              <div className="glass-panel glass-card-hover glass-shimmer p-4 rounded-2xl border border-white/90 shadow-xs col-span-2 sm:col-span-1">
                <div className="text-xl sm:text-2xl font-serif font-bold text-stone-900">PMC</div>
                <div className="text-xs text-stone-600 mt-0.5">Pune Municipal Limits</div>
              </div>
            </div>

            <div className="pt-2">
              <a
                href="/rohan-ekam-balewadi"
                className="inline-flex items-center gap-2 text-xs sm:text-sm font-semibold text-emerald-800 hover:text-emerald-950 underline underline-offset-4 transition-colors"
              >
                <span>Explore Full Rohan Ekam Balewadi Architectural Dossier &rarr;</span>
              </a>
            </div>
          </div>

          {/* Right Column: Master Plan Card */}
          <div className="lg:col-span-5">
            <div className="relative rounded-3xl overflow-hidden glass-panel-glow glass-prism border border-white/90 p-5 group shadow-xl shadow-stone-900/5 glass-card-hover glass-shimmer">
              <div className="flex items-center justify-between pb-3 border-b border-stone-200 mb-3">
                <div className="flex items-center gap-2">
                  <Ruler className="w-4 h-4 text-amber-800" />
                  <span className="text-xs font-mono text-stone-900 uppercase tracking-wider font-semibold">Master Plan Layout</span>
                </div>
                <span className="text-[10px] px-2.5 py-0.5 rounded-full bg-white text-stone-800 font-mono font-semibold border border-stone-300/80 shadow-xs">
                  13-ACRE PARCEL
                </span>
              </div>

              {/* Master Plan Thumbnail */}
              <div 
                onClick={() => setIsMasterPlanOpen(true)}
                className="relative aspect-[4/3] rounded-2xl overflow-hidden bg-white border border-stone-200 cursor-pointer group/img glass-shimmer"
              >
                <img
                  src={OFFICIAL_PROJECT_DETAILS.masterPlanImage}
                  srcSet={getImageSrcSet(OFFICIAL_PROJECT_DETAILS.masterPlanImage)}
                  sizes="(max-width: 1024px) 92vw, 480px"
                  alt="Rohan Ekam Balewadi 13-acre Mula Riverfront Master Plan showing 9 towers, entrance plaza, and sloping lawns"
                  width="1000"
                  height="565"
                  loading="lazy"
                  decoding="async"
                  className="w-full h-full object-cover transition-transform duration-700 group-hover/img:scale-105"
                />
                
                <div className="absolute inset-0 flex items-center justify-center opacity-0 group-hover/img:opacity-100 transition-opacity bg-stone-950/40 backdrop-blur-xs">
                  <span className="px-5 py-2.5 rounded-full bg-stone-900 text-white font-bold text-xs uppercase tracking-wider flex items-center gap-2 shadow-2xl glass-shimmer">
                    <Maximize2 className="w-4 h-4 text-amber-400" />
                    <span>View High-Res Master Plan</span>
                  </span>
                </div>
              </div>

              <div className="mt-3 flex items-center justify-between text-xs text-stone-700">
                <span>Cascading lawns & Mula River edge</span>
                <button
                  onClick={() => setIsMasterPlanOpen(true)}
                  aria-label="Enlarge master plan blueprint"
                  className="text-stone-900 font-mono font-semibold hover:underline flex items-center gap-1.5 py-2 px-2.5 rounded-lg hover:bg-white/80 min-h-[44px]"
                >
                  <span>Enlarge Blueprint</span>
                  <ExternalLink className="w-3.5 h-3.5" />
                </button>
              </div>
            </div>
          </div>
        </div>

        {/* Master Plan Fullscreen Lightbox Modal */}
        {isMasterPlanOpen && (
          <div
            className="fixed inset-0 z-50 bg-stone-950/80 backdrop-blur-xl flex items-center justify-center p-4"
            onClick={() => setIsMasterPlanOpen(false)}
          >
            <div
              className="relative max-w-5xl w-full bg-white rounded-3xl border border-stone-300 p-5 shadow-2xl"
              onClick={(e) => e.stopPropagation()}
            >
              <button
                onClick={() => setIsMasterPlanOpen(false)}
                aria-label="Close master plan blueprint"
                className="absolute top-6 right-6 z-20 min-w-[44px] min-h-[44px] rounded-full bg-stone-900 text-white flex items-center justify-center hover:bg-stone-800 transition-colors shadow-lg"
              >
                <X className="w-5 h-5" />
              </button>

              <div className="max-h-[80vh] overflow-auto rounded-2xl flex items-center justify-center">
                <img
                  src={OFFICIAL_PROJECT_DETAILS.masterPlanImage}
                  alt="Enlarged 13-acre architectural master plan blueprint of Rohan Ekam Balewadi along Mula Riverfront"
                  width="1600"
                  height="1200"
                  decoding="async"
                  className="w-full h-auto object-contain"
                />
              </div>

              <div className="p-3 text-center text-xs text-stone-700 font-mono">
                Rohan Ekam 13-Acre Master Plan • Conceptualized by Mindspace Architects
              </div>
            </div>
          </div>
        )}
      </div>
    </section>
  );
}
