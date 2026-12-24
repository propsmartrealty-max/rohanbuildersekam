/**
 * Cloudflare Pages Edge Middleware — Enterprise Google Indexing & Canonical Enforcement
 *
 * Guarantees at the CDN edge for every request:
 * 1. Staging / Preview (*.pages.dev) strict noindex, nofollow + no-store.
 * 2. 301 Apex HTTPS canonicalization (www -> apex, http -> https, trailing slash -> clean, .html -> clean, uppercase -> lowercase).
 * 3. Dynamic HTTP Link: <canonical>; rel="canonical" & X-Robots-Tag headers on all HTML routes (eliminates _headers 100-rule ceiling).
 * 4. Strict 404 X-Robots-Tag: noindex, follow to prevent Soft-404 indexing.
 */

const CANONICAL_ORIGIN = 'https://rohanbuildersekam.com';
const CANONICAL_HOST = 'rohanbuildersekam.com';

const STATIC_EXT_RE =
  /\.(?:js|mjs|css|webp|png|jpg|jpeg|gif|svg|ico|woff2?|ttf|eot|xml|txt|json|yaml|yml|webmanifest|pdf|mp4|webm|map)$/i;

const NOINDEX_PATHS = new Set(['/404', '/404.html', '/mcp']);

const TRACKING_PARAMS = [
  'utm_source',
  'utm_medium',
  'utm_campaign',
  'utm_term',
  'utm_content',
  'fbclid',
  'gclid',
  'msclkid',
  'mc_cid',
  'mc_eid',
  '_ga',
];

function normalizeHtmlPath(pathname) {
  let clean = pathname.replace(/\/{2,}/g, '/');
  if (clean === '/index.html' || clean === '/index' || clean === '/home' || clean === '/home.html') {
    return '/';
  }
  if (clean.endsWith('/index.html')) {
    clean = clean.slice(0, -11) || '/';
  } else if (clean.endsWith('/index')) {
    clean = clean.slice(0, -6) || '/';
  }
  if (clean.length > 1 && clean.endsWith('/')) {
    clean = clean.slice(0, -1);
  }
  if (clean.endsWith('.html') && clean !== '/404.html') {
    clean = clean.slice(0, -5) || '/';
  }
  if (!clean.startsWith('/89ee1144bc371c5c322b749de98dd2b5')) {
    clean = clean.toLowerCase();
  }
  return clean || '/';
}

function decodeHtmlEntities(str) {
  return str
    .replace(/&amp;/g, '&')
    .replace(/&lt;/g, '<')
    .replace(/&gt;/g, '>')
    .replace(/&quot;/g, '"')
    .replace(/&#39;|&apos;/g, "'")
    .replace(/&nbsp;/g, ' ')
    .replace(/&rsquo;|&lsquo;/g, "'")
    .replace(/&rdquo;|&ldquo;/g, '"')
    .replace(/&ndash;/g, '-')
    .replace(/&mdash;/g, '—')
    .replace(/&bull;/g, '•')
    .replace(/&rarr;/g, '→')
    .replace(/&lsaquo;/g, '‹')
    .replace(/&rsaquo;/g, '›')
    .replace(/&#8377;/g, '₹')
    .replace(/&#(\d+);/g, (_, n) => String.fromCharCode(Number(n)));
}

function htmlToMarkdown(html, canonicalUrl) {
  const titleMatch = html.match(/<title[^>]*>([\s\S]*?)<\/title>/i);
  const descMatch = html.match(/<meta\s+name=["']description["']\s+content=["']([^"']*)["']/i);
  const title = titleMatch ? decodeHtmlEntities(titleMatch[1].replace(/\s+/g, ' ').trim()) : 'Rohan Ekam Balewadi';
  const desc = descMatch ? decodeHtmlEntities(descMatch[1].replace(/\s+/g, ' ').trim()) : '';

  const mainMatch = html.match(/<main\b[^>]*>([\s\S]*?)<\/main>/i) || html.match(/<body\b[^>]*>([\s\S]*?)<\/body>/i);
  let content = mainMatch ? mainMatch[1] : html;

  content = content
    .replace(/<script\b[^>]*>[\s\S]*?<\/script>/gi, '')
    .replace(/<style\b[^>]*>[\s\S]*?<\/style>/gi, '')
    .replace(/<noscript\b[^>]*>[\s\S]*?<\/noscript>/gi, '')
    .replace(/<svg\b[^>]*>[\s\S]*?<\/svg>/gi, '')
    .replace(/<form\b[^>]*>[\s\S]*?<\/form>/gi, '')
    .replace(/<aside\b[^>]*>[\s\S]*?<\/aside>/gi, '')
    .replace(/<footer\b[^>]*>[\s\S]*?<\/footer>/gi, '')
    .replace(/<nav\b[^>]*class=["'][^"']*breadcrumb[^"']*["'][^>]*>[\s\S]*?<\/nav>/gi, '');

  // Convert links before stripping tags
  content = content.replace(/<a\b[^>]*href=["']([^"']+)["'][^>]*>([\s\S]*?)<\/a>/gi, (_, href, text) => {
    const cleanText = text.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
    if (!cleanText) return '';
    const absHref = href.startsWith('/') ? `${CANONICAL_ORIGIN}${href}` : href;
    return `[${cleanText}](${absHref})`;
  });

  // Convert headings, list items, table cells, paragraphs
  content = content
    .replace(/<h1\b[^>]*>([\s\S]*?)<\/h1>/gi, '\n\n# $1\n\n')
    .replace(/<h2\b[^>]*>([\s\S]*?)<\/h2>/gi, '\n\n## $1\n\n')
    .replace(/<h3\b[^>]*>([\s\S]*?)<\/h3>/gi, '\n\n### $1\n\n')
    .replace(/<h4\b[^>]*>([\s\S]*?)<\/h4>/gi, '\n\n#### $1\n\n')
    .replace(/<(?:strong|b)\b[^>]*>([\s\S]*?)<\/(?:strong|b)>/gi, '**$1**')
    .replace(/<(?:em|i)\b[^>]*>([\s\S]*?)<\/(?:em|i)>/gi, '*$1*')
    .replace(/<li\b[^>]*>([\s\S]*?)<\/li>/gi, '\n- $1')
    .replace(/<tr\b[^>]*>([\s\S]*?)<\/tr>/gi, (_, row) => {
      const cells = [...row.matchAll(/<t[hd]\b[^>]*>([\s\S]*?)<\/t[hd]>/gi)].map((m) =>
        m[1].replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim()
      );
      return cells.length ? `\n| ${cells.join(' | ')} |` : '';
    })
    .replace(/<br\s*\/?>/gi, '\n')
    .replace(/<\/(?:p|div|section|article|blockquote|table|ul|ol)>/gi, '\n\n')
    .replace(/<[^>]+>/g, ' ');

  content = decodeHtmlEntities(content)
    .replace(/[ \t]+\n/g, '\n')
    .replace(/\n[ \t]+/g, '\n')
    .replace(/[ \t]{2,}/g, ' ')
    .replace(/\n{3,}/g, '\n\n')
    .trim();

  const header = [
    '---',
    `title: "${title.replace(/"/g, '\\"')}"`,
    desc ? `description: "${desc.replace(/"/g, '\\"')}"` : null,
    `canonical: ${canonicalUrl}`,
    `search: ${CANONICAL_ORIGIN}/api/search?q={searchTerms}`,
    `source: ${CANONICAL_ORIGIN}/llms.txt`,
    '---',
    '',
  ]
    .filter((l) => l !== null)
    .join('\n');

  return `${header}${content}\n`;
}

export async function onRequest(context) {
  const { request, next } = context;
  const url = new URL(request.url);
  const host = url.hostname.toLowerCase();
  const isPreviewHost = host !== CANONICAL_HOST && host !== `www.${CANONICAL_HOST}`;

  // 1. Canonicalize apex host, HTTPS protocol, and clean HTML URLs with 301
  // Skip API, MCP, and well-known machine endpoints from HTML path normalization
  const isMachineEndpoint =
    url.pathname.startsWith('/api/') ||
    url.pathname === '/mcp' ||
    url.pathname.startsWith('/.well-known/');

  if (!isPreviewHost && !isMachineEndpoint && (request.method === 'GET' || request.method === 'HEAD')) {
    const isStaticAsset = STATIC_EXT_RE.test(url.pathname) && !url.pathname.endsWith('.html');
    const targetPath = isStaticAsset ? url.pathname : normalizeHtmlPath(url.pathname);

    if (url.protocol === 'http:' || host === `www.${CANONICAL_HOST}` || targetPath !== url.pathname) {
      const redirectUrl = new URL(CANONICAL_ORIGIN + targetPath + url.search);
      return Response.redirect(redirectUrl.toString(), 301);
    }
  }

  const response = await next();

  // Clone headers so edge directives can be attached cleanly
  const headers = new Headers(response.headers);
  const contentType = (headers.get('content-type') || '').toLowerCase();
  const isHtml = contentType.includes('text/html');

  // 2. Hard preview / staging protection
  if (isPreviewHost) {
    headers.set('X-Robots-Tag', 'noindex, nofollow');
    if (isHtml) {
      headers.set('Cache-Control', 'private, no-store');
    }
    return new Response(response.body, {
      status: response.status,
      statusText: response.statusText,
      headers,
    });
  }

  // 3. Enforce 404, internal endpoint, and machine endpoint noindex
  if (response.status === 404 || response.status >= 500 || NOINDEX_PATHS.has(url.pathname) || isMachineEndpoint) {
    headers.set('X-Robots-Tag', response.status === 404 || url.pathname.startsWith('/404') ? 'noindex, follow' : 'noindex, nofollow');
    return new Response(response.body, {
      status: response.status,
      statusText: response.statusText,
      headers,
    });
  }

  // 4. Attach enterprise Google indexing HTTP headers on 200 HTML responses
  if (isHtml && response.status === 200) {
    const cleanPath = normalizeHtmlPath(url.pathname);
    const canonicalUrl = `${CANONICAL_ORIGIN}${cleanPath}`;

    // Strip known tracking params from canonical if present
    const canonicalObj = new URL(canonicalUrl);
    for (const p of TRACKING_PARAMS) {
      canonicalObj.searchParams.delete(p);
    }

    headers.set(
      'Link',
      [
        `<${canonicalObj.toString()}>; rel="canonical"`,
        `<${CANONICAL_ORIGIN}/sitemap.xml>; rel="sitemap"; type="application/xml"`,
        `<${CANONICAL_ORIGIN}/feed.xml>; rel="alternate"; type="application/rss+xml"`,
        `<${CANONICAL_ORIGIN}/feed.json>; rel="alternate"; type="application/feed+json"`,
        `<${CANONICAL_ORIGIN}/llms.txt>; rel="describedby"; type="text/markdown"`,
        `<${CANONICAL_ORIGIN}/.well-known/agent-card.json>; rel="agent"; type="application/json"`,
        `<${CANONICAL_ORIGIN}/.well-known/agent-skills/index.json>; rel="agent-skills"; type="application/json"`,
        `<${CANONICAL_ORIGIN}/.well-known/mcp/server-card.json>; rel="mcp-server-card"; type="application/json"`,
        `<${CANONICAL_ORIGIN}/.well-known/http-message-signatures-directory>; rel="http-message-signatures-directory"; type="application/http-message-signatures-directory+json"`,
        `<${CANONICAL_ORIGIN}/.well-known/api-catalog>; rel="api-catalog"; type="application/linkset+json"`,
        `<${CANONICAL_ORIGIN}/.well-known/openapi.yaml>; rel="service-desc"; type="application/yaml"`,
      ].join(', ')
    );
    headers.set('X-Robots-Tag', 'index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1');
    headers.set('Content-Signal', 'ai-train=yes, search=yes, ai-input=yes');
    headers.set('Content-Language', 'en-IN');
    headers.set('Vary', 'Accept, Accept-Encoding');

    // 5. Markdown for Agents (Accept: text/markdown content negotiation)
    const acceptHeader = (request.headers.get('Accept') || '').toLowerCase();
    if (acceptHeader.includes('text/markdown') && !isMachineEndpoint) {
      const html = await response.text();
      const markdown = htmlToMarkdown(html, canonicalObj.toString());
      headers.set('Content-Type', 'text/markdown; charset=utf-8');
      headers.set('X-Markdown-Tokens', String(Math.ceil(markdown.length / 4)));
      headers.delete('Content-Length');
      return new Response(request.method === 'HEAD' ? null : markdown, {
        status: 200,
        headers,
      });
    }
  }

  return new Response(response.body, {
    status: response.status,
    statusText: response.statusText,
    headers,
  });
}
