'use strict';

// Standard Vercel HTML integration, using the existing same-origin script policy.
(() => {
  const page = document.querySelector('link[rel="canonical"]');
  if (!page) return;
  const url = new URL(page.href);
  // A production build served locally or on a deployment alias must stay silent.
  if (url.origin !== location.origin || url.origin !== 'https://harnessloop.ai') return;

  // Accept only public campaign codes, including when reading back tab storage.
  const allowed = {
    utm_source: ['linkedin', 'wechat', 'reddit', 'partner', 'newsletter', 'chatgpt'],
    utm_medium: ['social', 'community', 'referral', 'email'],
    utm_campaign: ['freight_email', 'freight_exceptions', 'freight_brief', 'freight_demo', 'lfd_checker', 'freight_triage', 'morning_brief']
  };
  function campaignCodes(params) {
    const codes = {};
    for (const [key, choices] of Object.entries(allowed)) {
      const values = params.getAll(key);
      if (values.length !== 1) continue;
      const value = key === 'utm_source' && values[0] === 'chatgpt.com' ? 'chatgpt' : values[0];
      if (choices.includes(value)) codes[key] = value;
    }
    return codes.utm_source ? codes : {};
  }
  const params = new URL(location.href).searchParams;
  const landing = campaignCodes(params);
  // Exact HTTPS referring sites only; never retain or send the referral path,
  // conversation identifier or other parameters. Valid explicit campaigns win.
  if (!landing.utm_source) {
    try {
      const referrer = new URL(document.referrer);
      if (referrer.protocol === 'https:' && !referrer.username && !referrer.password &&
          ['chatgpt.com', 'www.chatgpt.com', 'chat.openai.com'].includes(referrer.hostname)) landing.utm_source = 'chatgpt';
    } catch { /* Empty or malformed referrers cannot identify a source. */ }
  }
  const canonical = url.origin + url.pathname;
  const reported = new URL(canonical);
  for (const [key, value] of Object.entries(landing)) reported.searchParams.set(key, value);

  // Only the landing page gets UTMs. Carry the codes to actions on subsequent
  // internal pages in this tab, without decorating links or identifying visitors.
  const storageKey = 'hl_campaign';
  const lifetime = 30 * 60 * 1000;
  function attribution() {
    const current = {codes: landing, expires: Date.now() + lifetime};
    try {
      if (landing.utm_source) {
        sessionStorage.setItem(storageKey, JSON.stringify(current));
      } else {
        if (!Object.keys(allowed).some(key => params.has(key)) &&
            document.referrer.startsWith(url.origin + '/')) {
          const stored = JSON.parse(sessionStorage.getItem(storageKey));
          if (stored?.expires > Date.now() && stored.expires <= current.expires) {
            return {codes: campaignCodes(new URLSearchParams(stored.codes)), expires: stored.expires};
          }
        }
        sessionStorage.removeItem(storageKey);
      }
    } catch {
      // Tab storage may be disabled. The landing page still has its own codes.
    }
    return current;
  }
  const campaign = attribution();
  const actions = new Set(['demo_complete', 'exercise_complete', 'template_click', 'lfd_copy', 'triage_run', 'triage_export',
    'sample_click', 'assessment_click', 'diagnosis_click', 'email_click', 'inquiry_received', 'brief_generate', 'brief_combined', 'brief_link', 'brief_copy', 'brief_excel']);

  window.va = window.va || function () {
    (window.vaq = window.vaq || []).push(arguments);
  };
  window.va('beforeSend', event => {
    if (event.type === 'pageview') return {type: 'pageview', url: reported.href};
    const name = event.payload?.name;
    if (event.type !== 'event' || !actions.has(name)) return null;
    // Rebuild from known fields, never forward link text, mailto bodies or draft contents.
    const data = {language: url.pathname.startsWith('/en/') ? 'en' : 'zh'};
    if (Date.now() < campaign.expires) Object.assign(data, campaign.codes);
    return {type: 'event', url: canonical, payload: {name, data}};
  });

  function track(name) {
    window.va('event', {name});
  }
  document.addEventListener('click', event => {
    if (event.defaultPrevented) return;
    const link = event.target.closest('a[href]');
    if (!link) return;
    if (link.protocol === 'mailto:' && link.pathname === 'contact@harnessloop.ai') {
      track('email_click');
    } else if (link.origin === url.origin) {
      if (['/assets/import-morning-brief-en.csv', '/assets/import-morning-brief-zh.csv'].includes(link.pathname)) {
        track('template_click');
      } else if (['/assets/sample-brief.pdf', '/assets/sample-brief-zh.pdf'].includes(link.pathname)) {
        track('sample_click');
      } else if (['/contact/', '/en/contact/'].includes(link.pathname) && link.hash === '#freight-assessment') {
        track('assessment_click');
      } else if (['/contact/', '/en/contact/'].includes(link.pathname) && link.hash === '#workflow-diagnosis') {
        track('diagnosis_click');
      }
    }
  });
  if (['/contact/', '/en/contact/'].includes(url.pathname)) {
    document.addEventListener('hl-inquiry-received', () => track('inquiry_received'), {once: true});
  }
  if (['/demo/', '/en/demo/'].includes(url.pathname)) {
    document.addEventListener('hl-review-complete', () => track('demo_complete'), {once: true});
  }
  if (['/freight-email-automation/', '/en/freight-email-automation/'].includes(url.pathname)) {
    document.addEventListener('hl-exercise-complete', () => track('exercise_complete'), {once: true});
  }

  if (['/last-free-day-checker/', '/en/last-free-day-checker/'].includes(url.pathname)) {
    document.addEventListener('hl-lfd-copy', () => track('lfd_copy'), {once: true});
  }

  if (['/freight-email-triage/', '/en/freight-email-triage/'].includes(url.pathname)) {
    document.addEventListener('hl-triage-run', () => track('triage_run'), {once: true});
    document.addEventListener('hl-triage-export', () => track('triage_export'), {once: true});
  }

  if (['/freight-morning-brief/', '/en/freight-morning-brief/'].includes(url.pathname)) {
    for (const action of ['generate','combined','link','copy','excel']) {
      document.addEventListener('hl-brief-'+action, () => track('brief_'+action), {once: true});
    }
  }
  const script = document.createElement('script');
  script.src = '/_vercel/insights/script.js';
  document.head.appendChild(script);
})();
