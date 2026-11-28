import React, { useState } from 'react';
import { OFFICIAL_FAQS_COMPLETE } from '../data/projectData';

export default function OfficialFAQ() {
  const categories = Object.keys(OFFICIAL_FAQS_COMPLETE);
  const [activeCategory, setActiveCategory] = useState(categories[0]);
  const [openQuestionIdx, setOpenQuestionIdx] = useState(0);
  const [collapsedOverview, setCollapsedOverview] = useState({});

  const currentQuestions = OFFICIAL_FAQS_COMPLETE[activeCategory] || [];

  const toggleQuestion = (idx) => {
    if (activeCategory === categories[0]) {
      setCollapsedOverview((prev) => ({ ...prev, [idx]: !prev[idx] }));
      return;
    }
    setOpenQuestionIdx(openQuestionIdx === idx ? -1 : idx);
  };

  return (
    <section id="faq" className="py-20 bg-[#F5F2EB] border-t border-b border-stone-300/80 relative overflow-hidden section-glass-ambient">

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10" data-glass-reveal="visible">
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
          {/* Left Title Column (Width ~250px pattern) */}
          <div className="lg:col-span-3">
            <h2 className="font-serif text-3xl sm:text-4xl font-bold text-stone-900 uppercase tracking-tight">
              FAQ
            </h2>
            <div className="w-12 h-0.5 bg-amber-800 mt-2 mb-6"></div>

            {/* 8 Official Category Tabs in Frosted Glass */}
            <div className="flex flex-col gap-1.5">
              {categories.map((cat) => (
                    <button
                      key={cat}
                      onClick={() => {
                        setActiveCategory(cat);
                        setOpenQuestionIdx(0);
                      }}
                      aria-label={`Switch FAQ category to: ${cat}`}
                      className={`px-3.5 py-2.5 rounded-2xl text-left text-xs font-semibold transition-all duration-300 flex items-center justify-between min-h-[44px] ${
                        activeCategory === cat
                          ? 'bg-stone-900 text-white shadow-md shadow-stone-900/10'
                          : 'glass-panel text-stone-700 hover:text-stone-950 hover:bg-white/80 border-white/80'
                      }`}
                    >
                      {cat} ({OFFICIAL_FAQS_COMPLETE[cat].length})
                    </button>
              ))}
            </div>
          </div>

          {/* Right Content Area: Nested Child Questions */}
          <div className="lg:col-span-9">
            <div className="flex items-center justify-between pb-3 border-b border-stone-200/80 mb-4">
              <h3 className="font-serif text-xl sm:text-2xl font-bold text-stone-900">
                {activeCategory}
              </h3>
              <span className="text-xs font-mono text-stone-700 font-medium">
                {currentQuestions.length} Questions Answered
              </span>
            </div>

            <div className="space-y-3">
              {currentQuestions.map((item, idx) => {
                const isOpen = activeCategory === categories[0] ? !collapsedOverview[idx] : openQuestionIdx === idx;

                return (
                  <div
                    key={idx}
                    className={`glass-panel glass-prism glass-card-hover rounded-2xl border border-white/90 overflow-hidden shadow-sm transition-all duration-300 ${isOpen ? 'glass-panel-glow' : ''}`}
                  >
                    <button
                      onClick={() => toggleQuestion(idx)}
                      aria-label={`Toggle answer for: ${item.q}`}
                      aria-expanded={isOpen}
                      className="w-full p-4 sm:p-5 text-left flex items-center justify-between gap-4 hover:bg-white/70 transition-colors min-h-[44px]"
                    >
                      <h3 className="text-xs sm:text-sm font-bold text-stone-900 leading-snug">
                        {item.q}
                      </h3>
                      <span aria-hidden="true" className="font-mono text-base font-bold text-stone-700 shrink-0 px-1">
                        {isOpen ? '−' : '+'}
                      </span>
                    </button>

                    {isOpen && (
                      <div className="px-5 pb-4 pt-2 text-xs sm:text-sm text-stone-700 leading-relaxed border-t border-stone-200/60 bg-white/50 glass-tab-enter">
                        <p>{item.a}</p>
                      </div>
                    )}
                  </div>
                );
              })}
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
