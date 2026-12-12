import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {runInNewContext} from 'node:vm';

const app = readFileSync('dist/assets/app.js', 'utf8');
function setup(lang, hash) {
  const list = ['task','pain','criteria','name'].map(name => ({
    name, value:'', placeholder:'Generic '+name, required:name!=='name', error:'',
    setCustomValidity(error){this.error=error;},
    reportValidity(){return !this.error && (!this.required || this.value.length>0);}
  }));
  const fieldHandlers = {};
  const fields = { querySelectorAll: () => list, addEventListener: (k,f) => {fieldHandlers[k]=f;} };
  const actions = new Map();
  const appEvents = new Map();
  const clicked=id=>({addEventListener:(k,f)=>actions.set(id,f)});
  const panel={shown:false,classList:{add(){panel.shown=false;},remove(){panel.shown=true;}}};
  const msg={textContent:''}, status={textContent:''}, note={hidden:true}, location={hash};
  const email={href:'',setAttribute(_,href){this.href=href;}};
  const details={open:false,scrolled:false,scrollIntoView(){this.scrolled=true;},querySelector:()=>note,dataset:{
    freightSubject:lang==='zh'?'货代智能助手｜安装评估申请':'Freight Assistant | Setup assessment request',
    freightTask:'Freight task',freightPain:'Freight pain',freightCriteria:'Freight criteria'
  }};
  const clipboard={value:'',async writeText(x){this.value=x;}};
  const nodes={
    '#brief-form':fields,'#generate-brief':clicked('generate'),'#copy-brief':clicked('copy'),
    '#brief-panel':panel,'#copy-status':status,'#brief':msg,'#email-brief':email,'#freight-assessment':details,
  };
  runInNewContext(app,{location, requestAnimationFrame:f=>f(), navigator:{clipboard}, addEventListener:(k,f)=>appEvents.set(k,f),
    document:{documentElement:{lang},querySelector:k=>nodes[k],querySelectorAll:()=>[],addEventListener(){}}});
  return {list,panel,email,note,details,clipboard,msg,generate:()=>actions.get('generate')(),copy:()=>actions.get('copy')(),
    input:(i,value)=>{list[i].value=value;fieldHandlers.input?.({target:list[i]});},
    switchHash:hash=>{location.hash=hash;appEvents.get('hashchange')?.();}};
}
for (const lang of ['zh','en']) {
  const p=setup(lang,'#freight-assessment');
  assert.equal(p.details.open,true,'direct link opens the freight brief');
  assert.equal(p.details.scrolled,true,'direct link scrolls to the expanded brief under the header');
  assert.equal(p.note.hidden,false,'freight directions visible');
  assert.equal(p.list[0].placeholder,'Freight task');
  for (let i=0;i<3;i++) p.input(i,'   ');
  p.generate(); assert.equal(p.panel.shown,false,'blank after trimming must not generate a draft');
  ['Synthetic task & scope','Synthetic tools','Synthetic proof'].forEach((x,i)=>p.input(i,x));
  p.generate();
  assert.equal(p.panel.shown,true);
  let mail=new URL(p.email.href);
  assert.equal(mail.pathname,'contact@harnessloop.ai');
  assert.equal(mail.searchParams.get('subject'),p.details.dataset.freightSubject);
  assert.ok(mail.searchParams.get('body').includes('Synthetic task & scope'));
  await p.copy();
  assert.equal(p.clipboard.value,mail.searchParams.get('body'),'only copy mail-ready text');
  p.input(2,'Updated evidence');
  assert.equal(p.panel.shown,false,'editing invalidates an outdated draft');
  p.generate(); mail=new URL(p.email.href);
  assert.match(mail.searchParams.get('body'),/Updated evidence/);
  p.switchHash('#contact-email');
  assert.equal(p.note.hidden,true);
  assert.equal(p.list[0].placeholder,'Generic task');
  assert.equal(p.panel.shown,false);
  p.generate();
  assert.equal(new URL(p.email.href).searchParams.get('subject'), lang==='zh'?'HarnessLoop 试点需求':'HarnessLoop pilot enquiry');
}
console.log('PASS bilingual freight brief: direct entry, blanks, updated draft, matching clipboard/email, generic contact');
