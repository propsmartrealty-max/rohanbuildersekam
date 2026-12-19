import React, { lazy } from 'react';
import AppLayout from './AppLayout';

const sections = {
  SkyGroundExplorer: lazy(() => import('./components/SkyGroundExplorer')),
  PlusPhilosophySimulator: lazy(() => import('./components/PlusPhilosophySimulator')),
  ResidencesFloorPlans: lazy(() => import('./components/ResidencesFloorPlans')),
  AmenitiesShowcase: lazy(() => import('./components/AmenitiesShowcase')),
  LocationCompass: lazy(() => import('./components/LocationCompass')),
  OfficialGallerySection: lazy(() => import('./components/OfficialGallerySection')),
  OfficialInterestedForm: lazy(() => import('./components/OfficialInterestedForm')),
  OfficialBrochureStrip: lazy(() => import('./components/OfficialBrochureStrip')),
  OfficialDocuments: lazy(() => import('./components/OfficialDocuments')),
  OfficialFAQ: lazy(() => import('./components/OfficialFAQ')),
  FinancialSuite: lazy(() => import('./components/FinancialSuite')),
  Footer: lazy(() => import('./components/Footer')),
  VIPExperienceModal: lazy(() => import('./components/VIPExperienceModal')),
  GeminiConciergeWidget: lazy(() => import('./components/GeminiConciergeWidget')),
};

export default function App() {
  return <AppLayout {...sections} />;
}
