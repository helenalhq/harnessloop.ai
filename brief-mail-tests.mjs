import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {readMailFiles} from './dist/assets/brief-mail.mjs';
import {triage} from './dist/assets/triage-rules.mjs';

const file = (body, name='test.eml') => new File([body],name);
const read = body => readMailFiles([file(body)]);
const b64 = text => Buffer.from(text).toString('base64');
const plain = 'From: Operator <private@example.test>\r\nSubject: Delay BK-001\r\n\r\nETA update for BOX-A.';
assert.equal(await read(plain),'Delay BK-001\nETA update for BOX-A.');
assert.equal(await read('Subject: 发给你\n\nBOX-A'),'发给你\nBOX-A');
assert.equal(await readMailFiles([file('\ufeff第一封\r\n---\r\n第二封','letters.TXT'),file(plain,'demo.EML')]),
  '第一封\n---\n第二封\n---\nDelay BK-001\nETA update for BOX-A.');
const chinese = [
  'Subject: =?UTF-8?B?'+b64('货柜')+'?=', '  =?utf-8?Q?_=E5=88=B0=E6=B8=AF?=',
  'Content-Type: text/plain; charset="utf-8"', 'Content-Transfer-Encoding: quoted-printable','',
  '=E8=AF=B7=E6=A0=B8=E5=AE=9E BX=','-123=0D=0A=E8=B0=A2=E8=B0=A2',
].join('\r\n');
assert.equal(await read(chinese),'货柜 到港\n请核实 BX-123\n谢谢');
const encoded = b64('船司仍未放行，BKG6601');
const mixed = [
  'From: not-a-reference@example.test','Subject: Notice 货运','MIME-Version: 1.0',
  'Content-Type: multipart/mixed;',' boundary="mix.+(123)"','','ignore preamble',
  '--mix.+(123)','Content-Type: text/plain','Content-Disposition: attachment; filename="old.txt"','','OLD BK-999',
  '--mix.+(123)','Content-Type: text/plain; name*=utf-8\'\'private.txt','','DO NOT INCLUDE',
  '--mix.+(123)','Content-Type: message/rfc822','','From: Other','','IGNORE FORWARD',
  '--mix.+(123)','Content-Type: multipart/alternative; boundary=alt','',
  '--alt','Content-Type: text/html','','<img src="https://example.test/pixel">BK-333',
  '--alt','Content-Type: text/plain; charset=UTF-8','Content-Transfer-Encoding: BASE64','',
  encoded.slice(0,8),encoded.slice(8),'--alt--',
  '--mix.+(123)','Content-Type: application/octet-stream','Content-Transfer-Encoding: base64','','invalid binary',
  '--mix.+(123)--','epilogue',
].join('\r\n');
assert.equal(await read(mixed),'Notice 货运\n船司仍未放行，BKG6601');
assert.equal(await read('Content-Type: text/plain; charset=gbk\nContent-Transfer-Encoding: quoted-printable\n\n=D6=D0=CE=C4'),'中文');
const one = await read('Subject: Test\n\nBOX-A\n---\nLFD: 2027-04-01\n> BOX-C');
assert.equal(triage(one).length,1);
assert.deepEqual(triage(one)[0].refs,[{kind:'container',value:'BOX-A'}]);
assert.equal(triage(await readMailFiles([file(plain),file(mixed),file(chinese)])).length,3);
const nest = n => n ? 'Content-Type: multipart/mixed; boundary=b'+n+'\n\n--b'+n+'\n'+nest(n-1)+'\n--b'+n+'--' : plain;
for (const [files,message] of [
  [[], 'noMail'], [[file('','empty.txt')],'noMail'], [[file('hello','a.msg')],'mailFile'],
  [[file('not an email')],'mailFile'], [[file(nest(30))],'mailFile'],
  [[file('Content-Type: text/html\n\n<p>Hi</p>')],'mailPlain'],
  [[file('Subject: Empty\n\n')],'mailPlain'],
  [[file('Content-Disposition: attachment\nContent-Type: text/plain\n\nAttachment')],'mailPlain'],
  [[file('Content-Type: multipart/mixed; boundary=missing\n\nhello')],'mailFile'],
  [[file('Content-Type: text/plain; charset=fake-encoding\n\nabc')],'mailEncoding'],
  [[file(plain),file('Content-Transfer-Encoding: base64\n\n***')],'mailEncoding'],
  [[file(new Uint8Array([255]),'bad.txt')],'mailEncoding'],
  [[file('binary\0garbage','bad.txt')],'mailEncoding'],
  [[file('x'.repeat(60001),'long.txt')],'mailSize'],
  [[file(Array(21).fill('hello').join('\n---\n'),'letters.txt')],'mailSize'],
  [Array(21).fill(file(plain)),'mailSize'],
  [[{name:'oversized.eml', size:2*1024*1024+1}],'mailFileSize'],
  [Array(4).fill({name:'oversized.eml', size:2*1024*1024}),'mailFileSize'],
]) await assert.rejects(()=>readMailFiles(files),{message});
assert.doesNotMatch(readFileSync('dist/assets/brief-mail.mjs','utf8'),
  /fetch\(|XMLHttpRequest|sendBeacon|localStorage|sessionStorage|\.innerHTML|DOMParser/);
console.log('PASS email import: UTF-8 text, MIME plain bodies, encodings, attachment exclusion, local-only limits');
