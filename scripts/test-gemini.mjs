#!/usr/bin/env node
/**
 * Gemini API Verification Script
 * Reads GEMINI_API_KEY from process.env or local gitignored .dev.vars.
 */

import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

function loadGeminiKey() {
  if (process.env.GEMINI_API_KEY) return process.env.GEMINI_API_KEY.trim();
  const devVars = path.resolve(__dirname, '../.dev.vars');
  if (fs.existsSync(devVars)) {
    const lines = fs.readFileSync(devVars, 'utf8').split(/\r?\n/);
    for (const ln of lines) {
      const m = ln.match(/^GEMINI_API_KEY\s*=\s*(.+)$/);
      if (m) return m[1].trim().replace(/^["']|["']$/g, '');
    }
  }
  return '';
}

async function main() {
  const apiKey = loadGeminiKey();
  if (!apiKey) {
    console.log('GEMINI_API_KEY not found in env or .dev.vars; skipping live Gemini API test.');
    process.exit(0);
  }

  const prompt = process.argv.slice(2).join(' ') || 'Summarize Rohan Ekam Balewadi 2, 3, and 4 BHK starting prices in one concise bullet list.';
  const endpoint = `https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent?key=${encodeURIComponent(apiKey)}`;

  const res = await fetch(endpoint, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      contents: [{ role: 'user', parts: [{ text: prompt }] }],
      generationConfig: { temperature: 0.2, maxOutputTokens: 200 },
    }),
  });

  const data = await res.json();
  if (!res.ok) {
    console.error(`Gemini API returned ${res.status}:`, data?.error?.message || JSON.stringify(data));
    process.exit(1);
  }

  const reply = data?.candidates?.[0]?.content?.parts?.map((p) => p.text || '').join('').trim();
  console.log('Gemini API (gemini-3.5-flash-lite) OK:\n', reply);
}

main().catch((err) => {
  console.error('Gemini API check failed:', err.message);
  process.exit(1);
});
