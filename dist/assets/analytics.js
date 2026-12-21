'use strict';

// Standard Vercel HTML integration, using the existing same-origin script policy.
(() => {
  const page = document.querySelector('link[rel="canonical"]');
  if (!page) return;
  const url = new URL(page.href);
  // A production build served locally or on a deployment alias must stay silent.
  if (url.origin !== location.origin) return;

  window.va = window.va || function () {
    (window.vaq = window.vaq || []).push(arguments);
  };
  // Each static page has a public canonical URL with no query or fragment.
  window.va('beforeSend', event => event.type === 'pageview'
    ? { ...event, url: url.origin + url.pathname }
    : null);

  const script = document.createElement('script');
  script.src = '/_vercel/insights/script.js';
  document.head.appendChild(script);
})();
