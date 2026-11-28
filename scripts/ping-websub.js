#!/usr/bin/env node

/**
 * Google WebSub (PubSubHubbub) Real-Time Feed Notifier
 * Alerts Google's official WebSub hub immediately whenever feed.xml or sitemap.xml updates.
 */

const HUB_URL = 'https://pubsubhubbub.appspot.com/';
const FEED_URL = 'https://rohanbuildersekam.com/feed.xml';

async function notifyWebSub() {
  const body = new URLSearchParams({
    'hub.mode': 'publish',
    'hub.url': FEED_URL,
  });

  console.log(`Publishing real-time WebSub ping to ${HUB_URL} for ${FEED_URL}...`);
  const res = await fetch(HUB_URL, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/x-www-form-urlencoded',
    },
    body: body.toString(),
  });

  const text = await res.text();
  console.log(`WebSub status: ${res.status} ${res.statusText}${text ? ` — ${text}` : ''}`);
  if (res.status < 200 || res.status >= 300) {
    process.exit(1);
  }
}

notifyWebSub().catch((err) => {
  console.error('WebSub notification failed:', err);
  process.exit(1);
});
