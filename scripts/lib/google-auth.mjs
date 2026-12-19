#!/usr/bin/env node
/**
 * Shared Google Service Account OAuth2 JWT Token Helper (Zero External Dependencies)
 * Supports:
 * - GSC_SA_JSON (raw JSON string, ideal for GitHub Actions secrets)
 * - GSC_SA_PATH / GOOGLE_APPLICATION_CREDENTIALS (path to service account JSON file)
 */

import crypto from 'node:crypto';
import fs from 'node:fs';

const DEFAULT_SA_PATHS = [
  process.env.GSC_SA_PATH,
  process.env.GOOGLE_APPLICATION_CREDENTIALS,
  '/Users/vikasyewle/.gemini/antigravity/brain/feba017b-ec21-4592-aa89-9e69d432968d/scratch/gsc-service-account.json',
].filter(Boolean);

export function loadServiceAccount() {
  if (process.env.GSC_SA_JSON && process.env.GSC_SA_JSON.trim().startsWith('{')) {
    return JSON.parse(process.env.GSC_SA_JSON);
  }
  for (const p of DEFAULT_SA_PATHS) {
    try {
      if (fs.existsSync(p)) {
        return JSON.parse(fs.readFileSync(p, 'utf8'));
      }
    } catch {
      // Skip unreadable paths (e.g. sandboxed brain directories)
    }
  }
  return null;
}

function base64UrlEncode(input) {
  const buf = Buffer.isBuffer(input) ? input : Buffer.from(JSON.stringify(input));
  return buf.toString('base64url');
}

export async function getGoogleAccessToken(scopes) {
  const sa = loadServiceAccount();
  if (!sa) {
    return { token: null, reason: 'No Google service account found (set GSC_SA_JSON or GSC_SA_PATH).' };
  }

  const scopeStr = Array.isArray(scopes) ? scopes.join(' ') : String(scopes);
  const now = Math.floor(Date.now() / 1000);
  const header = base64UrlEncode({ alg: 'RS256', typ: 'JWT' });
  const claim = base64UrlEncode({
    iss: sa.client_email,
    scope: scopeStr,
    aud: sa.token_uri || 'https://oauth2.googleapis.com/token',
    iat: now,
    exp: now + 3600,
  });

  const signature = crypto
    .createSign('RSA-SHA256')
    .update(`${header}.${claim}`)
    .sign(sa.private_key);

  const tokenUri = sa.token_uri || 'https://oauth2.googleapis.com/token';
  const res = await fetch(tokenUri, {
    method: 'POST',
    headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    body: new URLSearchParams({
      grant_type: 'urn:ietf:params:oauth:grant-type:jwt-bearer',
      assertion: `${header}.${claim}.${base64UrlEncode(signature)}`,
    }),
  });

  const body = await res.text();
  let parsed;
  try {
    parsed = JSON.parse(body);
  } catch {
    throw new Error(`Unexpected non-JSON OAuth response (${res.status}): ${body.slice(0, 200)}`);
  }

  if (!res.ok || !parsed.access_token) {
    throw new Error(`Google OAuth token error (${res.status}): ${parsed.error_description || parsed.error || body}`);
  }

  return { token: parsed.access_token, clientEmail: sa.client_email };
}
