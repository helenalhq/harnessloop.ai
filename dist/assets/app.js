'use strict';
const menu=document.querySelector('.menu');
const navigation=document.querySelector('#navigation');
menu?.addEventListener('click',()=>{
  if(menu.getAttribute('aria-expanded')==='true') return closeMenu();
  menu.setAttribute('aria-expanded','true');
  navigation.classList.add('open');
  navigation.querySelector('a')?.focus({preventScroll:true});
});
document.addEventListener('focusin',event=>{
  if(menu?.getAttribute('aria-expanded')==='true' && event.target!==menu && !navigation.contains(event.target)) closeMenu();
});
// Preserve the destination section across languages without copying query data or input.
const switcher=document.querySelector('a.language');
if(switcher){
  const shared=/^#(?:architecture|freight-(?:assessment|plan|preview|pilot)|contact-email|workflow-diagnosis|hl-service-choices|service-example|service-deliverables|walkthrough|hl-home-(?:solutions|method)|hl-freight-workflow|hl-demo-act-[123]|hl-sample-(?:medical|freight)|faq-[a-z-]+|guide-[a-z-]+|note-[a-z-]+)$/;
  const updateSwitch=()=>{
    const hash=location.hash;
    const anchor=shared.test(hash) && document.getElementById(hash.slice(1));
    switcher.hash=anchor?hash:'';
    if(anchor && hash.startsWith('#faq-')){
      anchor.open=true;
      anchor.querySelector('summary')?.focus({preventScroll:true});
    }
  };
  updateSwitch();
  addEventListener('hashchange',updateSwitch);
  // A question opened by hand should also be linkable in either language.
  document.querySelectorAll('.faq-question > summary').forEach(summary=>{
    summary.addEventListener('click',()=>{
      const item=summary.parentElement;
      const hash='#'+item.id;
      if(item.open && location.hash!==hash)return;
      const next=item.open?'':hash;
      history.replaceState(history.state,'',location.pathname+location.search+next);
      switcher.hash=next;
    });
  });
}
const zh=document.documentElement.lang.startsWith('zh');
const stagesZh=[{title:'基线版本 · v0',status:'未检查',delivery:'15 天',freight:'未确认',note:'基线忽略了“工作日”的限定。所有输出都需要质量检查。',state:'warn'},{title:'检查结果 · v0',status:'需要复核',delivery:'15 天 ⚠',freight:'未确认',note:'规则 Q-02：交付时限必须保留原文时间单位。证据 L4 为“15 个工作日”，当前提取不一致。',state:'warn'},{title:'候选版本 · v1',status:'待独立验证',delivery:'15 个工作日 [L4]',freight:'未确认 [L5]',note:'候选变更：保留原始时间单位，缺失信息不得猜测。本示例字段已修正，整体质量与回归表现尚未验证。',state:'warn'}];
const stagesEn=[{title:'Baseline · v0',status:'Not checked',delivery:'15 days',freight:'Not confirmed',note:'The baseline missed the qualifier “business”. Every extracted field still needs a quality check.',state:'warn'},{title:'Quality check · v0',status:'Review needed',delivery:'15 days ⚠',freight:'Not confirmed',note:'Rule Q-02: preserve the time unit in the source. Line L4 says “15 business days”; the extraction does not match.',state:'warn'},{title:'Candidate · v1',status:'Awaiting independent testing',delivery:'15 business days [L4]',freight:'Not confirmed [L5]',note:'Proposed change: keep the original time unit and do not guess missing information. This field is corrected; overall quality and regressions have not been tested.',state:'warn'}];
const stages=zh?stagesZh:stagesEn;
function showStage(i){const s=stages[i];const out=document.querySelector('#demo-output');if(!out)return;out.innerHTML=`<div class="demohead"><h3>${s.title}</h3><span class="tag">${s.status}</span></div><div class="result-row"><b>${zh?'数量':'Quantity'}</b><span>${zh?'20 台 [L2]':'20 units [L2]'}</span></div><div class="result-row"><b>${zh?'单价':'Unit price'}</b><span>${zh?'CNY 1,200（含税）[L3]':'CNY 1,200 incl. tax [L3]'}</span></div><div class="result-row"><b>${zh?'交付时限':'Delivery'}</b><span class="${s.state}">${s.delivery}</span></div><div class="result-row"><b>${zh?'运费':'Freight'}</b><span>${s.freight}</span></div><p>${s.note}</p>`;out.setAttribute('aria-labelledby',`stage-${i}`);document.querySelectorAll('[data-stage]').forEach((b,index)=>{b.setAttribute('aria-selected',String(i===index));b.setAttribute('tabindex',String(i===index?0:-1));});}
document.querySelectorAll('[data-stage]').forEach((b)=>{b.addEventListener('click',()=>showStage(Number(b.dataset.stage)));b.addEventListener('keydown',(e)=>{if(['ArrowLeft','ArrowRight','Home','End'].includes(e.key)){e.preventDefault();let i=Number(b.dataset.stage);i=e.key==='Home'?0:e.key==='End'?2:(i+(e.key==='ArrowRight'?1:2))%3;document.querySelector(`[data-stage="${i}"]`).focus();showStage(i);}})});showStage(0);
const briefFields=document.querySelector('#brief-form');
if(briefFields){
  const inputs=[...briefFields.querySelectorAll('input,textarea')];
  const genericPlaceholders=inputs.map(input=>input.placeholder);
  const freightBrief=document.querySelector('#freight-assessment');
  const freightNote=freightBrief?.querySelector('[data-freight-note]');
  const briefPanel=document.querySelector('#brief-panel');
  const briefText=document.querySelector('#brief');
  const email=document.querySelector('#email-brief');
  const copyStatus=document.querySelector('#copy-status');
  const recipient='contact@harnessloop.ai';
  const address='mailto:'+recipient;
  const toField=document.querySelector('#brief-to');
  const subjectField=document.querySelector('#brief-subject');
  let isFreight=false, draft='';
  function clearBrief(){
    draft='';
    if(toField)toField.value='';
    if(subjectField)subjectField.value='';
    briefText.textContent='';
    briefPanel.classList.add('hidden');
    email?.setAttribute('href',address);
    copyStatus.textContent='';
  }
  function updateBriefTopic(){
    const next=!!freightBrief && location.hash==='#freight-assessment';
    if(next!==isFreight)clearBrief();
    isFreight=next;
    if(freightNote)freightNote.hidden=!isFreight;
    if(isFreight){
      freightBrief.open=true;
      requestAnimationFrame(()=>{
        if(location.hash==='#freight-assessment')freightBrief.scrollIntoView({block:'start',behavior:'instant'});
      });
    }
    const hints={task:freightBrief?.dataset.freightTask,pain:freightBrief?.dataset.freightPain,criteria:freightBrief?.dataset.freightCriteria};
    inputs.forEach((input,index)=>{input.placeholder=(isFreight&&hints[input.name])||genericPlaceholders[index];});
  }
  updateBriefTopic();
  briefFields.hidden=false;
  addEventListener('hashchange',updateBriefTopic);
  briefFields.addEventListener('input',event=>{
    event.target.setCustomValidity?.('');
    if(draft)clearBrief();
  });
  document.querySelector('#generate-brief')?.addEventListener('click',()=>{
    for(const input of inputs){
      input.setCustomValidity(input.required&&!input.value.trim()?(zh?'请输入内容，不能只填空格。':'Enter a value, not just spaces.'):'');
      if(!input.reportValidity())return;
    }
    const get=key=>inputs.find(input=>input.name===key)?.value.trim()||'';
    const who=get('name');
    const subject=isFreight?freightBrief.dataset.freightSubject:zh?'HarnessLoop 试点需求':'HarnessLoop pilot enquiry';
    const title=isFreight?subject:zh?'HarnessLoop 场景简报':'HarnessLoop pilot brief';
    draft=`${title}\n\n${who?(zh?'联系人：':'From: ')+who+'\n\n':''}${zh?'业务任务：':'Task: '}${get('task')}\n\n${zh?'当前瓶颈：':'Current bottleneck: '}${get('pain')}\n\n${zh?'验收标准：':'Acceptance criteria: '}${get('criteria')}`;
    briefText.textContent=draft;
    if(toField)toField.value=recipient;
    if(subjectField)subjectField.value=subject;
    email?.setAttribute('href',address+'?subject='+encodeURIComponent(subject)+'&body='+encodeURIComponent(draft));
    briefPanel.classList.remove('hidden');
    copyStatus.textContent='';
  });
  for(const [button,value] of [
    ['#copy-brief',()=>draft],
    ['#copy-brief-to',()=>toField?.value],
    ['#copy-brief-subject',()=>subjectField?.value]
  ]){
    document.querySelector(button)?.addEventListener('click',async()=>{
      if(!draft)return;
      const text=value();
      const href=email?.href;
      if(!text)return;
      try{
        await navigator.clipboard.writeText(text);
        if(draft&&email?.href===href)copyStatus.textContent=zh?'已复制，尚未发送。':'Copied. Not sent.';
      }catch{
        if(draft&&email?.href===href)copyStatus.textContent=zh?'无法访问剪贴板，请选中对应文字手动复制。':'Clipboard unavailable. Select the relevant text above and copy it manually.';
      }
    });
  }
}

document.querySelector('#copy-email')?.addEventListener('click',async e=>{const b=e.currentTarget;const label=b.textContent;try{await navigator.clipboard.writeText(b.dataset.email||'');b.textContent=zh?'已复制':'Copied';setTimeout(()=>{b.textContent=label;},2000);}catch{b.textContent=zh?'复制失败，请手动复制':'Copy failed — select manually';}});
function closeMenu(){menu?.setAttribute('aria-expanded','false');navigation?.classList.remove('open');}
if(typeof matchMedia==='function') matchMedia('(max-width:850px)').addEventListener('change',closeMenu);
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&menu?.getAttribute('aria-expanded')==='true'){closeMenu();menu.focus();}});
document.addEventListener('click',e=>{if(!e.target.closest('header'))closeMenu();});

/* Frosted sticky header: a soft hairline shadow appears only once the page moves. */
const siteHeader=document.querySelector('body>header');
if(siteHeader){const shadow=()=>siteHeader.classList.toggle('is-scrolled',window.scrollY>8);shadow();addEventListener('scroll',shadow,{passive:true});}
