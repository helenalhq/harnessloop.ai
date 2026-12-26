import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {ledger, triage} from './dist/assets/triage-rules.mjs';

const sheet = [
  'Booking,B/L,Container,Job ID',
  'BK-20431,BL-031,BOX-A,JOB-001',
  'BK-20431,BL-031,BOX-B,JOB-001',
  'BK-20432,BL-032,BOX-C,JOB-002',
].join('\n');
const one = (mail, rows=sheet) => triage(mail,rows)[0];
const kinds = mail => one(mail).evidence.map(e=>e.type);
for(const [topic,zh,en] of [
  ['booking','请订舱','New booking'], ['schedule','船期延误','Updated ETA'],
  ['pickup','预约提柜','Pick-up appointment'], ['free','免堆截止日','Last free day'],
  ['release','海关是否放行','Customs hold?'], ['quote','请报价','Rate request'],
  ['documents','提单草稿','Draft B/L'], ['payment','请核实发票','Invoice paid'],
]){
  for(const message of [zh,en]) assert.deepEqual(kinds(message),[topic],message);
}
assert.deepEqual(kinds('ETA changed. 询问是否已放行，LFD 有变化吗？'),['release','free','schedule']);
assert.deepEqual(kinds('Please confirm receipt.'),[]);
assert.deepEqual(kinds('Please hold the rate for BKG6602 until Friday.'),['quote']);
assert.deepEqual(kinds('Can you hold our ocean freight rates?'),['quote']);
assert.deepEqual(kinds('请保价至周五。'),['quote']);
assert.deepEqual(kinds('Please hold the rate. A customs hold remains.'),['release','quote']);
assert.deepEqual(kinds('Carrier hold on BOX-B'),['release']);

// A master reference cannot silently disappear from the conflict check.
const jobs = [
  'Booking,B/L,Container,Job ID',
  'BKG6601,20000001,MSCU1234567,J-100',
  'BKG6601,20000001,MSCU7654321,J-100',
  'BKG6602,20000002,MSCU3333333,J-200',
].join('\n');
for (const label of ['主单号','主提单号','分单号','分提单号','提单号','MBL No.','H/B/L #','Master B/L','House Bill of Lading',
  '主单号（MBL）：','分提单号为','主单号是','House B/L number is']) {
  assert.equal(one('订舱号 BKG6602，'+label+' 20000001，请核实到港时间',jobs).status,'conflict',label);
}
const masters = 'Booking,MBL,HBL,Container\nBK-001,123456,654321,BOX-A\nBK-002,654321,123456,BOX-B';
for (const format of [masters, masters.replace('MBL,HBL','主单号,分提单号'), masters.replace('MBL,HBL','Master B/L,House Bill of Lading'),
  masters.replace('MBL,HBL','主单号（MBL）,HBL (分单号)')]){
  const r = one('M/B/L 123456，分单号 654321',format);
  assert.deepEqual(r.refs,[{kind:'mbl',value:'123456'},{kind:'hbl',value:'654321'}]);
  assert.equal(r.status,'candidate');
  assert.equal(r.rows[0].container,'BOX-A');
  assert.equal(one('B/L: 123456',format).status,'multiple');
  assert.equal(one('主单号 123456，HBL 123456',format).status,'conflict');
}
assert.equal(one('MBL 123456','HBL\n123456').status,'unknown');
assert.equal(one('HBL 123456','MBL,B/L\n444555,123456').status,'unknown');
assert.equal(one('主单号 123456','B/L\n123456').status,'candidate');
assert.equal(one('BKG6601，分单号 555555',jobs).status,'conflict');
const twoBoxes = '提单号 20000001 下两只柜 MSCU1234567、MSCU7654321 的免堆截止日均延至周五';
assert.equal(one(twoBoxes,jobs).status,'group');
assert.deepEqual(one(twoBoxes,jobs).rows.map(r=>r.line),[2,3]);
assert.equal(one('提单号 20000001',jobs).status,'multiple');
assert.equal(one('BL-031 BOX-A BOX-B').status,'group');
assert.equal(one('BOX-A BOX-B').status,'group');
assert.equal(one('BOX-A BOX-B BOX-C').status,'conflict');
assert.equal(one('BOX-A BOX-B BOX-D').status,'conflict');
assert.equal(one('BOX-A BOX-B BL-032').status,'conflict');
assert.equal(one('BOX-A BOX-B','Container\nBOX-A\nBOX-B').status,'conflict');
assert.equal(one('BOX-A BOX-B','Container,Booking,Job ID\nBOX-A,BK-001,J-001\nBOX-B,BK-002,J-001').status,'conflict');
assert.equal(one('BOX-A BOX-B','Container,MBL,HBL\nBOX-A,123456,000222\nBOX-B,123456,000333').status,'conflict');
assert.equal(one('BOX-A BOX-B',sheet+'\nBK-20431,BL-031,BOX-A,JOB-001').status,'conflict');

// Keep non-ID fields available to the morning brief without leaking them in ordinary exports.
for (const lang of ['zh','en']){
  const data = ledger(readFileSync('dist/assets/import-morning-brief-'+lang+'.csv','utf8'));
  assert.equal(data.rows.length,3);
  assert.deepEqual(data.skipped,[5]);
  assert.equal(one('BOX-C',data).status,'candidate');
  assert.ok(data.rows[0].cells[lang==='zh'?'原码头免堆截止':'Original storage LFD']);
}
const data = ledger('柜号,备注,__proto__\nBOX-A,甲，乙,private\n,不归票,\nBOX-B,,');
assert.equal(data.rows[0].cells['备注'],'甲，乙');
assert.equal(Object.getPrototypeOf(data.rows[0].cells),null);
assert.doesNotMatch(JSON.stringify(one('BOX-A',data)),/private|备注/);
assert.deepEqual(data.skipped,[3]);
assert.equal(data.rows[1].line,4);
assert.deepEqual(ledger('ABC-012,,\n,,').skipped,[2]);
assert.deepEqual(one('订舱号：ＢＫ－２０４３１，柜号 BOX-b').rows.map(r=>r.line),[3]);
assert.equal(one('BL-031 / BK-20431').status,'multiple');
assert.equal(one('BL-031 BOX-B').status,'candidate');
assert.equal(one('BK-20431 BOX-C').status,'conflict');
assert.equal(one('BL-031/BL-032').status,'conflict');
assert.equal(one('BK-20432, MSCU9999999').status,'conflict');
assert.deepEqual(one('BL-031, B/L ABC123').unknown,['ABC123']);
assert.equal(one('B/L: BK-20432').status,'unknown');
assert.equal(one('BK-204320').status,'unknown');
assert.equal(one('AAA-BK-20432').status,'missing');
assert.equal(one('某客户 2026-12-25 USD 1000','订舱号\n1000').status,'missing');
assert.equal(one('Booking 2027-03-15').status,'missing');
assert.equal(one('https://example.org/?id=BK-20431 BOX-B@example.org').status,'missing');
assert.equal(one('Vessel ETA?').status,'missing');
assert.equal(one('HBL NO.0045667','').status,'noLedger');
assert.deepEqual(one('B/L No.12345677','').refs,[{kind:'bill',value:'12345677'}]);
assert.deepEqual(one('Reference: 000123','').refs,[{kind:'job',value:'000123'}]);
assert.equal(one('JOB-002').rows[0].line,4);
assert.equal(one('B/L No. ABC/123','Bill of Lading\nABC/123').status,'candidate');
assert.equal(one('提单号 00123、00456','提单号\n00123\n00456').status,'conflict');
assert.equal(one('B/L: 00123/00456','B/L\n00123').status,'conflict');
assert.equal(one('B/L: 00123, USD 00456','B/L\n00123').status,'candidate');
assert.equal(one('BK-20432','Booking\nBK-20432\nBK-20432').status,'multiple');
assert.equal(one('BK-20432','Booking,B/L\nBK-20432,\n,BK-20432').status,'multiple');
assert.equal(one('Booking: BK-20432','Booking,B/L\nBK-20432,\n,BK-20432').status,'candidate');
const excel='柜号\t业务编号\t订舱号\t提单号\t客户\r\nMSCU 123456 7\tT-231\t00012\t\t测试';
assert.equal(one('订舱号：00012，柜号 MSCU123456-7',excel).status,'candidate');
assert.equal(one('00012',excel).status,'missing');
assert.equal(one('Booking #00012','"00012","BL123",""').status,'candidate');
assert.equal(one('Container No. MSCU1234567','\t\tMSCU1234567').status,'candidate');
assert.equal(one('ABC12','Booking Number,Container No.\nABC12,MSCU1234567').status,'candidate');
for(const suffix of [
  '> BK-20431 delayed','-----Original Message-----\nBK-20431 delayed',
  'On Monday, sender wrote:\nBK-20431 delayed','在 周一 写道：\nBK-20431 delayed',
  'From: sender\nSent: Monday\nBK-20431 delayed','发件人：客户\n发送时间：周一\nBK-20431 delayed',
]){
  const r = one('BOX-C\n'+suffix);
  assert.equal(r.status,'candidate',suffix);
  assert.equal(r.quoted,true);
  assert.equal(r.current,'BOX-C');
  assert.equal(Object.keys(r).includes('current'),false);
  assert.equal(r.evidence.length,0);
}
assert.equal(one('From: sender\nSent: Monday\nSubject: BL-031').status,'multiple');
assert.deepEqual(triage('---\r\nBOX-C\r\n --- \r\nBL-031\r\n---\r\nOther',sheet).map(r=>r.status),
                 ['candidate','multiple','missing']);
const many = Array(500).fill('ABC-123,,').join('\n');
assert.equal(ledger(many).rows.length,500);
assert.equal(triage(Array(20).fill('ABC-123').join('\n---\n'),many).length,20);
for(const [mail,rows,message,line=0] of [
  ['\n---\n','','noMail'], ['x'.repeat(60001),'','mailSize'],
  [Array(21).fill('x').join('\n---\n'),'','mailSize'], ['x',many+'\nTTL-111,,','ledgerSize'],
  ['x','x'.repeat(100001),'ledgerSize'], ['x','Booking,B/L,Container','noRows'],
  ['x','Booking,Booking\nBK-123,BK-321','columns',1], ['x','"BK-123,,','columns',1],
  ['x','Container,Carrier status,carrier status\nBOX-A,hold,clear','columns',1],
  ['x','abc,def','columns',1], ['x','Booking,B/L\nBK-123','columns',2],
  ['x','Booking,B/L\n,','emptyRow',2], ['x','Booking\n=123','identifier',2],
  ['x',many+'\n,,','ledgerSize'],
  [Array.from({length:41},(_,i)=>'BK-'+i).join(' '),'','tooMany'],
]) assert.throws(()=>triage(mail,rows),{message,line});

for (const base of ['/','/en/']) {
  const path = base+'freight-email-triage/';
  const read = p=>readFileSync('dist'+p+'index.html','utf8');
  const html = read(path);
  assert.match(html,/<noscript>/);
  assert.match(html,/id="tr-app" hidden/);
  assert.match(html,/type="module" src="\/assets\/freight-triage.js"/);
  assert.doesNotMatch(html,/<form|type="submit"/);
  const app = JSON.parse(html.match(/application\/ld\+json">(.+?)<\/script>/)[1])['@graph'][2].mainEntity;
  assert.equal(app['@type'],'WebApplication');
  assert.equal(app.offers.price,0);
  assert.ok(app.isAccessibleForFree && app.url==='https://harnessloop.ai'+path);
  for (const p of [base==='/'?'/zh/':base,base+'freight-assistant/',base+'freight-email-automation/',
    base+'shipment-exception-management/',base+'last-free-day-checker/']){
    assert.ok(read(p).includes('href="'+path+'"'), p);
  }
  const sample = html.match(/id="tr-example-mail">([^<]+)<\/template>/)[1];
  const rows = html.match(/id="tr-example-rows">([^<]+)<\/template>/)[1];
  assert.deepEqual(triage(sample,rows).map(r=>r.status),['candidate','multiple','conflict','missing']);
}
for (const file of ['triage-rules.mjs','freight-triage.js']) {
  assert.doesNotMatch(readFileSync('dist/assets/'+file,'utf8'),/fetch\(|XMLHttpRequest|sendBeacon|localStorage|sessionStorage|\.innerHTML/);
}
console.log('PASS triage: bilingual topics, exact IDs, conflicts, pasted ledgers, quoted replies, limits, samples and SEO');
