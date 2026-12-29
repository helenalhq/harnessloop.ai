import {readFileSync} from 'node:fs';
import assert from 'node:assert/strict';
import vm from 'node:vm';

const loader = readFileSync('dist/assets/analytics.js', 'utf8');
const origin = 'https://harnessloop.ai';
const storage = new Map();
const tab = {
  getItem: key => storage.get(key) ?? null,
  setItem: (key, value) => storage.set(key, value),
  removeItem: key => storage.delete(key)
};
let now = Date.now();

function visit(path, referrer = '', sessionStorage = tab) {
  const location = new URL(path, origin);
  const canonical = origin + location.pathname;
  const window = {}, scripts = [], listeners = new EventTarget();
  const document = {
    referrer,
    querySelector: selector => selector === 'link[rel="canonical"]' ? {href: canonical} : null,
    createElement: tag => ({tag}),
    head: {appendChild: script => scripts.push(script.src)},
    addEventListener: listeners.addEventListener.bind(listeners)
  };
  vm.runInNewContext(loader, {window, document, location, URL, URLSearchParams, sessionStorage, Date: {now: () => now}});
  if (location.origin !== origin) {
    assert.deepEqual(scripts, []);
    assert.equal(window.va, undefined);
    return;
  }
  assert.deepEqual(scripts, ['/_vercel/insights/script.js']);
  const [[hook, filter]] = window.vaq;
  assert.equal(hook, 'beforeSend');
  const report = (type, name) => filter({type, url: location.href, payload: {name, data: {text: 'private'}}});
  function follow(href) {
    listeners.closest = () => new URL(href, origin);
    listeners.dispatchEvent(new Event('click'));
  }
  const complete = () => listeners.dispatchEvent(new Event('hl-review-complete'));
  const exercise = () => listeners.dispatchEvent(new Event('hl-exercise-complete'));
  const copy = () => listeners.dispatchEvent(new Event('hl-lfd-copy'));
  const triage = () => {
    listeners.dispatchEvent(new Event('hl-triage-run'));
    listeners.dispatchEvent(new Event('hl-triage-export'));
  };
  const received = () => listeners.dispatchEvent(new Event('hl-inquiry-received'));
  const brief = () => {
    for (const key of ['generate','combined','link','copy','excel']) listeners.dispatchEvent(new Event('hl-brief-'+key));
  };
  return {copy, triage, brief, received, view: report('pageview'), report, follow, complete, exercise, events: () =>
    Array.from(window.vaq).slice(1).map(([kind, payload]) => report(kind, payload.name))};
}

visit('http://127.0.0.1:4186/en/');
visit('https://test.vercel.app/en/');
const tags = 'utm_source=linkedin&utm_medium=social&utm_campaign=freight_email';
const entry = visit('/en/freight-email-automation/?' + tags + '&email=private&utm_content=private#private');
assert.equal(entry.view.url, origin + '/en/freight-email-automation/?' + tags);
assert.equal(entry.report('event', 'unknown'), null);
assert.equal(entry.report('identify', 'demo_complete'), null);
assert.ok(!JSON.stringify([...storage]).includes('private'));
entry.complete();
entry.follow('https://example.org/assets/sample-brief.pdf');
entry.follow('/en/contact/');
assert.equal(entry.events().length, 0);
entry.exercise();
entry.exercise();
entry.follow('/assets/import-morning-brief-en.csv');
assert.deepEqual(entry.events().map(e => e.payload.name), ['exercise_complete','template_click']);
assert.equal(entry.events()[0].payload.data.utm_campaign, 'freight_email');
assert.ok(!JSON.stringify(entry.events()).includes('private'));
const demo = visit('/en/demo/?email=private#draft', origin + '/');
assert.equal(demo.view.url, origin + '/en/demo/');
demo.complete();
demo.complete();
demo.exercise();
demo.follow('/assets/sample-brief.pdf');
demo.follow('/en/contact/#freight-assessment');
demo.follow('mailto:contact@harnessloop.ai?body=private');
assert.deepEqual(demo.events().map(e => e.payload.name), ['demo_complete','sample_click','assessment_click','email_click']);
for (const e of demo.events()) {
  assert.equal(e.url, origin + '/en/demo/');
  assert.equal(e.payload.data.language, 'en');
  assert.equal(e.payload.data.utm_campaign, 'freight_email');
  assert.ok(!JSON.stringify(e).includes('private'));
}
now += 31 * 60 * 1000;
assert.equal(demo.report('event','email_click').payload.data.utm_source, undefined);
const zh = visit('/demo/', origin + '/');
zh.follow('/assets/sample-brief-zh.pdf');
zh.follow('/contact/#freight-assessment');
assert.deepEqual(zh.events().map(e => e.payload.name), ['sample_click','assessment_click']);
assert.deepEqual({...zh.events()[0].payload.data}, {language: 'zh'});
assert.equal(storage.size, 0);
for (const [prefix, language] of [['/', 'zh'], ['/en/', 'en']]) {
  const service = visit(prefix+'agent-harness-evaluation-reliability/?email=private#private');
  service.follow(prefix+'contact/#workflow-diagnosis');
  service.follow('https://example.org/contact/#workflow-diagnosis');
  assert.deepEqual(service.events().map(e=>e.payload.name), ['diagnosis_click']);
  assert.deepEqual({...service.events()[0].payload.data},{language});
  assert.doesNotMatch(JSON.stringify(service.events()),/private/);
}
const practice = visit('/freight-email-automation/');
practice.exercise();
practice.follow('/assets/import-morning-brief-zh.csv');
assert.deepEqual(practice.events().map(e => e.payload.name), ['exercise_complete','template_click']);
assert.deepEqual({...practice.events()[0].payload.data}, {language:'zh'});
for (const bad of ['utm_source=private', 'utm_source=wechat&utm_source=partner','utm_medium=email',tags.replace('linkedin','private')]) {
  assert.equal(visit('/zh/?' + bad).view.url, origin + '/zh/');
}
for (const [prefix,language] of [['/', 'zh'],['/en/','en']]) {
  const page = visit(prefix+'last-free-day-checker/?utm_source=partner&utm_medium=referral&utm_campaign=lfd_checker&date=private');
  page.copy();
  page.copy();
  assert.deepEqual(page.events().map(e => e.payload.name), ['lfd_copy']);
  assert.deepEqual({...page.events()[0].payload.data}, {language, utm_source:'partner',utm_medium:'referral',utm_campaign:'lfd_checker'});
  assert.ok(!JSON.stringify([page.view,...page.events()]).includes('private'));
}
for (const [prefix,language] of [['/', 'zh'],['/en/','en']]) {
  const page = visit(prefix+'freight-email-triage/?utm_source=linkedin&utm_medium=social&utm_campaign=freight_triage&body=private#private');
  page.triage();
  page.triage();
  assert.deepEqual(page.events().map(e => e.payload.name), ['triage_run','triage_export']);
  for (const e of page.events()) assert.deepEqual({...e.payload.data}, {language, utm_source:'linkedin',utm_medium:'social',utm_campaign:'freight_triage'});
  assert.ok(!JSON.stringify([page.view,...page.events()]).includes('private'));
}
for(const [prefix,language] of [['/', 'zh'],['/en/','en']]){
  const page=visit(prefix+'freight-morning-brief/?utm_source=partner&utm_campaign=morning_brief&mail=private#from-checker');
  page.brief();
  page.brief();
  assert.deepEqual(page.events().map(e=>e.payload.name),['brief_generate','brief_combined','brief_link','brief_copy','brief_excel']);
  for (const e of page.events()) assert.deepEqual({...e.payload.data},{language,utm_source:'partner',utm_campaign:'morning_brief'});
  assert.doesNotMatch(JSON.stringify([page.view,...page.events()]),/private|from-checker/);
}
const blocked = {setItem() {throw Error('disabled')}};
const one = visit('/zh/?utm_source=wechat&utm_campaign=private', '', blocked);
assert.equal(one.view.url, origin + '/zh/?utm_source=wechat');
visit('/en/?' + tags);
assert.equal(visit('/en/contact/', 'https://example.com/').report('event','email_click').payload.data.utm_source, undefined);
assert.equal(storage.size, 0);
console.log('PASS: campaign allowlist, expiry, cross-page attribution, action privacy and production-only loading.');

// ChatGPT source identification is explicit, narrow, and does not carry private referrer paths.
const ai = visit('/en/ai-workflow-diagnosis/?utm_source=chatgpt.com&query=private#private', 'https://chatgpt.com/c/private');
assert.equal(ai.view.url, origin + '/en/ai-workflow-diagnosis/?utm_source=chatgpt');
ai.follow('/en/contact/#workflow-diagnosis');
assert.deepEqual({...ai.events()[0].payload.data}, {language:'en',utm_source:'chatgpt'});
const inquiry = visit('/en/contact/', origin + '/en/ai-workflow-diagnosis/');
inquiry.received();
inquiry.received();
assert.deepEqual(inquiry.events().map(e => e.payload.name), ['inquiry_received']);
assert.deepEqual({...inquiry.events()[0].payload.data}, {language:'en',utm_source:'chatgpt'});
assert.doesNotMatch(JSON.stringify([ai.view,...ai.events(),...inquiry.events(),...storage]), /private/);
const viaRef = visit('/ai-workflow-diagnosis/', 'https://chat.openai.com/c/private');
assert.equal(viaRef.view.url, origin + '/ai-workflow-diagnosis/?utm_source=chatgpt');
assert.equal(viaRef.report('event','email_click').payload.data.utm_source,'chatgpt');
assert.equal(visit('/en/?utm_source=linkedin', 'https://chatgpt.com/c/private').view.url, origin+'/en/?utm_source=linkedin');
for (const ref of ['https://chatgpt.com.evil.test/c/private', 'https://chatgpt.com@evil.test/', 'invalid', 'http://chatgpt.com/', 'https://openai.com/']) {
  const unrelated = visit('/en/ai-workflow-diagnosis/', ref);
  assert.equal(unrelated.view.url, origin+'/en/ai-workflow-diagnosis/');
  assert.equal(unrelated.report('event','email_click').payload.data.utm_source, undefined);
}
assert.equal(visit('/en/?utm_source=chatgpt.com&utm_source=chatgpt').view.url, origin+'/en/');
console.log('PASS ChatGPT canonical source, exact referrer hosts, private-path exclusion, visit-to-confirmed-inquiry attribution.');
