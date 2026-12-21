// Render the same localized component the homepage uses, without a web server.
const {chromium} = require('playwright');
const {execFileSync} = require('node:child_process');
const {readFileSync} = require('node:fs');
const path = require('node:path');
const root = path.resolve(__dirname, '..');
const assets = path.join(root, 'dist', 'assets');
const read = file => readFileSync(path.join(assets, file));
const styles = ['style', 'site', 'architecture'].map(name => read(name+'.css')).join('\n');
const diagrams = JSON.parse(execFileSync('python3', ['-c',
  "from architecture import architecture; import json; print(json.dumps({lang: architecture(lang) for lang in ('zh', 'en')}))"
], {cwd:root}));

function sheet(lang, diagram) {
  const html = `<!doctype html><html lang="${lang}"><meta charset="utf-8"><style>
    ${styles}
    body { min-height:100vh; display:grid; align-content:center; }
    .hl-studio .architecture { width:1280px; max-width:none; padding:0; margin:auto; }
    .arch-heading .arch-download { display:none; }
    .arch-heading .arch-intro { grid-column:1/-1; max-width:100%; font-size:20px; }
    .arch-heading #arch-title { font-size:54px; grid-column:1/-1; }
    .arch-heading::after { content:"harnessloop.ai"; grid-area:1/2; color:var(--muted); font-size:19px; font-weight:550; }
    .arch-heading .arch-kicker { font-size:16px; }
    .arch-label { font-size:.94rem; }
    .arch-port strong { font-size:21px; }
    .arch-port small { font-size:16px; }
    .arch-figure figcaption, .arch-figure figcaption strong { font-size:17px; }
  </style><body class="hl-studio">${diagram}</body></html>`;
  return html.replaceAll('/assets/fonts/instrument-sans-latin.woff2', 'data:font/woff2;base64,'+read('fonts/instrument-sans-latin.woff2').toString('base64'))
    .replaceAll('/assets/favicon.svg', 'data:image/svg+xml;base64,'+read('favicon.svg').toString('base64'))
    .replaceAll('/assets/workstation.webp', 'data:image/webp;base64,'+read('workstation.webp').toString('base64'));
}

(async()=>{
  const browser = await chromium.launch({channel:'chrome', headless:true});
  try {
    const page = await browser.newPage({viewport:{width:1440,height:810}, deviceScaleFactor:2, reducedMotion:'reduce'});
    for (const [lang, diagram] of Object.entries(diagrams)) {
      await page.setContent(sheet(lang, diagram));
      await page.evaluate(async()=>{
        await document.fonts.ready;
        await document.querySelector('.arch-device img').decode();
        if (document.body.scrollHeight > innerHeight || document.body.scrollWidth > innerWidth)
          throw Error('Diagram exceeds the slide size');
      });
      await page.screenshot({path:path.join(assets, `harnessloop-architecture-${lang}.png`)});
    }
  } finally { await browser.close(); }
})();
