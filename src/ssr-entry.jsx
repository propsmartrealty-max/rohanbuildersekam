import React from 'react';
import { renderToString } from 'react-dom/server';
import AppLayout from './AppLayout';
import SkyGroundExplorer from './components/SkyGroundExplorer';
import PlusPhilosophySimulator from './components/PlusPhilosophySimulator';
import ResidencesFloorPlans from './components/ResidencesFloorPlans';
import AmenitiesShowcase from './components/AmenitiesShowcase';
import LocationCompass from './components/LocationCompass';
import OfficialGallerySection from './components/OfficialGallerySection';
import OfficialInterestedForm from './components/OfficialInterestedForm';
import OfficialBrochureStrip from './components/OfficialBrochureStrip';
import OfficialDocuments from './components/OfficialDocuments';
import OfficialFAQ from './components/OfficialFAQ';
import FinancialSuite from './components/FinancialSuite';
import Footer from './components/Footer';

export function render() {
  return renderToString(
    <AppLayout
      SkyGroundExplorer={SkyGroundExplorer}
      PlusPhilosophySimulator={PlusPhilosophySimulator}
      ResidencesFloorPlans={ResidencesFloorPlans}
      AmenitiesShowcase={AmenitiesShowcase}
      LocationCompass={LocationCompass}
      OfficialGallerySection={OfficialGallerySection}
      OfficialInterestedForm={OfficialInterestedForm}
      OfficialBrochureStrip={OfficialBrochureStrip}
      OfficialDocuments={OfficialDocuments}
      OfficialFAQ={OfficialFAQ}
      FinancialSuite={FinancialSuite}
      Footer={Footer}
      VIPExperienceModal={() => null}
    />
  );
}
