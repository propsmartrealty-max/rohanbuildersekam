/**
 * Google Analytics 4 (gtag.js), Consent Mode v2 & Google Ads Telemetry Helper
 * Initializes gtag.js cleanly when VITE_GA_MEASUREMENT_ID or VITE_GOOGLE_ADS_ID
 * is configured, without introducing placeholder tags or console errors.
 */

let initialized = false;

export function initGoogleAnalytics() {
  if (typeof window === 'undefined' || typeof document === 'undefined' || initialized) return;
  const gaId = (import.meta?.env?.VITE_GA_MEASUREMENT_ID || '').trim();
  const adsId = (import.meta?.env?.VITE_GOOGLE_ADS_ID || '').trim();
  const primaryId = gaId || adsId;
  if (!primaryId) return;

  initialized = true;
  try {
    window.dataLayer = window.dataLayer || [];
    window.gtag =
      window.gtag ||
      function gtag() {
        window.dataLayer.push(arguments);
      };

    // Google Consent Mode v2 defaults
    window.gtag('consent', 'default', {
      analytics_storage: 'granted',
      ad_storage: 'denied',
      ad_user_data: 'denied',
      ad_personalization: 'denied',
    });

    window.gtag('js', new Date());
    if (gaId) {
      window.gtag('config', gaId, {
        send_page_view: true,
        anonymize_ip: true,
      });
    }
    if (adsId) {
      window.gtag('config', adsId);
    }

    const script = document.createElement('script');
    script.async = true;
    script.src = `https://www.googletagmanager.com/gtag/js?id=${encodeURIComponent(primaryId)}`;
    document.head.appendChild(script);
  } catch {
    // Non-blocking telemetry safeguard
  }
}

export function trackConversion(eventName, params = {}) {
  if (typeof window === 'undefined') return;
  try {
    window.dataLayer = window.dataLayer || [];
    window.dataLayer.push({
      event: eventName,
      project: 'Rohan Ekam Balewadi',
      timestamp: new Date().toISOString(),
      ...params,
    });
    if (typeof window.gtag === 'function') {
      window.gtag('event', eventName, params);
    }
  } catch {
    // Non-blocking telemetry safeguard
  }
}
