import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {runInNewContext} from 'node:vm';
import {calendarDate, review, releases, updateField} from './dist/assets/lfd-rules.mjs';

const ok = {review:'2028-02-28', original:'2028-03-01', pickup:'2028-02-29',
  source:'original', carrier:'clear', customs:'clear', terminal:'clear', slot:'booked'};
const check = values => review({...ok,...values});
for (const invalid of [undefined, '', '2027-02-29','2026-04-31','2026-02-00','10000-01-01']) {
  assert.equal(calendarDate(invalid), null);
}
assert.equal(check({}).days, 2);
assert.equal(check({}).gap, 1);
assert.equal(check({}).state,'review');
assert.equal(check({review:'2027-03-14',original:'2027-03-15'}).days,1);
assert.equal(check({review:'2026-12-31',original:'2027-01-01'}).days,1);
assert.equal(check({pickup:ok.original}).state,'cutoff');
assert.equal(check({pickup:ok.review,original:ok.review}).state,'cutoff');
assert.equal(check({pickup:'2028-03-02'}).state,'late');
assert.equal(check({review:'2028-03-02'}).state,'expired');
assert.equal(check({pickup:'2028-02-12'}).pastPickup,true);
for(const field of [...releases,'review','source','pickup','original','slot']){
  assert.equal(check({[field]:''}).state,'incomplete',field);
}
assert.equal(check({slot:'exempt'}).state,'review');
assert.equal(check({slot:'needed'}).state,'incomplete');
const pending = {notice:'2028-03-08',source:'unknown'};
assert.equal(check(pending).conflict,true);
assert.equal(check(pending).days,null);
assert.equal(check(pending).gap,null);
assert.equal(check({notice:ok.original,source:'unknown'}).confirmed,null);
assert.equal(check({notice:pending.notice}).days,2);
assert.equal(check({...pending,source:'notice'}).days,9);
assert.equal(check({notice:ok.review,source:'notice'}).state,'late');
assert.equal(check({source:'notice'}).state,'incomplete');
// Changing pickup dates must not silently keep a booking for the previous date.
const moved = {...ok, pickup:'2028-03-02'};
assert.equal(review(moved).state,'late');
assert.equal(updateField(moved,'pickup',ok.pickup),moved);
assert.equal(moved.slot,'unknown');
assert.equal(review(moved).state,'incomplete');
assert.equal(review(updateField(moved,'slot','booked')).state,'review');
assert.equal(updateField({...ok},'pickup',ok.pickup).slot,'booked');
assert.equal(updateField({...ok},'pickup','').slot,'unknown');
for (const key of ['original','notice']) {
  assert.equal(updateField({...ok},key,'2028-03-10').source,'unknown');
}
// Estimates that have passed need attention even before the applicable LFD is known.
const estimates = {source:'unknown',original:'2028-02-25',notice:'2028-02-27'};
assert.equal(check(estimates).unconfirmedPast,true);
assert.equal(check(estimates).state,'incomplete');
assert.equal(check({...estimates,review:''}).unconfirmedPast,false);
assert.equal(check({...estimates,source:'notice'}).unconfirmedPast,false);
assert.equal(check(pending).unconfirmedPast,false);
assert.equal(check({...estimates,carrier:'hold'}).state,'hold');
for(const key of releases){
  assert.equal(check({...pending,source:'notice',[key]:'hold'}).state,'hold');
  assert.equal(check({[key]:'hold',pickup:'2028-03-02'}).state,'hold');
}
assert.deepEqual(check({carrier:'hold',customs:'hold'}).blocked,['carrier','customs']);

// Exercise the actual edit handlers and one-time tab handoff with a minimal browser.
function checker(lang) {
  const origin = 'https://harnessloop.ai';
  const nodes = new Map();
  const by = name => {
    if (!nodes.has(name)) nodes.set(name,{
      dataset:{field:name}, validity:{valid:true}, labels:[{querySelector:()=>({textContent:name})}],
      querySelector:()=>by('child'), addEventListener(type,fn){this[type]=fn;},
      replaceChildren(){}, append(){}, focus(){}, select(){}, setAttribute(){}
    });
    return nodes.get(name);
  };
  const fields = ['review','original','notice','pickup','source',...releases,'slot'].map(by);
  for (const key of ['source',...releases,'slot']) {
    by(key).options = ['unknown','original','notice','clear','hold','booked','needed','exempt']
      .map(value=>({value,textContent:value}));
  }
  const document = {documentElement:{lang},querySelectorAll:()=>fields,createElement:()=>({dataset:{}}),
    getElementById:id=>by(id.slice(4))};
  const sent = [];
  const brief = {postMessage:(payload,target)=>sent.push({payload,target})};
  const window = {open(url){this.url=url;return brief;}, addEventListener(key,fn){this[key]=fn;},
    removeEventListener(key,fn){assert.equal(this[key],fn);delete this[key];}};
  const js = readFileSync('dist/assets/lfd-checker.js','utf8').replace(/^import .*$/m,'');
  runInNewContext(js,{document,window,location:{origin},setTimeout,clearTimeout,calendarDate,releases,review,updateField});
  const edit = (name,value) => {by(name).value=value;by(name).input();};
  return {by,edit,window,sent,ready:{source:brief,origin,data:{type:'hl-brief-ready'}}};
}

for(const prefix of ['/','/en/']){
  const path = prefix + 'last-free-day-checker/';
  const html = readFileSync('dist'+path+'index.html','utf8');
  assert.ok(html.includes('<noscript>') && html.includes('id="lfd-app" hidden'));
  assert.equal((html.match(/data-field=/g)||[]).length,9);
  assert.doesNotMatch(html,/<form|type="submit"/);
  assert.ok(html.includes('type="module" src="/assets/lfd-checker.js"'));
  const app = JSON.parse(html.match(/application\/ld\+json">(.+?)<\/script>/)[1])['@graph'][2].mainEntity;
  assert.equal(app['@type'],'WebApplication');
  assert.equal(app.offers.price,0);
  assert.ok(app.isAccessibleForFree && app.url === 'https://harnessloop.ai'+path);
  for(const page of [prefix==='/'?'/zh/':'/en/',prefix+'freight-assistant/',prefix+'freight-email-automation/',prefix+'shipment-exception-management/']){
    assert.ok(readFileSync('dist'+page+'index.html','utf8').includes('href="'+path+'"'),page);
  }
  const {by,edit,window,sent,ready} = checker(prefix==='/'?'zh':'en');
  const share = () => by('brief').onclick();
  share();
  assert.equal(window.url,undefined);
  edit('container','mscu 123456 7');
  edit('pickup','2028-02-29');
  edit('slot','booked');
  edit('pickup','2028-02-28');
  assert.equal(by('slot').value,'unknown');
  for(const action of ['copy','ask']) {
    await by(action).onclick();
    assert.match(by('fallback').value,/MSCU1234567/,'include the ID in both copy formats');
  }
  by('sample').onclick();
  share();
  assert.equal(window.url,undefined);
  by('sample').onclick();
  by('b').onclick();
  share();
  assert.equal(window.url,prefix+'freight-morning-brief/#from-checker');
  window.message({...ready,source:{}});
  window.message({...ready,origin:'https://example.com'});
  window.message({...ready,data:{type:'other'}});
  assert.equal(sent.length,0);
  window.message(ready);
  assert.equal(window.message,undefined);
  assert.equal(sent[0].target,ready.origin);
  assert.equal(sent[0].payload.type,'hl-lfd-rows');
  assert.equal(sent[0].payload.rows.length,1,'omit untouched container B');
  assert.equal(sent[0].payload.rows[0].container,'MSCU1234567');
  assert.equal(sent[0].payload.rows[0].slot,'unknown');
  edit('container','MSCU1234567');
  assert.equal(by('brief').disabled,true,'block duplicate container IDs');
  edit('container','BOX-B');
  share();
  edit('carrier','hold');
  assert.equal(window.message,undefined,'cancel stale transfer on edits');
  share();
  window.message(ready);
  assert.equal(sent[1].payload.rows.length,2);
  assert.equal(sent[1].payload.rows[1].carrier,'hold');
  by('a').onclick();
  window.confirm=()=>true;
  by('clear').onclick();
  share();
  window.message(ready);
  assert.equal(sent[2].payload.rows.length,1);
  assert.equal(sent[2].payload.rows[0].checker,2,'preserve label B if A is empty');
  window.open=()=>null;
  share();
  assert.equal(window.message,undefined);
  assert.match(by('feedback').textContent,/pop-ups|新标签页/);
}
console.log('PASS LFD: dates, clearances, changed pickups, bilingual free tools and private handoff to the morning brief');
