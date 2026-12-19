#!/usr/bin/env node
/**
 * IETF Web Bot Auth (RFC 9421 HTTP Message Signatures) Signer & Verifier
 * Directory: https://rohanbuildersekam.com/.well-known/http-message-signatures-directory
 */

import crypto from 'node:crypto';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

export const SIGNATURE_AGENT_URI =
  'https://rohanbuildersekam.com/.well-known/http-message-signatures-directory';

export function loadWebBotAuthPrivateJwk() {
  if (process.env.WEB_BOT_AUTH_PRIVATE_JWK) {
    return JSON.parse(process.env.WEB_BOT_AUTH_PRIVATE_JWK);
  }
  const devVars = path.resolve(__dirname, '../../.dev.vars');
  if (fs.existsSync(devVars)) {
    const lines = fs.readFileSync(devVars, 'utf8').split(/\r?\n/);
    for (const ln of lines) {
      const m = ln.match(/^WEB_BOT_AUTH_PRIVATE_JWK\s*=\s*(.+)$/);
      if (m) return JSON.parse(m[1].trim());
    }
  }
  return null;
}

export function signWebBotAuthHeaders(targetUrl, privateJwk) {
  const url = new URL(targetUrl);
  const created = Math.floor(Date.now() / 1000);
  const expires = created + 300;
  const keyid = privateJwk.kid || 'rohan-ekam-bot-2026';
  const signatureAgent = `"${SIGNATURE_AGENT_URI}"`;

  const sigParams = `("@authority" "signature-agent");created=${created};expires=${expires};keyid="${keyid}";alg="ed25519";tag="web-bot-auth"`;
  const signatureBase = [
    `"@authority": ${url.host}`,
    `"signature-agent": ${signatureAgent}`,
    `"@signature-params": ${sigParams}`,
  ].join('\n');

  const keyObj = crypto.createPrivateKey({ key: privateJwk, format: 'jwk' });
  const signature = crypto.sign(null, Buffer.from(signatureBase, 'utf8'), keyObj).toString('base64');

  return {
    'Signature-Agent': signatureAgent,
    'Signature-Input': `sig1=${sigParams}`,
    Signature: `sig1=:${signature}:`,
    _signatureBase: signatureBase,
  };
}

export async function signedBotFetch(targetUrl, init = {}) {
  const priv = loadWebBotAuthPrivateJwk();
  const headers = new Headers(init.headers || {});
  if (priv) {
    const signed = signWebBotAuthHeaders(targetUrl, priv);
    headers.set('Signature-Agent', signed['Signature-Agent']);
    headers.set('Signature-Input', signed['Signature-Input']);
    headers.set('Signature', signed.Signature);
  }
  return fetch(targetUrl, { ...init, headers });
}

if (process.argv.includes('--verify')) {
  const priv = loadWebBotAuthPrivateJwk();
  if (!priv) {
    console.error('WEB_BOT_AUTH_PRIVATE_JWK not found in env or .dev.vars');
    process.exit(1);
  }
  const jwks = JSON.parse(
    fs.readFileSync(path.resolve(__dirname, '../../public/.well-known/http-message-signatures-directory'), 'utf8')
  );
  const pubJwk = jwks.keys.find((k) => k.kid === (priv.kid || 'rohan-ekam-bot-2026'));
  if (!pubJwk) {
    console.error('Matching public key not found in http-message-signatures-directory');
    process.exit(1);
  }
  const signed = signWebBotAuthHeaders('https://rohanbuildersekam.com/mcp', priv);
  const sigB64 = signed.Signature.slice(6, -1);
  const pubKey = crypto.createPublicKey({ key: pubJwk, format: 'jwk' });
  const ok = crypto.verify(null, Buffer.from(signed._signatureBase, 'utf8'), pubKey, Buffer.from(sigB64, 'base64'));
  console.log('Web Bot Auth Ed25519 self-verify:', ok ? 'PASSED' : 'FAILED');
  console.log('Signature-Agent:', signed['Signature-Agent']);
  console.log('Signature-Input:', signed['Signature-Input']);
  if (!ok) process.exit(1);
}
