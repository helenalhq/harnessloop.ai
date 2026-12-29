// Optional offline export. The static build ships the resulting files without a browser.
const {chromium} = require('playwright');
const fs = require('node:fs');
const path = require('node:path');
const {execFileSync} = require('node:child_process');
const root = path.resolve(__dirname, '..');
const assets = path.join(root, 'dist', 'assets');
const titles = JSON.parse(execFileSync('python3',
  ['-c', 'import json,release; print(json.dumps(release.TITLES))'], {cwd:root}));
const data = (file,type) => `data:${type};base64,${fs.readFileSync(path.join(assets,file)).toString('base64')}`;
const logo = `<div class="brand"><img alt="" src="${data('favicon.svg','image/svg+xml')}">HarnessLoop</div>`;
// Soft line breaks keep multi-character phrases together in the exported cards.
const zhBreaks = {
  home:'企业 AI 助手定制',
  demo:'货代交互演示：',
  solutions:'企业 AI 助手如何落地：',
  'how-it-works':'AI 助手的工作原理',
  'data-factory':'采购单数据提取',
  'freight-assistant':'货代智能助手',
  'freight-email-automation':'货代邮件自动化：',
  'shipment-exception-management':'海运异常跟进：',
  research:'AI 助手评测',
  contact:'联系合作，',
  faq:'常见问题：',
};
const base = `
  @font-face{font-family:Instrument;src:url("${data('fonts/instrument-sans-latin.woff2','font/woff2')}");font-weight:400 700}
  *{box-sizing:border-box;margin:0}
  body{background:#f8f7f2;color:#212922;font:16px/1.5 Instrument,"PingFang SC","Noto Sans CJK SC",sans-serif}
  .brand{display:flex;align-items:center;gap:.28em;font-size:31px;font-weight:700;letter-spacing:-.065em}
  .brand img{width:1.44em}
  header,footer{display:flex;justify-content:space-between;align-items:center}
  small{display:flex;align-items:center;gap:12px;color:#99482f;font-size:14px;letter-spacing:.075em;font-weight:650;text-transform:uppercase}
  small:before{content:"";background:#99482f;width:24px;height:2px}
  h1{text-wrap:balance;line-height:1.06;letter-spacing:-.045em;font-weight:600}
  :lang(zh) h1{line-height:1.21;letter-spacing:-.025em}
`;
async function shareCards(page, lang) {
  const en = lang==='en';
  await page.setViewportSize({width:1200,height:630});
  fs.mkdirSync(path.join(assets,'share'),{recursive:true});
  for(const [slug,labels] of Object.entries(titles)){
    if(process.argv[2] && process.argv[2] !== (slug||'home')) continue;
    const labelText = labels[Number(en)];
    const first = !en && zhBreaks[slug||'home'];
    const title = first && labelText.startsWith(first) ? first+'\n'+labelText.slice(first.length) : labelText;
    const freight = ['demo','freight-assistant','freight-email-automation','shipment-exception-management','last-free-day-checker','freight-email-triage','freight-morning-brief'].includes(slug);
    const img = data(freight?'freight-at-sea.webp':'hl-loop-sculpture.webp','image/webp');
    const label = freight ? (en?'Freight operations':'国际货代') : (en?'Workflow automation':'企业流程自动化');
    const name = `${slug||'home'}-${lang}.jpg`;
    await page.setContent(`<!doctype html><html lang="${lang}"><meta charset="utf-8"><style>${base}
      body{height:630px;display:grid;grid-template-columns:1fr 460px;gap:30px;padding:28px}
      section{display:flex;flex-direction:column;justify-content:space-between;padding:24px 12px 25px 36px}
      .brand{font-size:37px}
      small{font-size:19px;margin-bottom:22px}
      h1{white-space:pre-line;font-size:${en?69:58}px}
      footer{font-size:23px;font-weight:550;color:#586058}
      .art{height:574px;width:460px;object-fit:cover;border-radius:14px;filter:${freight?'none':'grayscale(1)'}}
    </style><section>${logo}<main><small>${label}</small><h1></h1></main>
    <footer>harnessloop.ai</footer></section><img class="art" alt="" src="${img}"></html>`);
    await page.locator('h1').evaluate((h,txt)=>{h.textContent=txt}, title);
    await page.evaluate(()=>document.fonts.ready);
    await page.locator('h1').evaluate(h=>{
      for(let size=parseInt(getComputedStyle(h).fontSize);h.offsetHeight>285 || h.scrollWidth>h.offsetWidth || (h.textContent.includes('\n') && h.offsetHeight>2.1*parseFloat(getComputedStyle(h).lineHeight));){
        if(--size<42)throw Error('Share headline does not fit '+h.innerText);
        h.style.fontSize=size+'px';
      }
    });
    await page.screenshot({path:path.join(assets,'share',name),type:'jpeg',quality:90});
  }
}

const samples = {
  zh: {
    title:'进口操作晨报', label:'合成示例', topic:'进口操作组  /  异常跟进',
    summary:'1 票货物 · 2 个集装箱 · 1 项放行待核',
    decision:'暂缓派车，先核实 A 柜放行状态',
    detail:'码头只延长了 A 柜的堆存免费期。船司仍显示未放行，提柜预约也待确认。B 柜继续按原截止跟进。',
    evidence:'逐柜核对', cols:['集装箱', '原始证据', '下一步'],
    rows:[
      ['A 柜','待核对','码头通知确认延长堆存免费期。船司状态仍为未放行。','进口操作负责人向船司确认放行和免堆截止，再向码头核实提柜预约。'],
      ['B 柜','截止不变','同一提单下的另一柜。码头通知只提及 A 柜，台账保留 B 柜原截止。','按原截止跟进。单独核实 B 柜的放行状态和预约，不能沿用 A 柜的延期。']
    ],
    check:'交接给进口操作负责人', steps:[
      '分别核对码头堆存免费期和船司免堆截止，记录来源及确认人。',
      '核实放行和预约后，由负责人决定是否派车。未确认的事项保留在待办中。'
    ],
    note:'这份晨报仅供内部复核。助手没有修改台账、放货或向客户发送消息。',
    link:'查看标准版交付范围', url:'https://harnessloop.ai/freight-assistant/#freight-plan',
  },
  en: {
    title:'Import morning brief', label:'Synthetic example', topic:'Import operations  /  Exceptions',
    summary:'1 shipment · 2 containers · 1 carrier hold to verify',
    decision:'Check the hold on A before dispatch',
    detail:'The terminal extended storage free time for A only. The carrier still shows a hold and the pickup appointment is unconfirmed. Keep B’s original deadline.',
    evidence:'Container checks', cols:['Container','Source evidence','Next action'],
    rows:[
      ['A','On hold','The terminal granted a storage extension. The carrier still lists A as on hold.','The import lead checks release and the last free day with the carrier, then confirms pickup with the terminal.'],
      ['B','No change','The same bill of lading covers both containers. Only A appears in the extension notice.','Keep the original deadline in the shipment register. Verify B’s release and pickup separately.']
    ],
    check:'Handoff to the import lead', steps:[
      'Record terminal storage and carrier deadlines separately, with a source and reviewer for each.',
      'Confirm release and pickup before deciding on dispatch. Keep unresolved items on the follow-up list.'
    ],
    note:'For internal review. The assistant has made no record changes, released no cargo and sent no customer messages.',
    link:'View package details', url:'https://harnessloop.ai/en/freight-assistant/#freight-plan',
  }
};
async function samplePdf(page,lang){
  const c=samples[lang];
  await page.setViewportSize({width:794,height:1123});
  await page.setContent(`<!doctype html><html lang="${lang}"><meta charset="utf-8"><title>${c.title} · ${c.label} | HarnessLoop</title>
  <style>${base}
    @page{size:A4;margin:0}
    html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
    body{padding:44px 55px;height:296mm;display:flex;flex-direction:column}
    header{padding-bottom:18px;border-bottom:1px solid #cdd2c7;margin-bottom:30px}
    header span{font-weight:600;color:#99482f}
    h1{font-size:48px;margin:12px 0 8px}
    p,td{color:#485449}
    aside{color:#f4f5ed;background:#25352c;border-radius:12px;padding:22px 26px;margin-top:24px}
    aside p{color:#e3ebdc;margin-top:6px}
    h2{font-size:24px;letter-spacing:-.02em;font-weight:600;line-height:1.22}
    main h2{margin:26px 0 13px}
    table{border-collapse:collapse;text-align:left;font-size:15px}
    td,th{border-bottom:1px solid #cdd2c7;vertical-align:top;padding:14px 14px 14px 0}
    th{padding:10px 0;color:#586058;text-transform:uppercase;font-size:13px;letter-spacing:.06em}
    td:first-child{width:17%;font-weight:650;color:#212922;font-size:19px}
    td:nth-child(2){width:38%}
    td:last-child{padding-right:0}
    td span{font-size:14px;display:block;color:#99482f}
    tr:last-child td span{color:#586058}
    main p{display:flex;gap:14px;margin:9px 0;font-size:15px}
    b{color:#99482f;font-variant-numeric:tabular-nums}
    .scope{border-left:2px solid #99482f;padding-left:14px;margin:16px 0;font-size:14px}
    footer{font-size:14px;margin-top:auto;border-top:1px solid #cdd2c7;padding-top:16px}
    a{color:#99482f;text-underline-offset:4px;font-weight:600}
  </style>
  <header>${logo}<span>${c.label}</span></header>
  <small>${c.topic}</small><h1>${c.title}</h1><p>${c.summary}</p>
  <aside><h2>${c.decision}</h2><p>${c.detail}</p></aside>
  <main><h2>${c.evidence}</h2>
    <table><thead><tr>${c.cols.map(v=>`<th>${v}</th>`).join('')}</tr></thead>
    <tbody>${c.rows.map(([id,state,src,next])=>`<tr><td>${id}<span>${state}</span></td><td>${src}</td><td>${next}</td></tr>`).join('')}</tbody></table>
    <h2>${c.check}</h2>
    ${c.steps.map((text,i)=>`<p><b>0${i+1}</b>${text}</p>`).join('')}
  </main><p class="scope">${c.note}</p>
  <footer><a href="${c.url}">${c.link} ↗</a><span>harnessloop.ai　 /　 01</span></footer></html>`);
  await page.evaluate(()=>document.fonts.ready);
  const bottom=await page.locator('footer').evaluate(el=>el.getBoundingClientRect().bottom);
  if(bottom>1100)throw Error('Sample overflows A4 at '+bottom);
  const name=lang==='en'?'sample-brief.pdf':'sample-brief-zh.pdf';
  await page.pdf({path:path.join(assets,name),preferCSSPageSize:true,printBackground:true,tagged:true});
}
(async()=>{
  const browser=await chromium.launch({...(process.env.CHROMIUM_PATH ? {executablePath:process.env.CHROMIUM_PATH} : {channel:'chrome'}),headless:true});
  try{
    const page=await browser.newPage();
    for(const lang of ['zh','en']){
      if(!process.argv[2]) await samplePdf(page,lang);
      await shareCards(page,lang);
    }
  }finally{await browser.close()}
})();
