#!/usr/bin/env node
/**
 * Google Search Console Sitemap Submitter (Webmasters v3 API)
 * Submits both sitemap.xml and feed.xml to GSC using GSC_SA_JSON or GSC_SA_PATH.
 */

import { getGoogleAccessToken } from './lib/google-auth.mjs';

const SITE_PROPERTY = process.env.GSC_SITE_URL || 'sc-domain:rohanbuildersekam.com';
const FEEDS = [
  'https://rohanbuildersekam.com/sitemap.xml',
  'https://rohanbuildersekam.com/sitemap-index.xml',
  'https://rohanbuildersekam.com/sitemap-images.xml',
  'https://rohanbuildersekam.com/sitemap-videos.xml',
  'https://rohanbuildersekam.com/feed.xml',
];

async function main() {
  const auth = await getGoogleAccessToken(['https://www.googleapis.com/auth/webmasters']);
  if (!auth.token) {
    console.log(`${auth.reason} Skipping automated GSC sitemap PUT.`);
    process.exit(0);
  }

  for (const feedUrl of FEEDS) {
    const endpoint = `https://www.googleapis.com/webmasters/v3/sites/${encodeURIComponent(SITE_PROPERTY)}/sitemaps/${encodeURIComponent(feedUrl)}`;
    const res = await fetch(endpoint, {
      method: 'PUT',
      headers: { Authorization: `Bearer ${auth.token}` },
    });

    if (res.status !== 200 && res.status !== 204) {
      console.error(`GSC Sitemap PUT failed (${res.status}) for ${feedUrl}:`, await res.text());
      process.exit(1);
    }
    console.log(`GSC Sitemap PUT succeeded (${res.status}) for ${feedUrl}`);
  }
}

main().catch((err) => {
  console.error('GSC sitemap submission error:', err);
  process.exit(1);
});
