import {createBrief, snapshot, change, assign, words, choice, fields, options, identifier, matrix, copyText, sampleData} from './brief-rules.mjs';
import {readLedgerFile, workbook} from './brief-files.mjs';
import {readMailFiles} from './brief-mail.mjs';

const en=document.documentElement.lang==='en';
const t=(zh,english)=>en?english:zh;
const w=words(en);
const el=k=>document.getElementById('mb-'+k);
const node=(tag,text='',cls='')=>{
  const n=document.createElement(tag);
  n.textContent=text;
  if(cls) n.className=cls;
  return n;
};
function button(label,fn,cls='') {
  const b=node('button',label,cls);
  b.type='button';
  b.onclick=fn;
  return b;
}
function today() {
  const d=new Date();
  return [d.getFullYear(),d.getMonth()+1,d.getDate()].map(n=>String(n).padStart(2,'0')).join('-');
}

const errors={
  empty:t('请先粘贴邮件或台账，也可以导入文件。','Add emails or a ledger, or import a file.'),
  noMail:t('未找到邮件正文。','No email text found.'),
  date:t('请选择有效的码头当地核对日期。','Choose a valid terminal-local review date.'),
  columns:t('请核对表头、分隔符、引号和列数。无表头时需三列或四列。','Check headers, delimiters, quotes and column count. Use 3 or 4 columns without headers.'),
  identifier:t('编号限 3–48 位，须含数字，仅用英文字母、数字及 . / - _ 分隔符。','Use 3–48 letters, digits and . / - _ separators with at least one digit per ID.'),
  emptyRow:t('没有可用的货运编号。请核实表头和数据。','No usable shipment IDs. Check the headers and rows.'),
  noRows:t('台账只有表头，请添加数据或清空台账。','Add rows below the header or clear the ledger.'),
  ledgerSize:t('台账上限为 500 行、64 列、10 万字符。','Ledger limit is 500 rows, 64 columns and 100,000 characters.'),
  mailSize:t('每批最多 20 封邮件，共 6 万字符。','Use up to 20 messages and 60,000 characters per batch.'),
  tooMany:t('单封超过 40 个编号，请分票处理。','More than 40 IDs in an email. Split by shipment.'),
  mailFile:t('请用 TXT 或 EML 文件，或直接粘贴正文。','Choose valid TXT or EML files or paste the messages.'),
  mailPlain:t('未找到纯文本邮件，请直接粘贴正文。','No plain-text part found. Paste the email text.'),
  mailEncoding:t('无法解码邮件，请粘贴正文或使用 UTF-8 文本。','Cannot decode this email. Paste it or use UTF-8 text.'),
  mailFileSize:t('单个邮件文件最多 2 MiB，总计最多 6 MiB。','Use up to 2 MiB per email file and 6 MiB total.'),
  fileSize:t('请使用不超过 5 MiB 的台账文件。','Use a ledger file up to 5 MiB.'),
  fileType:t('请选择 XLSX、CSV、TSV 或 TXT 台账。','Choose an XLSX, CSV, TSV or TXT ledger.'),
  fileFormat:t('请检查文件格式、加密或编码。也可以从 Excel 复制数据直接粘贴。','Check format, encryption and encoding or paste the spreadsheet values directly.'),
  fileFormula:t('工作表含公式，请先复制为值再导入。','Spreadsheet formulas detected. Paste values only.'),
  duplicateChecker:t('台账包含已带入的柜号，请先移除重复记录后重试。','A checker ID also appears in the ledger. Remove the duplicate first.'),
};
function problem(error) {
  const msg=el('error');
  msg.hidden=!error;
  msg.textContent=error? (error.line?w.row(error.line)+' · ':'')+(errors[error.message]||
    t('请核实内容或尝试分批处理。','Check your data or try a smaller batch.')):'';
  if (error) msg.scrollIntoView({block:'nearest'});
}
let plan, mine, lastInputs, seed=[], dirty=false, busy=false, selected, items, revision=0;
function track(name) {
  if (!plan.sample) document.dispatchEvent(new Event('hl-brief-'+name));
}
const sourceName=r=>r.row.checker?w.seed(r.row.checker):w.row(r.row.line);
const currentInputs=()=>({text:el('ledger').value,mail:el('mail').value,date:el('date').value,seed});
function showInput() {
  problem(null);
  el('intro').hidden=el('input').hidden=el('example').hidden=false;
  el('report').hidden=true;
  el('info').textContent='';
  el('date').focus({preventScroll:true});
  el('intro').scrollIntoView({block:'start'});
  el('list').replaceChildren();
  el('detail').replaceChildren();
  feedback();
  plan=null;
  items=[];
}
function run(sample=false) {
  if (busy) return;
  problem(null);
  const input=currentInputs();
  if (sample) plan=createBrief(sampleData(en));
  else {
    const unchanged=lastInputs && Object.keys(input).every(k=>input[k]===lastInputs[k]);
    if (!unchanged) {
      if (dirty && !confirm(t('重新生成会替换上一次晨报中的手工调整，继续吗？','Regenerate and replace your edits to the previous brief?'))) return;
      try {
        mine=createBrief(input);
      } catch (error) {problem(error);return}
      lastInputs=input;
      dirty=false;
    }
    plan=mine;
    track('generate');
    if (plan.emails.length && plan.records.length) track('combined');
  }
  el('intro').hidden=el('input').hidden=el('example').hidden=true;
  el('report').hidden=false;
  el('info').textContent='';
  el('back').textContent='← '+(sample?t('退出示例','Exit sample'):t('返回输入 / 添加资料','Edit or add inputs'));
  el('mode').textContent=sample?t('虚构示例 · 修改不影响自己的记录','Sample data · Your entries are separate'):
    t('仅保留在当前页面','Kept only in this tab');
  const {emails,records}=plan;
  el('meta').textContent=[sample?w.example:'',plan.date,t(emails.length+' 封邮件',emails.length===1?'1 email':emails.length+' emails'),
    t(records.length+' 条货运记录',records.length===1?'1 ledger row':records.length+' ledger rows')].filter(Boolean).join('  /  ');
  selected=null;
  el('filter').value='all';
  refresh(true);
  el('title').focus({preventScroll:true});
  el('report').scrollIntoView({block:'start'});
}

function feedback(message='') {
  revision++;
  el('feedback').textContent=message;
  el('fallback').hidden=true;
  el('fallback').value='';
}
function refresh(draw=false) {
  items=snapshot(plan,en);
  feedback();
  const counts=[0,0,0,0];
  const labels=[t('提柜受限','Blocked'),t('日期风险','Date risk'),t('待归票','Unassigned'),t('其他复核','Other checks')];
  for(const item of items) counts[Math.min(3,item.rank)]++;
  el('counts').replaceChildren(...labels.map((name,i)=>{
    const line=node('div');
    line.append(node('b',counts[i]),node('span',name));
    return line;
  }));
  const filter=el('filter').value;
  const visible=items.filter(i=>filter==='all'||(filter==='urgent' && i.rank<2)||
    (filter==='loose' && i.rank===2)||(filter==='checks' && i.rec.check));
  if(draw && !visible.some(i=>i.key===selected)) selected=visible[0]?.key;
  const list=el('list');
  const scroll=list.scrollTop;
  list.replaceChildren(...visible.map(item=>{
    const b=button('',()=>{
      selected=item.key;
      for (const other of list.children) other.setAttribute('aria-pressed',String(b===other));
      details(item.key);
      el('detail').focus({preventScroll:true});
      if(matchMedia('(max-width: 850px)').matches) el('detail').scrollIntoView({block:'start'});
    });
    b.dataset.key=item.key;
    b.dataset.rank=item.rank;
    b.setAttribute('aria-pressed',String(item.key===selected));
    const top=node('span','','mb-line');
    top.append(node('strong',item.title),node('span',item.label,'mb-tag'));
    b.append(top,node('span',item.topics||item.evidence,'mb-sub'),node('span',item.rec.action||item.next,'mb-snippet'));
    return b;
  }));
  if(!visible.length) list.append(node('p',t('此分类暂时没有记录。','Nothing in this view.')));
  list.scrollTop=draw?0:scroll;
  if(draw) details(selected);
  else risk(items.find(i=>i.key===selected));
}
function risk(item) {
  const area=el('risk');
  if (!area || !item) return;
  area.dataset.rank=item.rank;
  area.replaceChildren(node('strong',[item.label,item.timing].filter(Boolean).join(' · ')),node('p',item.issues.join(' · ')||item.next));
  if (item.followups) area.append(node('p',t('邮件跟进 · ','Email follow-ups · ')+item.followups));
  el('action').placeholder=item.next;
}
function edit(item,key) {
  const rec=item.rec;
  const label=node('label',w[key]);
  let input;
  if (options[key]) {
    input=node('select');
    for (const value of options[key]) {
      const opt=new Option(choice(key,value,w),value);
      input.add(opt);
    }
  } else {
    input=node('input');
    input.type=['pickup','original','notice','review'].includes(key)?'date':'text';
    if(input.type==='date') {input.min='1000-01-01';input.max='9999-12-31'}
    else input.maxLength=key==='action'?240:64;
  }
  input.value=rec.check?.[key] ?? rec[key];
  input.id='mb-'+key;
  input.autocomplete='off';
  input.spellcheck=false;
  label.append(input);
  input.addEventListener('input',()=>{
    if(!plan.sample) dirty=true;
    change(rec,key,input.validity.valid?input.value:'');
    if (rec.check) syncChoices(rec);
    refresh();
  });
  return label;
}
function syncChoices(rec) {
  const source=el('source');
  for (const opt of source.options) opt.disabled=opt.value!=='unknown' && !rec.check[opt.value];
  source.value=rec.check.source;
  el('slot').value=rec.check.slot;
}

function mailPanel(e) {
  const fold=node('details','','mb-mail');
  if(!e.targets.length) fold.open=true;
  const summary=node('summary',w.mail+' '+(e.n+1)+' · '+w.checks[e.manual&&e.targets.length?'manual':e.status]);
  fold.append(summary,node('p',e.current||t('未找到新正文','No current message text'),'mb-preview'));
  const evidence=[...e.evidence.map(v=>w.topics[v.type]+' · “'+v.word+'”'),...e.refs.map(r=>(w[r.kind]||'ID')+' '+r.value),...e.hints];
  if (evidence.length) fold.append(node('p',evidence.join(' / ')));
  if(e.quoted) fold.append(node('p',t('已略过部分历史引用。','Some quoted text was skipped.')));
  if (!plan.records.length) {
    fold.append(node('p',t('返回输入并添加台账后可逐柜归票。','Go back and add a ledger to link shipments.')));
    return fold;
  }
  const box=node('div','','mb-match');
  const label=node('label',t('核实后调整归票','Review shipment links'));
  const select=node('select');
  const candidates=new Set(e.rows);
  select.add(new Option(t('选择台账行','Choose a ledger row'),''));
  const targets=plan.records.map((rec,i)=>({rec,i,suggested:candidates.has(rec.row)}));
  targets.sort((a,b)=>Number(b.suggested)-Number(a.suggested));
  for(const {rec,i,suggested} of targets) {
    const ids=fields.map(k=>rec.row[k]).filter(Boolean);
    select.add(new Option((suggested?'• ':'')+[sourceName(rec),...ids].join(' / '),i));
  }
  label.append(select);
  function apply(targets) {
    assign(plan,e.n,targets);
    selected=targets.length?'r'+targets[0]:'e'+e.n;
    if (!plan.sample) dirty=true;
    if(targets.length) track('link');
    el('filter').value='all';
    refresh(true);
    el('detail').focus({preventScroll:true});
  }
  const link=button(t('确认归票','Link row'),()=>{
    if (select.value!=='') apply([...new Set([...e.targets,Number(select.value)])]);
  });
  link.disabled=true;
  select.onchange=()=>{link.disabled=select.value===''};
  box.append(label,link);
  if (e.targets.length) {
    const targets=node('div','','mb-targets');
    for (const i of e.targets) {
      const rec=plan.records[i];
      const remove=button(sourceName(rec)+' · '+identifier(rec.row,w)+' ×',()=>apply(e.targets.filter(j=>i!==j)));
      remove.setAttribute('aria-label',t('解除归票 ','Unlink ')+remove.textContent.slice(0,-1));
      targets.append(remove);
    }
    fold.append(targets,node('p',t('点 × 解除错误关联。选择另一行会追加关联。','Remove incorrect links with ×. Selecting another row adds a link.')));
  }
  fold.append(box);
  return fold;
}

function details(key) {
  const pane=el('detail');
  pane.replaceChildren();
  const item=items.find(i=>i.key===key);
  if(!item) {
    pane.append(node('p',t('切换筛选条件可查看其他记录。','Select another filter to view records.')));
    return;
  }
  const {rec}=item;
  const strip=node('div','','mb-line');
  strip.append(node('h3',item.title),node('small',item.evidence));
  pane.append(strip);
  if(rec.check) {
    const ids=fields.filter(k=>rec.row[k]).map(k=>w[k]+' '+rec.row[k]);
    pane.append(node('p',ids.join(' · '),'mb-ids'));
  }
  const warnings=node('div');
  warnings.id='mb-risk';
  pane.append(warnings);
  if(item.mails.length) {
    const mails=node('div','','mb-emails');
    for(const e of item.mails) mails.append(mailPanel(e));
    pane.append(mails);
  }
  function group(names,cls) {
    const line=node('div','','mb-fields '+cls);
    line.append(...names.map(k=>edit(item,k)));
    pane.append(line);
  }
  if(rec.check) {
    group(['review','pickup','original','notice','source'],'mb-dates');
    group(['carrier','customs','terminal','slot'],'mb-status');
    syncChoices(rec);
  }
  group(['owner','due','action'],'mb-follow');
  risk(item);
  const back=button(t('返回清单 ↑','Back to list ↑'),()=>{
    el('filter').focus({preventScroll:true});
    el('list-title').scrollIntoView({block:'start'});
  },'mb-tolist');
  pane.append(back);
}
function clearSeed() {
  seed=[];
  el('imported').hidden=true;
  el('imported').replaceChildren();
}
function reset() {
  if ((el('mail').value||el('ledger').value||seed.length) &&
      !confirm(t('清除全部输入与这份晨报？','Clear all entries and this brief?'))) return;
  mine=lastInputs=null;
  dirty=false;
  clearSeed();
  el('ledger').value=el('mail').value='';
  el('date').value=today();
  showInput();
}
function block(value) {
  busy=value;
  for(const key of ['run','example','reset','open-mail','open-ledger','mail','ledger','date']) el(key).disabled=value;
}
for(const key of ['mail','ledger']) {
  const picker=el('file-'+key);
  el('open-'+key).onclick=()=>picker.click();
  picker.onchange=async()=>{
    const files=[...picker.files];
    picker.value='';
    if (!files.length || busy) return;
    problem(null);
    block(true);
    el('info').textContent=t('正在本机读取…','Reading locally…');
    try {
      const text=key==='mail'?await readMailFiles(files):await readLedgerFile(files[0]);
      el('info').textContent='';
      if (el(key).value && !confirm(t('用导入内容替换此栏原有内容？','Replace the contents of this field?'))) return;
      el(key).value=text;
      el('info').textContent=t('已导入，请核对内容和日期。','Imported. Check the contents and date.');
    } catch(error) {
      el('info').textContent='';
      problem(error);
    } finally {block(false)}
  };
}
el('copy').onclick=async()=>{
  const data=copyText(plan,en);
  feedback();
  const stamp=revision;
  try {
    await navigator.clipboard.writeText(data);
    if(stamp!==revision) return;
    track('copy');
    feedback(t('晨报已复制，请复核后再分享。','Brief copied. Review before sharing.'));
  } catch {
    if(stamp!==revision) return;
    feedback(t('请选择文字手动复制。','Copy the selected text manually.'));
    el('fallback').hidden=false;
    el('fallback').value=data;
    el('fallback').select();
  }
};
el('save').onclick=()=>{
  try {
    const link=node('a');
    link.href=URL.createObjectURL(workbook(matrix(plan,en)));
    link.download='freight-brief-'+(plan.sample?'sample-':'')+plan.date+'-'+(en?'en':'zh')+'.xlsx';
    link.click();
    setTimeout(()=>URL.revokeObjectURL(link.href),30000);
    track('excel');
    feedback(t('已请求下载，文件包含编号和手填内容。','Download requested. The file includes IDs and your notes.'));
  } catch {
    feedback(t('无法生成工作簿，请先复制晨报或分批处理。','Could not create the workbook. Copy your brief or split the batch.'));
  }
};
el('filter').onchange=()=>refresh(true);
el('date').value=today();
el('run').onclick=()=>run();
el('example').onclick=()=>run(true);
el('reset').onclick=reset;
el('back').onclick=showInput;
el('example').hidden=false;
el('app').hidden=false;

// One transfer per explicit action. No message text in URLs or browser storage.
function receive() {
  const opener=window.opener;
  const fromChecker=location.hash==='#from-checker';
  if(!opener || (!fromChecker && location.hash!=='#from-triage')) return;
  block(true);
  el('info').textContent=t('正在接收原页面的输入…','Receiving entries from your other tab…');
  const end=()=>{
    window.removeEventListener('message',onMessage);
    clearTimeout(timer);
    block(false);
    window.opener=null;
    history.replaceState(null,'',location.pathname+location.search);
  };
  function onMessage(event) {
    if(event.origin!==location.origin || event.source!==opener ||
       event.data?.type!==(fromChecker?'hl-lfd-rows':'hl-triage-rows')) return;
    const {rows,mail,text}=event.data;
    if (fromChecker) {
      if(!Array.isArray(rows)||!rows.length||rows.length>2||!rows.every(s=>s&&typeof s.container==='string'&&
          s.container.length<=48&&[1,2].includes(s.checker))) return;
      seed=rows;
      if (seed[0].review) el('date').value=seed[0].review;
      el('imported').hidden=false;
      el('imported').replaceChildren(node('span',t('已带入逐柜核对记录 ','From the checker ')+
        rows.map(r=>r.container||w.seed(r.checker)).join(', ')),
        button(t('移除','Remove'),clearSeed));
    } else {
      if(typeof mail!=='string'||typeof text!=='string'||mail.length>60000||text.length>100000) return;
      el('mail').value=mail;
      el('ledger').value=text;
    }
    end();
    el('info').textContent='';
    run();
  }
  const timer=setTimeout(()=>{
    end();
    el('info').textContent=t('交接未完成，请从原页面重试。','Transfer timed out. Try again from the original tab.');
  },20000);
  window.addEventListener('message',onMessage);
  opener.postMessage({type:'hl-brief-ready'},location.origin);
}
receive();
