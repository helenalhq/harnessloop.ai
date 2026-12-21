import {readFileSync,existsSync} from 'node:fs';
import assert from 'node:assert/strict';
import vm from 'node:vm';
const routes=['','how-it-works','data-factory','research','contact','privacy','faq','solutions','demo','freight-assistant','freight-email-automation','shipment-exception-management'];
for(const lang of ['zh','en'])for(const route of routes){const prefix=lang==='en'?'en/':(route?'':'zh/');const html=readFileSync(`dist/${prefix}${route?route+'/':''}index.html`,'utf8');assert.match(html,new RegExp(`lang="${lang==='zh'?'zh-CN':'en'}"`));assert.match(html,/name="viewport"/);assert.match(html,/name="robots" content="(?:noindex,nofollow|index,follow)"/);assert.match(html,/data-language=/);for(const m of html.matchAll(/(?:href|src)="(\/[^"#]*)"/g)){const p=m[1];assert.ok(existsSync(`dist${p}${p.endsWith('/')?'index.html':''}`),`Broken link: ${p}`);} if(lang==='en'){const body=html.replace(/<a class="language".*?<\/a>/,'');assert.ok(!/[\u4e00-\u9fff]/.test(body),`Chinese in English ${route}`);}}
for (const [homePath, solutionPath, otherPath, contactPath, heading, freight, medical] of [
  ['/zh/', '/solutions/', '/en/solutions/', '/contact/', '如何设计与部署企业 AI 助手', '货代智能助手', '医学文献及情报管理助手'],
  ['/en/', '/en/solutions/', '/solutions/', '/en/contact/', 'How we build and deploy custom AI assistants', 'Freight Forwarding Assistant', 'Medical Literature &amp; Intelligence Assistant'],
]) {
  const local = path => readFileSync(`dist${path}index.html`, 'utf8');
  const home = local(homePath);
  const lang = homePath === '/en/' ? 'en' : 'zh';
  const how = (lang === 'en' ? '/en/' : '/') + 'how-it-works/';
  const download = '/assets/harnessloop-architecture-' + lang + '.png';
  for (const [page, titleTag] of [[home, 'h2'], [local(how), 'h1']]) {
    assert.equal((page.match(/<h1\b/g) || []).length, 1);
    assert.equal((page.match(/id="architecture"/g) || []).length, 1);
    assert.ok(page.includes(`<${titleTag} id="arch-title">`));
    assert.ok(page.includes('href="/assets/architecture.css"'));
    const diagram = page.split('id="architecture"')[1].split('</section>')[0];
    for (const side of ['inputs', 'outputs']) {
      const list = diagram.split('class="arch-ports arch-' + side + '"')[1].split('</ul>')[0];
      assert.equal((list.match(/<li\b/g) || []).length, 3);
    }
    assert.ok(diagram.includes('DeepSeek Harness <span>' + (lang === 'en' ? 'or' : '或') + '</span> Codex'));
    assert.ok(diagram.includes(`href="${download}" download`));
  }
  const image = readFileSync('dist' + download);
  assert.equal(image.toString('hex', 0, 8), '89504e470d0a1a0a');
  assert.deepEqual([image.readUInt32BE(16), image.readUInt32BE(20)], [2880, 1620]);
  assert.ok(home.includes(`href="${solutionPath}"`), `Missing Solutions navigation from ${homePath}`);
  const html = local(solutionPath);
  assert.ok(html.includes(`href="${how}#architecture"`));
  assert.ok(html.includes(homePath === '/en/' ? 'Show us the work. We connect approved systems and deliver an assistant that runs and improves with feedback.' : '你描述业务，我们接通获准的系统，交付能运行、能持续改进的助手。'));
  assert.ok(html.includes(`<h1 id="hl-solutions-title">${heading}</h1>`));
  assert.ok(html.includes(`<h3>${freight}</h3>`));
  assert.ok(html.includes(`<h3>${medical}</h3>`));
  assert.ok(html.includes(`class="language" href="${otherPath}"`));
  assert.equal([...html.matchAll(new RegExp(`class="hl-action hl-action--primary" href="${contactPath}#contact-email"`, "g"))].length, 2, "Hero and final CTAs must use the contact page in the same language");
  assert.equal((html.match(/<article class="hl-showcase/g) || []).length, 2);
  assert.ok(html.includes('id="hl-workflow-diagram"'));
  assert.ok(html.includes('href="#hl-showcases"') && html.includes('id="hl-showcases"'));
  assert.ok(html.includes('id="hl-local-run"'));
  assert.doesNotMatch(html, /<img src="\/assets\/hl-(?:freight|medical)-v3\.webp"/, 'Do not replace useful product output with decorative scene images');
  assert.equal((html.match(/<details class="hl-example-details">/g) || []).length, 2, 'Each example keeps its longer processing detail available on demand');
  assert.ok(html.includes('class="hl-example-anchors"') && html.includes('class="hl-regulatory-evidence"'), 'Example anchors and regulatory evidence stay easy to reach');
  assert.equal((html.match(/<section class="hl-sample" aria-labelledby="hl-sample-(?:freight|medical)"/g) || []).length, 2, 'Both synthetic outputs lead their examples');
  assert.doesNotMatch(html, /<form|https?:\/\/[^"]+\.invalid/);
  const examples = [...html.matchAll(/<article class="hl-showcase[^"]*">(.*?)<\/article>/gs)].map(match => match[1]);
  for (const example of examples) {
    assert.doesNotMatch(example.replace(/https?:\/\/[^"\s]+/g, ''), /\b\d{2}:\d{2}\b|\b[A-Z]{2,}-\d{2,}\b|\b20\d{2}-\d{2}-\d{2}\b|\bworkdays?\b|\bbusiness days?\b|工作日|截点/i,
      'Public examples must not include precise times, dates, record identifiers or operational cutoffs');
  }
  const expected = homePath === '/en/' ? ['Conflicting last free day', 'Morning brief follow-up', 'does not establish a change in recommendations']
    : ['免堆截止日期冲突', '晨报待办', '不能据此判断建议是否改变'];
  for (const item of expected) assert.ok(html.includes(item), `Missing public sample safeguard: ${item}`);
  const delivery = homePath === '/en/' ? ['How it runs', 'Install and run locally', 'where supported', 'configured local workflow', 'review records']
    : ['在本地怎么运行', '在本地安装与运行', '设备和环境支持', '配置好的本地流程', '复核记录'];
  for (const item of delivery) assert.ok(html.includes(item), `Missing delivery detail: ${item}`);


}
for (const [base, homePath, contactPromise] of [
  ['/', '/zh/', '从一件具体的业务任务开始。'],
  ['/en/', '/en/', 'Start with one real task.'],
]) {
  const home=readFileSync('dist'+homePath+'index.html','utf8');
  const en=base==='/en/';
  const hero=home.split('class="wrap landing landing-hero"')[1].split('</section>')[0];
  assert.ok(hero.includes('id="home-title"') && hero.includes('href="'+base+'demo/#hl-demo-act-2"'));
  assert.ok(hero.includes('BK-20431') && hero.includes(en?'Synthetic example':'合成示例'));
  assert.ok(hero.includes('href="#hl-home-solutions"'));
  for(const stage of ['source','draft','review']) {
    assert.ok(hero.includes('type="radio" name="preview" value="'+stage+'"'));
    assert.ok(hero.includes('aria-controls="preview-'+stage+'"') && hero.includes('id="preview-'+stage+'"'));
  }
  assert.match(hero,/value="draft"[^>]* checked>/);
  assert.doesNotMatch(home, /Bring us a real task|从一个真实业务问题开始/, 'Remove the duplicate legacy Home CTA only');
  assert.ok(home.indexOf('id="hl-home-solutions"') > 0);
  assert.ok(home.indexOf('id="hl-home-solutions"') < home.indexOf('id="hl-home-method"'), 'Industry examples precede technical proof');
  // Each example is scannable: one pain, a three-node visual, one delivery line and a labelled output.
  const sections=home.split('<article class="hl-home-card ').slice(1);
  assert.equal(sections.length,2,'Two examples on the home page');
  const labels=base==='/en/'?['APPROVED SOURCES','YOUR ASSISTANT','WHAT COMES OUT']:['授权资料','你的助手','可交付结果'];
  for (const [name, id] of [['freight','freight'],['medical','medical']]) {
    const card=sections.shift().split('</article>')[0];
    assert.deepEqual([...card.matchAll(/<small>([^<]+)<\/small>/g)].map((m) => m[1]).slice(0,3),labels,name+' example: sources, assistant, approval');
    assert.equal((card.match(/<li class="hl-example-node /g)||[]).length,3,name+' has a visual three-step flow');
    assert.ok(/合成示例|SYNTHETIC/.test(card),'The home output must say it is synthetic');
    assert.ok(card.includes('class="hl-example-sample"'),'Show a concise output state: '+name);
    assert.ok(/专机运行|研究员工作站|designated computer|On the workstation/.test(card),'Say where the deliverable runs: '+name);
    assert.ok(card.includes('href="'+base+(id==='freight'?'freight-assistant/':'solutions/#hl-sample-'+id)+'"'));
    assert.ok(card.includes('class="hl-case-inquiry" href="'+base+'contact/#'+(id==='freight'?'freight-assessment':'contact-email')+'"'));
    assert.ok(!card.includes('hl-home-facts'),'Do not bring back the dense four-row explanation');
  }
  const improvements=base==='/en/'?['Your correction','Independent validation','Your approval','Next version']:['你的纠正','独立验证','你批准','下一版'];
  assert.equal((home.match(/class="hl-home-improve"/g)||[]).length,1,'Explain the shared improvement loop once');
  for(const step of improvements) assert.ok(home.includes('<li>'+step+'</li>'),'Missing improvement step: '+step);
  assert.doesNotMatch(home,/One method\. Two jobs that share nothing else|方法只有一个，业务可以完全不同/);
  assert.ok(home.includes('data-evolution'), 'Optional legacy demonstration remains available');
  // Keep the poster local and pin playback and the GitHub link to the same release.
  const video=home.match(/<video ([^>]*)><source src="([^"]+)" type="video\/mp4">/);
  assert.ok(video,'Home page needs the walkthrough video');
  const media='https://github.com/helenalhq/media/releases';
  const tag='harnessloop-v2.0';
  const language=base==='/en/'?'en':'zh';
  assert.equal(video[2],media+'/download/'+tag+'/freight-brief-'+language+'.mp4');
  assert.ok(home.includes('id="walkthrough"') && /54 秒|54 SEC/.test(home));
  for(const attr of ['controls','playsinline','preload="none"']) assert.ok(video[1].includes(attr),'Video must stay user-initiated: '+attr);
  assert.doesNotMatch(video[1],/autoplay|muted/,'The video has a voice-over and starts only on request');
  const poster=video[1].match(/poster="(\/[^"]+)"/);assert.ok(existsSync('dist'+poster[1]),'Video poster must ship with the site');
  assert.equal(poster[1],'/assets/demo-poster-'+language+'.webp');
  assert.ok(home.includes('href="'+media+'/tag/'+tag+'" target="_blank" rel="noopener noreferrer"'),'Offer the video release on GitHub');
  assert.ok(/合成数据|synthetic data/.test(home),'The video uses synthetic data and must say so');
  // The original loop illustration now accompanies the method it explains.
  assert.match(home.split('id="hl-home-method"')[1], /class="hl-loop-art"/);
  assert.ok(existsSync('dist/assets/hl-loop-sculpture.webp'));
  assert.ok(existsSync('dist/assets/hl-loop-sculpture-sm.webp'));
  assert.match(home,/data-case-selector hidden/);
  for (const kind of ['freight','medical']) assert.ok(home.includes('aria-controls="hl-case-'+kind+'"') && home.includes('id="hl-case-'+kind+'"'));
  assert.match(home,/class="hl-studio-video"[\s\S]+class="hl-video-frame"><video [^>]*data-play="/);
  assert.ok(home.split('<p class="hl-video-failed hidden">')[1].split('</p>')[0].includes('href="'+base+'demo/"'),'The failure message links to the same-language interactive demo');
  assert.doesNotMatch(home,/class="hl-home-video"/);
  assert.match(home,/<section class="wrap hl-home-flow" aria-labelledby="hl-home-flow-title"><p class="hl-biz-kicker" id="hl-home-flow-title">[^<]+<\/p><ol>(<li><span aria-hidden="true">\d\d<\/span><div><strong>[^<]+<\/strong><p>[^<]+<\/p><\/div><\/li>){3}<\/ol><\/section>/);
  assert.ok(home.includes('class="hl-nav-contact" href="'+base+'contact/"'));
  const contact=readFileSync('dist'+base+'contact/index.html','utf8');
  assert.ok(contact.includes(contactPromise));
  assert.match(contact,/id="contact-email"/);
  assert.equal((contact.match(/<li class="hl-engagement-step">/g)||[]).length,3);
  assert.doesNotMatch(contact, /<form|type="submit"/);
  for (const id of ['copy-email','brief-form','generate-brief','brief-panel','copy-brief','email-brief','copy-status']) {
    assert.ok(contact.includes('id="'+id+'"'),'Required local draft control not preserved: '+id);
  }
}
const app=readFileSync('dist/assets/app.js','utf8');assert.ok(!/fetch\(|XMLHttpRequest|sendBeacon/.test(app));assert.match(app,/textContent=/);
// Progressively added behaviour: both scripts stay silent until needed and store nothing.
for(const file of ['video.js','motion.js','freight-workflow.js']){
  const code=readFileSync('dist/assets/'+file,'utf8');
  assert.ok(!/fetch\(|XMLHttpRequest|sendBeacon|localStorage|sessionIndex|indexedDB|document\.cookie/.test(code),file+' must not track or fetch');
}
const motion=readFileSync('dist/assets/motion.js','utf8');
assert.match(motion,/prefers-reduced-motion/);assert.match(motion,/IntersectionObserver/);assert.match(motion,/is-in/);
const player=readFileSync('dist/assets/video.js','utf8');
assert.match(player,/video\.controls\s*=\s*true/);assert.match(player,/video\.play\(\)/);assert.match(player,/'error'/);
const css=readFileSync('dist/assets/business.css','utf8');
assert.match(css,/\.hl-reveal-on :is\([^)]*\):not\(\.is-in\) \{opacity:0/,'Only motion.js decides what is hidden, and only before it is in view');
assert.match(css,/@media print \{\.hl-reveal-on/);
for(const lang of ['zh-CN','en']){
 const els=new Map(), buttons=[0,1,2].map(i=>({dataset:{stage:String(i)},setAttribute(k,v){this[k]=v},addEventListener(){},focus(){}}));
 for(const key of ['.menu','#navigation','#demo-output','#brief-form','#generate-brief','#brief','#brief-panel','#copy-status','#copy-brief','#email-brief','[data-language]'])els.set(key,{dataset:{language:'en'},handlers:{},addEventListener(k,f){this.handlers[k]=f},classList:{toggle(){},remove(){},add(){}},getAttribute(){return 'false'},setAttribute(k,v){this[k]=v}});
 const briefInputs=['task','pain','criteria','name'].map(name=>({name,required:name!=='name',value:({task:'<script>alert(1)</script>',pain:'formats',criteria:'sources',name:'ACME Freight'})[name],setCustomValidity(v){this.error=v;},reportValidity(){return !this.error;}}));
 els.get('#brief-form').querySelectorAll=()=>briefInputs;
 const ctx={addEventListener(){},document:{addEventListener(){},documentElement:{lang},querySelector:k=>els.get(k),querySelectorAll:()=>buttons},FormData:class {get(k){return {task:'<script>alert(1)</script>',pain:'formats',criteria:'sources'}[k]}},navigator:{clipboard:{writeText:async()=>{}}},localStorage:{setItem(){}}};
 vm.createContext(ctx);vm.runInContext(app,ctx);vm.runInContext('showStage(2)',ctx);assert.match(els.get('#demo-output').innerHTML,lang==='en'?/15 business days/:/15 个工作日/);assert.equal(buttons[2]['aria-selected'],'true');els.get('#generate-brief').handlers.click();assert.match(els.get('#brief').textContent,/<script>alert/);assert.doesNotMatch(els.get('#brief').textContent,lang==='en'?/Not sent/:/未发送/);assert.match(els.get('#brief').textContent,lang==='en'?/From: ACME Freight/:/联系人：ACME Freight/,'The optional name belongs in the brief');assert.doesNotMatch(decodeURIComponent(els.get('#email-brief').href),/Not sent|未发送/,'The email draft must not carry the on-screen status line');assert.match(els.get('#email-brief').href,/^mailto:contact@harnessloop\.ai\?subject=/);const before=els.get('#brief').textContent;briefInputs[0].value='';els.get('#generate-brief').handlers.click();assert.equal(els.get('#brief').textContent,before);
}
const language=readFileSync('dist/assets/language.js','utf8');for(const [path,saved,locale,expect] of [['/',null,'zh-CN',false],['/',null,'en-US',false],['/','zh','en-US',false],['/','en','zh-CN',false],['/en/contact/',null,'zh-CN',false]]){let redirected=false;vm.runInNewContext(language,{location:{pathname:path,search:'',hash:'',replace(){redirected=true}},navigator:{language:locale},localStorage:{getItem(){return saved}}});assert.equal(redirected,expect);}
console.log(`PASS: ${routes.length*2} routes, links, localization, preview boundary; bilingual demo + safe local briefs; stable language URLs.`);

// Revision 3 regression: contact route and footer on all locales; client-side email draft.
for(const lang of ['', 'en/']) {
 for(const route of routes) {const html=readFileSync(`dist/${lang}${route?route+'/':''}index.html`,'utf8');assert.match(html,/href="mailto:contact@harnessloop.ai"/);}
 const contact=readFileSync(`dist/${lang}contact/index.html`,'utf8');assert.match(contact,/id="email-brief"/);assert.ok(contact.indexOf('id="email-brief"')<contact.indexOf('id="copy-brief"'),'Opening the email draft comes before copying');assert.ok(!/will be added once confirmed|正式联系入口将在确认后接入/.test(contact));
 const demo=readFileSync(`dist/${lang}data-factory/index.html`,'utf8');assert.match(demo,/role="tabpanel"/);assert.equal([...demo.matchAll(/aria-controls="demo-output"/g)].length,3);
}
assert.match(app,/encodeURIComponent/);assert.ok(!app.includes("state:'good'"));console.log('PASS: bilingual mailto, local email draft, tab relationships, no unverified success status.');

const config=JSON.parse(readFileSync('vercel.json','utf8'));assert.ok(config.redirects.some(r=>r.source==='/'&&r.destination==='/en/'));
assert.equal(config.headers[0].headers.find(h=>h.key==='Referrer-Policy').value, 'strict-origin');
// A local production build must not count test visits. Only canonical pages may report.
const analytics = readFileSync('dist/assets/analytics.js','utf8');
for (const origin of ['http://127.0.0.1:4186', 'https://test.vercel.app', 'https://harnessloop.ai']) {
  const canonical = 'https://harnessloop.ai/en/contact/';
  const requests = [];
  const window = {};
  const document = {
    querySelector: selector => selector === 'link[rel="canonical"]' ? {href:canonical} : null,
    createElement: tag => ({tag}),
    head: {appendChild: script => requests.push(script.src)}
  };
  const location = {origin, href:origin+'/en/contact/?email=private#brief'};
  vm.runInNewContext(analytics,{window,document,location,URL});
  if(origin !== 'https://harnessloop.ai') {
    assert.deepEqual(requests, []);
    assert.equal(window.va, undefined);
    continue;
  }
  assert.deepEqual(requests, ['/_vercel/insights/script.js']);
  const [[hook, filter]] = window.vaq;
  assert.equal(hook, 'beforeSend');
  assert.equal(filter({type:'pageview',url:location.href}).url, canonical);
  assert.equal(filter({type:'event',url:location.href,payload:{name:'brief'}}), null);
}
console.log('PASS: Web Analytics on the canonical origin only, clean page URLs and no custom events.');
assert.ok(config.headers[0].headers.find(h=>h.key==='Content-Security-Policy').value.includes('media-src https://github.com https://*.githubusercontent.com;'),'Allow GitHub releases and their download redirects');
assert.match(readFileSync('dist/zh/index.html','utf8'),/canonical" href="https:\/\/harnessloop.ai\/zh\/"/);
assert.match(readFileSync('dist/en/contact/index.html','utf8'),/The email link opens a draft in your mail app; you review and send it\./);
assert.match(readFileSync('dist/contact/index.html','utf8'),/本地简报工具不会提交表单或自动发邮件/);

// Three-act interactive demo: synthetic banner, three acts, approval buttons, audit trail, client-side-only script.
for (const [path, banner, heading, approve, headers, contactPath] of [
  ['/demo/', '合成数据 · 交互演示 · 非真实货物', '亲手复核一封货代回信。', '批准发送', ['时间','来源','判断','动作'], '/contact/'],
  ['/en/demo/', 'Synthetic data · Interactive demo · No real shipments', 'Review a freight reply.', 'Approve', ['Time','Source','Judgment','Action'], '/en/contact/'],
]) {
  const html = readFileSync(`dist${path}index.html`, 'utf8');
  assert.ok(html.includes('class="hl-demo-banner"'), 'Demo page needs the fixed synthetic-data banner');
  assert.ok(html.includes(banner));
  assert.ok(html.includes(`<h1 id="hl-demo-title">${heading}</h1>`));
  assert.ok(html.includes('<button type="button" class="hl-demo-btn hl-demo-btn--approve" data-demo-action="approve">' + approve + '</button>'));
  assert.ok(html.includes('<button type="button" class="hl-demo-btn hl-demo-btn--reset" data-demo-action="reset">'));
  assert.ok(html.includes('id="hl-demo-notice" role="status" aria-live="polite"'));
  assert.ok(html.includes('id="hl-demo-log"'));
  assert.ok(html.includes('<table class="hl-demo-log"'));
  for (const h of headers) assert.ok(html.includes(`<th scope="col">${h}</th>`), `Missing audit column: ${h}`);
  for (const act of [1, 2, 3]) assert.ok(html.includes(`id="hl-demo-act-${act}"`));
  assert.ok(html.includes(`href="${contactPath}"`), 'The decision point and final band must offer a same-language contact exit');
  assert.equal((html.match(/class="hl-demo-exit"/g) || []).length, 1, 'Do not repeat the same contact link after every act');
  assert.ok(html.includes('class="hl-demo-review"'), 'Act two must explain the source–assistant–human review boundary');
  assert.ok(html.includes('/assets/demo.css') && html.includes('/assets/demo.js'), 'Demo assets must be wired in');
  assert.doesNotMatch(html, /<form|type="submit"/);
  assert.ok(html.includes('19 CFR § 113.62') && html.includes('shipper@example.com'), 'Synthetic brief and draft must be present');
  // The brief's headline counts must match the rows a visitor can count: 3 anomalies, 1 draft awaiting approval.
  assert.match(html, /<div class="hl-demo-stats"><div><b>6/, 'The brief summarizes six items');
  assert.equal((html.match(/<span class="dot dot--(alert|warn)"/g) || []).length, 3, 'Exactly three rows may carry an anomaly dot: the stats say 3');
  assert.equal((html.match(/<span class="dot dot--ok"/g) || []).length, 3, 'The remaining three rows are normal');
  assert.equal((html.match(/<strong>BK-\d+<\/strong><p>[^<]*(草稿|draft)/g) || []).length, 1, 'Only one row offers a draft: the stats say 1');
}
const demoJs=readFileSync('dist/assets/demo.js','utf8');
assert.ok(!/fetch\(|XMLHttpRequest|sendBeacon|localStorage|sessionStorage/.test(demoJs),'Demo must stay client-side with no storage');
for(const lang of ['zh-CN','en']){
  function element(textContent='') {
    return {textContent,handlers:{},dataset:{},focus(){},setCustomValidity(v){this.invalid=v},
      reportValidity(){return !this.invalid},addEventListener(k,f){this.handlers[k]=f},
      click(){if(!this.disabled) this.handlers.click()}};
  }
  const els=Object.fromEntries(['hl-demo-notice','draft-text','draft-editor','draft-input','draft-actions','save-draft','cancel-edit'].map(id=>[id,element()]));
  const log={rows:[[],[]],insertRow(){const cells=[];this.rows.push(cells);return {insertCell(){const cell=element();cells.push(cell);return cell}}},deleteRow(i){this.rows.splice(i,1)}};
  els['hl-demo-log']=log;
  els['draft-text'].textContent='Original draft';
  const buttons=Object.fromEntries(['approve','edit','reject','reset'].map(action=>[action,{...element(),dataset:{demoAction:action}}]));
  els['draft-actions'].querySelectorAll=()=>Object.values(buttons);
  const document={documentElement:{lang},getElementById:id=>els[id],querySelector:()=>element()};
  vm.runInNewContext(demoJs,{document,Date});
  buttons.edit.click();
  assert.equal(els['draft-input'].value,'Original draft');
  els['draft-input'].value='Discard this change';
  els['cancel-edit'].click();
  assert.equal(els['draft-text'].textContent,'Original draft');
  assert.equal(log.rows.length,2);
  buttons.edit.click();
  els['draft-input'].value='  ';
  els['save-draft'].click();
  assert.equal(els['draft-editor'].hidden,false);
  els['draft-input'].value='<sample> revised reply';
  els['save-draft'].click();
  assert.equal(els['draft-text'].textContent,'<sample> revised reply');
  assert.equal(log.rows.length,3);
  buttons.approve.click();
  assert.equal(log.rows.length,4);
  assert.match(els['hl-demo-notice'].textContent,lang==='en'?/Approval simulated/:/已模拟批准/);
  buttons.reject.click();
  assert.equal(log.rows.length,4,'A final decision is recorded once.');
  buttons.reset.click();
  assert.equal(log.rows.length,2);
  assert.equal(els['draft-text'].textContent,'Original draft');
  buttons.reject.click();
  assert.equal(log.rows.length,3);
}
console.log('PASS: three-act demo page, synthetic labelling, client-side audit trail, language parity.');

// The freight walkthrough exposes its full narrative without scripting, and all five controls work.
for(const path of ['dist/solutions/index.html','dist/en/solutions/index.html']){
  const html=readFileSync(path,'utf8');
  const walk=html.split('id="hl-freight-workflow"')[1].split('</section>')[0];
  assert.match(walk,/data-freight-controls hidden/);
  assert.doesNotMatch(walk,/id="hl-freight-step-\d+"[^>]* hidden/);
  assert.deepEqual([...walk.matchAll(/aria-controls="(hl-freight-step-\d+)"/g)].map(m=>m[1]),
    [...walk.matchAll(/id="(hl-freight-step-\d+)"/g)].map(m=>m[1]));
  assert.equal((walk.match(/data-freight-node/g)||[]).length,7);
  assert.doesNotMatch(walk,/GoFreight|SQLite|\.png|\.gif|mailto:/);
  const attrs=[...walk.matchAll(/data-freight-active="([^"]+)"/g)].map(m=>m[1]);
  assert.equal(attrs.length,5);
  const panels=attrs.map(freightActive=>({dataset:{freightActive}}));
  const buttons=panels.map(()=>({addEventListener(_,cb){this.click=cb},setAttribute(_,v){this.pressed=v}}));
  const nodes=Array.from({length:7},(_,i)=>({dataset:{freightNode:String(i)},classList:{toggle(_,v){this.active=v}}}));
  const group={hidden:true,querySelectorAll:()=>buttons};
  const widget={querySelector:()=>group,querySelectorAll:s=>s==='[data-freight-active]'?panels:nodes};
  vm.runInNewContext(readFileSync('dist/assets/freight-workflow.js','utf8'),{document:{querySelectorAll:()=>[widget]}});
  assert.equal(group.hidden,false);
  assert.equal(buttons[0].pressed,'true');
  for(let n of [1,2,3,4,0]){
    buttons[n].click();
    assert.deepEqual(panels.map(p=>p.hidden),panels.map((_,i)=>i!==n));
    assert.deepEqual(buttons.map(b=>b.pressed),buttons.map((_,i)=>String(i===n)));
    assert.deepEqual(nodes.map(x=>x.classList.active),nodes.map((_,i)=>attrs[n].split(',').includes(String(i))));
  }
}
assert.match(readFileSync('dist/assets/solutions.css','utf8'),/prefers-reduced-motion:reduce[^\n]*animation:none/);
console.log('PASS: bilingual freight walkthrough, five interactive states, static fallback and reduced motion.');
