import React, { useState } from 'react';
import { OFFICIAL_GALLERY } from '../data/projectData';
import { Sparkles, Maximize2, X, Check, ShieldCheck, ChevronRight } from 'lucide-react';

export default function SpecificationsGallery() {
  const [activeFilter, setActiveFilter] = useState('All');
  const [lightboxImage, setLightboxImage] = useState(null);

  const filters = ['All', 'Architecture', 'Landscape', 'Sky Ground', 'Amenities', 'Clubhouse', 'Interiors'];

  const filteredGallery = activeFilter === 'All' 
    ? OFFICIAL_GALLERY 
    : OFFICIAL_GALLERY.filter(item => item.category === activeFilter);

  return (
    <section id="gallery" className="py-20 relative overflow-hidden bg-[#EFECE6] border-t border-b border-stone-200">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10">
        {/* Section Header */}
        <div className="text-center max-w-3xl mx-auto mb-10">
          <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-white border border-stone-300 text-stone-700 text-xs font-mono uppercase tracking-widest mb-3 shadow-xs">
            <Sparkles className="w-3.5 h-3.5 text-amber-700" />
            <span>Project Visual Monograph</span>
          </div>
          <h2 className="font-serif text-3xl sm:text-5xl font-normal text-stone-900 tracking-tight mb-3">
            4K <span className="italic font-serif font-medium text-amber-800">Visual Gallery</span>
          </h2>
          <p className="text-stone-600 text-sm sm:text-base leading-relaxed">
            High-resolution architectural renders from Rohan Builders showcasing the Mula Riverfront, 14th-floor Sky Ground, and biophilic clubhouse.
          </p>

          {/* Filter Pills */}
          <div className="flex items-center justify-center gap-2 overflow-x-auto pb-2 mt-6 no-scrollbar">
            {filters.map((fil) => (
              <button
                key={fil}
                onClick={() => setActiveFilter(fil)}
                aria-label={`Filter visual gallery by category: ${fil}`}
                className={`px-4 py-2.5 rounded-full text-xs font-semibold transition-all min-h-[44px] flex items-center justify-center ${
                  activeFilter === fil
                    ? 'bg-stone-900 text-white shadow-sm'
                    : 'bg-white text-stone-700 hover:bg-stone-50 border border-stone-200'
                }`}
              >
                {fil}
              </button>
            ))}
          </div>
        </div>

        {/* Gallery Grid */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
          {filteredGallery.map((item, idx) => (
            <div
              key={idx}
              onClick={() => setLightboxImage(item)}
              className="group relative rounded-2xl overflow-hidden glass-panel border border-stone-200 cursor-pointer aspect-[16/10] transition-all duration-500 hover:-translate-y-1 hover:border-stone-400 shadow-xs"
            >
              <img
                src={item.url}
                alt={`Rohan Ekam Balewadi ${item.category} — ${item.title}`}
                width="400"
                height="250"
                loading="lazy"
                decoding="async"
                className="w-full h-full object-cover transition-transform duration-700 group-hover:scale-105"
              />
              <div className="absolute inset-0 bg-gradient-to-t from-stone-950/80 via-stone-950/20 to-transparent opacity-85 group-hover:opacity-70 transition-opacity" />

              {/* Badge */}
              <div className="absolute top-3 left-3 z-10">
                <span className="px-2 py-0.5 rounded-full bg-white/90 backdrop-blur-md text-stone-900 text-[9px] font-mono font-semibold border border-stone-200">
                  {item.category}
                </span>
              </div>

              {/* Zoom Button */}
              <div className="absolute top-3 right-3 z-10 w-7 h-7 rounded-full bg-stone-900/80 backdrop-blur-md border border-white/20 flex items-center justify-center text-white opacity-0 group-hover:opacity-100 transition-opacity">
                <Maximize2 className="w-3 h-3 text-amber-400" />
              </div>

              {/* Caption */}
              <div className="absolute bottom-3 left-3 right-3 z-10 text-white">
                <h3 className="text-xs font-bold transition-colors line-clamp-1">
                  {item.title}
                </h3>
                <p className="text-[10px] text-stone-200 line-clamp-1 mt-0.5">
                  {item.desc}
                </p>
              </div>
            </div>
          ))}
        </div>

        {/* Lightbox Modal */}
        {lightboxImage && (
          <div
            className="fixed inset-0 z-50 bg-stone-950/85 backdrop-blur-xl flex items-center justify-center p-4"
            onClick={() => setLightboxImage(null)}
          >
            <div
              className="relative max-w-5xl w-full bg-white rounded-3xl overflow-hidden border border-stone-300 p-5 shadow-2xl"
              onClick={(e) => e.stopPropagation()}
            >
              <button
                onClick={() => setLightboxImage(null)}
                aria-label="Close specification preview"
                className="absolute top-6 right-6 z-20 min-w-[44px] min-h-[44px] rounded-full bg-stone-900 text-white flex items-center justify-center hover:bg-stone-800 transition-colors shadow-lg"
              >
                <X className="w-5 h-5" />
              </button>

              <div className="relative aspect-[16/9] w-full rounded-2xl overflow-hidden mb-4 border border-stone-200">
                <img
                  src={lightboxImage.url}
                  alt={`Enlarged Rohan Ekam Balewadi ${lightboxImage.category} visual — ${lightboxImage.title}`}
                  width="1200"
                  height="675"
                  decoding="async"
                  className="w-full h-full object-cover"
                />
              </div>

              <div className="p-2">
                <span className="text-[11px] font-mono text-amber-800 uppercase tracking-widest font-bold">
                  {lightboxImage.category}
                </span>
                <h3 className="font-serif text-2xl font-bold text-stone-900 mt-1">
                  {lightboxImage.title}
                </h3>
                <p className="text-xs text-stone-600 mt-1">
                  {lightboxImage.desc}
                </p>
              </div>
            </div>
          </div>
        )}
      </div>
    </section>
  );
}
