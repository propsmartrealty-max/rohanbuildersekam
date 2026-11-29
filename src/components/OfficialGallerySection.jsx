import React, { useState } from 'react';
import { OFFICIAL_GALLERY_IMAGES, OFFICIAL_GALLERY_ALTS, OFFICIAL_VIDEOS } from '../data/projectData';
import { getImageSrcSet } from '../utils/responsiveImage';
import { Play, Maximize2, X } from 'lucide-react';

export default function OfficialGallerySection() {
  const [activeTab, setActiveTab] = useState('images'); // 'images' | 'videos'
  const [showAllImages, setShowAllImages] = useState(false);
  const [lightboxImage, setLightboxImage] = useState(null);
  const [activeVideo, setActiveVideo] = useState(null);

  const visibleImages = showAllImages ? OFFICIAL_GALLERY_IMAGES : OFFICIAL_GALLERY_IMAGES.slice(0, 6);

  return (
    <section id="gallery" className="py-20 bg-[#F5F2EB] border-t border-b border-stone-300/80 relative overflow-hidden section-glass-ambient">

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10" data-glass-reveal="visible">
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
          {/* Left Title Column (Width ~250px pattern) */}
          <div className="lg:col-span-3">
            <h2 className="font-serif text-3xl sm:text-4xl font-bold text-stone-900 uppercase tracking-tight">
              GALLERY
            </h2>
            <div className="w-12 h-0.5 bg-amber-800 mt-2 mb-6"></div>

            {/* Official Sub-Tabs with icons in Frosted Glass */}
            <div className="flex flex-col gap-2.5">
              <button
                onClick={() => setActiveTab('images')}
                aria-label="View Architectural Photo Gallery"
                className={`p-3.5 rounded-2xl border text-left flex items-center gap-3 transition-all duration-300 glass-card-hover glass-shimmer min-h-[44px] ${
                  activeTab === 'images'
                    ? 'bg-stone-900 text-white border-stone-900 shadow-md shadow-stone-900/10'
                    : 'glass-panel text-stone-700 border-white/90 hover:border-stone-400'
                }`}
              >
                <img
                  src="/images/optimized/tiles/images-tab.webp"
                  alt=""
                  aria-hidden="true"
                  width="24"
                  height="24"
                  loading="lazy"
                  decoding="async"
                  className={`w-6 h-6 object-contain ${activeTab === 'images' ? 'brightness-0 invert' : ''}`}
                />
                <span className="text-xs font-bold uppercase tracking-wider font-sans">
                  IMAGES ({OFFICIAL_GALLERY_IMAGES.length})
                </span>
              </button>

              <button
                onClick={() => setActiveTab('videos')}
                aria-label="View Videos and 360 Walkthroughs"
                className={`p-3.5 rounded-2xl border text-left flex items-center gap-3 transition-all duration-300 glass-card-hover glass-shimmer min-h-[44px] ${
                  activeTab === 'videos'
                    ? 'bg-stone-900 text-white border-stone-900 shadow-md shadow-stone-900/10'
                    : 'glass-panel text-stone-700 border-white/90 hover:border-stone-400'
                }`}
              >
                <img
                  src="/images/optimized/tiles/video360-tab.webp"
                  alt=""
                  aria-hidden="true"
                  width="24"
                  height="24"
                  loading="lazy"
                  decoding="async"
                  className={`w-6 h-6 object-contain ${activeTab === 'videos' ? 'brightness-0 invert' : ''}`}
                />
                <span className="text-xs font-bold uppercase tracking-wider font-sans">
                  VIDEOS & 360 ({OFFICIAL_VIDEOS.length})
                </span>
              </button>
            </div>
          </div>

          {/* Right Content Area */}
          <div className="lg:col-span-9">
            {/* Sub-Tab 1: Images */}
            {activeTab === 'images' && (
              <div className="glass-tab-enter">
                <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3.5">
                  {visibleImages.map((imgUrl, idx) => (
                    <div
                      key={idx}
                      onClick={() => setLightboxImage(imgUrl)}
                      className="group relative aspect-[16/10] rounded-2xl overflow-hidden glass-panel glass-prism cursor-pointer border border-white/90 shadow-sm glass-card-hover glass-shimmer"
                    >
                      <img
                        src={imgUrl}
                        srcSet={getImageSrcSet(imgUrl)}
                        sizes="(max-width: 640px) 92vw, (max-width: 1024px) 46vw, 310px"
                        alt={OFFICIAL_GALLERY_ALTS[imgUrl] || `Rohan Ekam Balewadi Architectural Rendering ${idx + 1}`}
                        width="800"
                        height="352"
                        loading="lazy"
                        decoding="async"
                        className="w-full h-full object-cover transition-transform duration-700 group-hover:scale-105"
                      />
                      <div className="absolute inset-0 bg-stone-950/25 opacity-0 group-hover:opacity-100 transition-opacity flex items-center justify-center backdrop-blur-xs">
                        <div className="w-10 h-10 rounded-full bg-stone-900/90 text-white flex items-center justify-center shadow-xl">
                          <Maximize2 className="w-4 h-4 text-amber-400" />
                        </div>
                      </div>
                    </div>
                  ))}
                </div>

                {OFFICIAL_GALLERY_IMAGES.length > 6 && (
                  <div className="text-center mt-6">
                    <button
                      onClick={() => setShowAllImages(!showAllImages)}
                      aria-label={showAllImages ? 'Show fewer gallery renderings' : `View all ${OFFICIAL_GALLERY_IMAGES.length} project renderings`}
                      className="px-6 py-3 rounded-full bg-stone-900 hover:bg-stone-800 text-white text-xs font-bold uppercase tracking-wider transition-all duration-300 shadow-md min-h-[44px]"
                    >
                      {showAllImages ? 'Show Fewer Photos' : `View All ${OFFICIAL_GALLERY_IMAGES.length} Project Photos`}
                    </button>
                  </div>
                )}

                {/* Always-Visible Video Walkthrough Cards matching homepage VideoObject schemas */}
                <div className="mt-10 pt-8 border-t border-stone-300/70">
                  <div className="flex flex-wrap items-center justify-between gap-2 mb-4">
                    <h3 className="font-serif text-xl sm:text-2xl font-bold text-stone-900">
                      Official Walkthrough Videos ({OFFICIAL_VIDEOS.length})
                    </h3>
                    <a
                      href="/rohan-ekam-balewadi/sample-flat-videos"
                      className="text-xs font-semibold text-emerald-800 hover:underline min-h-[44px] inline-flex items-center"
                    >
                      Open Sample Flat &amp; Video Hub &rarr;
                    </a>
                  </div>
                  <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3.5">
                    {OFFICIAL_VIDEOS.map((vid, vIdx) => (
                      <div key={vIdx} className="glass-panel glass-prism glass-gleam glass-card-hover rounded-2xl overflow-hidden border border-white/90 shadow-xs flex flex-col">
                        <button
                          type="button"
                          onClick={() => setActiveVideo(vid)}
                          aria-label={`Play ${vid.title} video walkthrough`}
                          className="relative aspect-[16/9] w-full bg-stone-900 overflow-hidden group cursor-pointer text-left"
                        >
                          <img
                            src={vid.thumb}
                            alt={`Rohan Ekam Balewadi ${vid.title} official walkthrough video thumbnail`}
                            width="640"
                            height="360"
                            loading="lazy"
                            decoding="async"
                            className="w-full h-full object-cover opacity-90 group-hover:scale-105 transition-transform duration-500"
                          />
                          <span className="absolute bottom-2 right-2 px-2 py-0.5 rounded bg-stone-950/85 text-white text-[10px] font-mono">
                            {vid.duration}
                          </span>
                        </button>
                        <div className="p-3 flex items-center justify-between gap-2 text-xs">
                          <span className="font-bold text-stone-900 truncate">{vid.title}</span>
                          <a
                            href={vid.watchUrl}
                            target="_blank"
                            rel="noreferrer"
                            className="text-amber-800 font-semibold hover:underline whitespace-nowrap py-1"
                          >
                            Watch &rarr;
                          </a>
                        </div>
                      </div>
                    ))}
                  </div>
                </div>
              </div>
            )}

            {/* Sub-Tab 2: Videos & 360 */}
            {activeTab === 'videos' && (
              <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4 glass-tab-enter">
                {OFFICIAL_VIDEOS.map((vid, idx) => (
                  <div
                    key={idx}
                    onClick={() => setActiveVideo(vid)}
                    className="group relative aspect-[16/10] rounded-2xl overflow-hidden bg-stone-900 glass-prism glass-gleam cursor-pointer border border-white/80 shadow-md glass-card-hover glass-shimmer flex flex-col justify-between p-3.5"
                  >
                    <img
                      src={vid.thumb}
                      alt={`Rohan Ekam Balewadi ${vid.title} architectural 3D video walkthrough preview`}
                      width="600"
                      height="375"
                      loading="lazy"
                      decoding="async"
                      className="absolute inset-0 w-full h-full object-cover opacity-80 group-hover:scale-105 transition-transform duration-700"
                    />
                    <div className="absolute inset-0 bg-gradient-to-t from-stone-950/80 via-stone-950/30 to-transparent" />

                    <div className="relative z-10 self-end">
                      <span className="px-2.5 py-1 rounded-full glass-panel text-stone-900 text-[10px] font-mono font-bold shadow-xs">
                        HD Walkthrough
                      </span>
                    </div>

                    <div className="relative z-10 my-auto self-center">
                      <div className="w-13 h-13 rounded-full bg-white/95 text-stone-900 flex items-center justify-center shadow-2xl group-hover:scale-110 group-hover:bg-amber-400 transition-all duration-300">
                        <Play className="w-5 h-5 fill-stone-900 ml-0.5" />
                      </div>
                    </div>

                    <div className="relative z-10 glass-panel px-3 py-2 rounded-xl border border-white/80">
                      <span className="text-xs font-bold text-stone-900 block truncate">
                        {vid.title}
                      </span>
                    </div>
                  </div>
                ))}
              </div>
            )}
          </div>
        </div>
      </div>

      {/* Image Lightbox */}
      {lightboxImage && (
        <div
          className="fixed inset-0 z-50 bg-stone-950/85 backdrop-blur-md flex items-center justify-center p-4"
          onClick={() => setLightboxImage(null)}
        >
          <div className="relative max-w-5xl w-full glass-panel-glow glass-prism border border-white/90 rounded-3xl p-4 shadow-2xl animate-glassModal">
            <button
              onClick={() => setLightboxImage(null)}
              aria-label="Close enlarged gallery preview"
              className="absolute top-6 right-6 z-20 min-w-[44px] min-h-[44px] rounded-full bg-stone-900 text-white flex items-center justify-center hover:bg-stone-800 transition-colors shadow-lg"
            >
              <X className="w-5 h-5" />
            </button>
            <div className="max-h-[82vh] overflow-hidden rounded-2xl flex items-center justify-center">
              <img
                src={lightboxImage}
                srcSet={getImageSrcSet(lightboxImage)}
                sizes="90vw"
                alt={OFFICIAL_GALLERY_ALTS[lightboxImage] || 'Enlarged Rohan Ekam Balewadi architectural rendering'}
                width="800"
                height="352"
                decoding="async"
                className="max-h-[78vh] w-auto object-contain"
              />
            </div>
          </div>
        </div>
      )}

      {/* Video Modal Player */}
      {activeVideo && (
        <div
          className="fixed inset-0 z-50 bg-stone-950/90 backdrop-blur-md flex items-center justify-center p-4"
          onClick={() => setActiveVideo(null)}
        >
          <div
            className="relative max-w-4xl w-full bg-black/95 backdrop-blur-2xl border border-white/20 glass-prism rounded-3xl overflow-hidden p-2 shadow-2xl animate-glassModal"
            onClick={(e) => e.stopPropagation()}
          >
            <div className="flex items-center justify-between p-3 text-white">
              <span className="text-sm font-bold">{activeVideo.title}</span>
              <button
                onClick={() => setActiveVideo(null)}
                aria-label="Close video player"
                className="min-w-[44px] min-h-[44px] rounded-full bg-white/20 text-white flex items-center justify-center hover:bg-white/40 transition-colors"
              >
                <X className="w-4 h-4" />
              </button>
            </div>
            <div className="relative aspect-[16/9] w-full rounded-2xl overflow-hidden">
              <iframe
                src={`${activeVideo.embedUrl}?autoplay=1`}
                title={activeVideo.title}
                className="w-full h-full border-0"
                allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
                allowFullScreen
              />
            </div>
          </div>
        </div>
      )}
    </section>
  );
}
