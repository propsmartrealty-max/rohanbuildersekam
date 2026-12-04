#!/usr/bin/env node
import fs from 'node:fs';
import crypto from 'node:crypto';

const DEFAULT_SA_PATH =
  process.env.GSC_SA_PATH ||
  '/Users/vikasyewle/.gemini/antigravity/brain/feba017b-ec21-4592-aa89-9e69d432968d/scratch/gsc-service-account.json';

if (!fs.existsSync(DEFAULT_SA_PATH)) {
  console.log('GSC service account JSON not found locally; skipping automated GSC sitemap PUT.');
  process.exit(0);
}

const sa = JSON.parse(fs.readFileSync(DEFAULT_SA_PATH, 'utf8'));
const b64url = (o) => (Buffer.isBuffer(o) ? o : Buffer.from(JSON.stringify(o))).toString('base64url');
const now = Math.floor(Date.now() / 1000);
const h = b64url({ alg: 'RS256', typ: 'JWT' });
const p = b64url({
  iss: sa.client_email,
  scope: 'https://www.googleapis.com/auth/webmasters',
  aud: sa.token_uri,
  iat: now,
  exp: now + 3600,
});
const sig = crypto.createSign('RSA-SHA256').update(`${h}.${p}`).sign(sa.private_key);

const tokRes = await fetch(sa.token_uri, {
  method: 'POST',
  headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
  body: new URLSearchParams({
    grant_type: 'urn:ietf:params:oauth:grant-type:jwt-bearer',
    assertion: `${h}.${p}.${b64url(sig)}`,
  }),
});
const tokBody = await tokRes.text();
let accessToken = '';
try {
  accessToken = JSON.parse(tokBody).access_token || '';
} catch {
  console.error('Unexpected non-JSON OAuth response from Google:', tokBody.slice(0, 200));
  process.exit(1);
}

if (!accessToken) {
  console.error('Failed to obtain GSC OAuth access token.');
  process.exit(1);
}

const putRes = await fetch(
  'https://www.googleapis.com/webmasters/v3/sites/sc-domain%3Arohanbuildersekam.com/sitemaps/https%3A%2F%2Frohanbuildersekam.com%2Fsitemap.xml',
  {
    method: 'PUT',
    headers: { Authorization: `Bearer ${accessToken}` },
  }
);

if (putRes.status !== 200 && putRes.status !== 204) {
  console.error(`GSC Sitemap PUT failed with status ${putRes.status}:`, await putRes.text());
  process.exit(1);
}

console.log(`GSC Sitemap PUT succeeded (${putRes.status}) for https://rohanbuildersekam.com/sitemap.xml`);
