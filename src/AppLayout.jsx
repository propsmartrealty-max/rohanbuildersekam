import React, { useState, Suspense } from 'react';
import Navbar from './components/Navbar';
import Hero from './components/Hero';
import OfficialTilesBar from './components/OfficialTilesBar';
import ArchitecturalVision from './components/ArchitecturalVision';
import OfficialWhatsAppBar from './components/OfficialWhatsAppBar';

const SectionPlaceholder = ({ minHeight = 'min-h-[320px]' }) => (
  <div className={`${minHeight} w-full bg-[#F5F2EB]`} aria-hidden="true" />
);

export default function AppLayout({
  SkyGroundExplorer,
  PlusPhilosophySimulator,
  ResidencesFloorPlans,
  AmenitiesShowcase,
  LocationCompass,
  OfficialGallerySection,
  OfficialInterestedForm,
  OfficialBrochureStrip,
  OfficialDocuments,
  OfficialFAQ,
  FinancialSuite,
  Footer,
  VIPExperienceModal,
}) {
  const [isVipModalOpen, setIsVipModalOpen] = useState(false);
  const [modalConfig, setModalConfig] = useState('3bhk-type1');

  const openVipModalWithConfig = (config = '3bhk-type1') => {
    setModalConfig(config);
    setIsVipModalOpen(true);
  };

  const scrollToSection = (id) => {
    const el = document.getElementById(id);
    if (el) {
      el.scrollIntoView({ behavior: 'smooth' });
    }
  };

  return (
    <div className="min-h-screen bg-[#F5F2EB] text-stone-900 flex flex-col relative selection:bg-stone-900 selection:text-white pb-14 overflow-x-hidden">
      <a
        href="#main-content"
        className="sr-only focus:not-sr-only focus:fixed focus:top-4 focus:left-4 focus:z-50 focus:px-4 focus:py-2.5 focus:bg-stone-900 focus:text-white focus:rounded-xl focus:shadow-xl focus:font-semibold focus:text-xs"
      >
        Skip to main content
      </a>

      <Navbar onOpenVipModal={() => openVipModalWithConfig('3bhk-type1')} />

      <main id="main-content" role="main" tabIndex="-1" className="flex-1 bg-transparent relative z-10 focus:outline-none">
        <Hero onOpenVipModal={() => openVipModalWithConfig('3bhk-type1')} />

        <OfficialTilesBar
          onOpenMasterPlan={() => scrollToSection('vision')}
          onOpenBuyingGuide={() => scrollToSection('faq')}
        />

        <div id="architectNote">
          <ArchitecturalVision />
        </div>

        <div id="skyGround">
          <Suspense fallback={<SectionPlaceholder minHeight="min-h-[560px]" />}>
            <SkyGroundExplorer onOpenVipModal={() => openVipModalWithConfig('3bhk-type1')} />
          </Suspense>
        </div>

        <div id="plusPhilosophy">
          <Suspense fallback={<SectionPlaceholder minHeight="min-h-[480px]" />}>
            <PlusPhilosophySimulator />
          </Suspense>
        </div>

        <div id="floorPlan">
          <Suspense fallback={<SectionPlaceholder minHeight="min-h-[560px]" />}>
            <ResidencesFloorPlans onOpenVipModal={() => openVipModalWithConfig('3bhk-type1')} />
          </Suspense>
        </div>

        <Suspense fallback={<SectionPlaceholder minHeight="min-h-[520px]" />}>
          <AmenitiesShowcase onOpenVipModal={() => openVipModalWithConfig('3bhk-type1')} />
        </Suspense>

        <Suspense fallback={<SectionPlaceholder minHeight="min-h-[480px]" />}>
          <LocationCompass />
        </Suspense>

        <Suspense fallback={<SectionPlaceholder minHeight="min-h-[480px]" />}>
          <OfficialGallerySection />
        </Suspense>

        <Suspense fallback={<SectionPlaceholder minHeight="min-h-[420px]" />}>
          <OfficialInterestedForm />
        </Suspense>

        <Suspense fallback={<SectionPlaceholder minHeight="min-h-[220px]" />}>
          <OfficialBrochureStrip />
        </Suspense>

        <Suspense fallback={<SectionPlaceholder minHeight="min-h-[380px]" />}>
          <OfficialDocuments />
        </Suspense>

        <Suspense fallback={<SectionPlaceholder minHeight="min-h-[520px]" />}>
          <OfficialFAQ />
        </Suspense>

        <div id="financialSuite">
          <Suspense fallback={<SectionPlaceholder minHeight="min-h-[480px]" />}>
            <FinancialSuite onOpenVipModal={() => openVipModalWithConfig('3bhk-type1')} />
          </Suspense>
        </div>
      </main>

      <Suspense fallback={<SectionPlaceholder minHeight="min-h-[420px]" />}>
        <Footer />
      </Suspense>

      <OfficialWhatsAppBar />

      {isVipModalOpen && (
        <Suspense fallback={null}>
          <VIPExperienceModal
            isOpen={isVipModalOpen}
            onClose={() => setIsVipModalOpen(false)}
            initialConfig={modalConfig}
          />
        </Suspense>
      )}
    </div>
  );
}
