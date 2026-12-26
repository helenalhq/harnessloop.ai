import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {calendarDate, review, releases} from './dist/assets/lfd-rules.mjs';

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
for(const key of releases){
  assert.equal(check({...pending,source:'notice',[key]:'hold'}).state,'hold');
  assert.equal(check({[key]:'hold',pickup:'2028-03-02'}).state,'hold');
}
assert.deepEqual(check({carrier:'hold',customs:'hold'}).blocked,['carrier','customs']);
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
}
console.log('PASS LFD: calendar boundaries, conflicting sources, clearances, scheduling, bilingual links and free tool metadata');
