import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
import { build } from 'vite';
import react from '@vitejs/plugin-react';

const rootDir = process.cwd();
const ssrOutDir = path.join(rootDir, '.ssr-tmp');
const distHtmlPath = path.join(rootDir, 'dist', 'index.html');

async function prerender() {
  await build({
    root: rootDir,
    configFile: false,
    plugins: [react()],
    logLevel: 'warn',
    build: {
      ssr: path.join(rootDir, 'src', 'ssr-entry.jsx'),
      outDir: ssrOutDir,
      emptyOutDir: true,
      rollupOptions: {
        output: {
          entryFileNames: 'ssr-entry.mjs',
        },
      },
    },
  });

  const ssrModuleUrl = pathToFileURL(path.join(ssrOutDir, 'ssr-entry.mjs')).href;
  const { render } = await import(ssrModuleUrl);
  const ssrHtml = render();

  let html = fs.readFileSync(distHtmlPath, 'utf8');
  if (!html.includes('<div id="root"></div>')) {
    throw new Error('Could not locate empty <div id="root"></div> in dist/index.html');
  }
  html = html.replace('<div id="root"></div>', `<div id="root">${ssrHtml}</div>`);
  // Remove redundant <noscript> fallback since full SSR HTML is now inside #root
  html = html.replace(/<!-- Crawlable Static Pre-Rendering[\s\S]*?<noscript>[\s\S]*?<\/noscript>/m, '');
  fs.writeFileSync(distHtmlPath, html, 'utf8');

  fs.rmSync(ssrOutDir, { recursive: true, force: true });
  console.log(`Pre-rendered SSR HTML into dist/index.html (${ssrHtml.length} chars, total ${(Buffer.byteLength(html) / 1024).toFixed(2)} kB).`);
}

prerender().catch((err) => {
  fs.rmSync(ssrOutDir, { recursive: true, force: true });
  console.error(err);
  process.exit(1);
});
