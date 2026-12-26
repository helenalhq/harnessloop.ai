import {ledger, triage} from './triage-rules.mjs';

const en = document.documentElement.lang === 'en';
const t = (zh, english) => en ? english : zh;
const el = id => document.getElementById('tr-' + id);
const labels = {
  booking:t('订舱号','Booking'), bill:t('提单号','B/L'), mbl:t('主单号','MBL'),
  hbl:t('分单号','HBL'), container:t('柜号','Container'),
  job:t('业务编号','Job ID'), reference:t('编号','ID'),
};
const categories = {
  release:[t('放行与扣留','Release & holds'), t('核对最新放行记录。询问放行不代表已放行。','Check the current release record. A question is not clearance.')],
  free:[t('免堆与滞期','Free time & charges'),t('逐柜确认适用的免堆截止日。','Confirm the applicable Last Free Day per container.')],
  schedule:[t('船期与到港','Schedule & arrival'),t('向船司核实最新船期及当地时间。','Verify the latest schedule and local time with the carrier.')],
  pickup:[t('提送货与预约','Pickup & delivery'),t('核实放行、地址和预约时段。','Check release, address and appointment window.')],
  quote:[t('询价与报价','Rates & quotes'),t('核对报价有效期、起运港、目的港、箱型及货好时间。','Check rate validity, origin, destination, equipment and cargo-ready date.')],
  payment:[t('费用与付款','Billing & payment'),t('与原账单及付款记录核对，勿仅凭邮件付款。','Reconcile with billing records before any payment.')],
  documents:[t('文件与单证','Documents'),t('核对文件版本及提交期限。','Check the document version and submission deadline.')],
  booking:[t('订舱','Booking'),t('核实订舱确认及相关截点。','Verify the booking confirmation and cutoffs.')],
  other:[t('待分类','Other'),t('请人工阅读原信，确认对方需要什么。','Review the message and clarify the request.')],
};
const outcomes = {
  candidate: [t('找到一行候选','One candidate'), t('识别出的编号共同指向这一行。请与原信复核。','All recognized IDs point to this row. Verify against the original email.')],
  group: [t('同票多柜，逐柜复核','Multiple containers on one shipment'),t('邮件中的柜号分别匹配同一票下的不同记录。请逐柜确认适用范围。','Each named container matches a separate row on the same shipment. Verify the update for each container.')],
  multiple: [t('多行候选','Multiple rows'),t('编号同时匹配多行。请按柜号或业务编号进一步区分。','Several rows share the IDs. Check the container or job ID.')],
  conflict: [t('编号冲突，暂不归票','Conflicting references'),t('没有一行能匹配全部编号。先确认是否混入其他货票或旧邮件。','No row matches all IDs. Check for other shipments or quoted messages.')],
  unknown: [t('台账未命中','No matching row'),t('请检查编号拼写、列顺序和台账范围。','Check spelling, column order and ledger coverage.')],
  missing: [t('未识别到货运编号','No shipment ID found'),t('请核实是否需要补充编号，不按客户名称推测货票。','Check whether a reference is needed. A customer name alone cannot identify a shipment.')],
  noLedger: [t('已提取编号','References found'),t('未提供台账。粘贴台账后重新运行，即可查看候选货票。','Add your ledger and run again to identify candidate rows.')],
};
const errors = {
  columns:t('请核对分隔符、引号、重复列名和列数。无表头时粘贴三列或四列。','Check delimiters, quotes, duplicate headers and column count. Use three or four columns without headers.'),
  identifier:t('编号须为 3–48 位，包含数字。仅用英文字母、数字和 . / - _ 分隔符。','Use 3–48 characters per ID including a digit. Use letters, digits and . / - _ separators.'),
  emptyRow:t('这一行缺少可用的货运编号，请删除空记录。','This row has no usable shipment ID. Remove empty records.'),
  noRows:t('台账只有表头。请补充数据行或留空。','Add ledger rows below the header or leave the ledger blank.'),
  ledgerSize:t('每次最多 500 行台账、10 万个字符。请分批粘贴。','Paste up to 500 ledger rows and 100,000 characters at a time.'),
  noMail:t('请先粘贴邮件内容。','Paste an email first.'),
  mailSize:t('每次最多 20 封、共 6 万个字符。请拆分邮件。','Split your batch into up to 20 emails and 60,000 characters.'),
  tooMany:t('单封识别到超过 40 个编号。请按货票拆分。','More than 40 IDs in one email. Split by shipment.'),
};
const rowNumber = n => t('第 ' + n + ' 行','Row ' + n);
const line = i => t('邮件 ' + (i+1),'Email ' + (i+1));
const sep = t('、',', ');
const none = t('无','None');
const quoteNote = t('已略过部分历史引用。仍请核对原信。','Some quoted text was skipped. Check the original.');
const demoText = el('demo').textContent;
const backText = el('back').textContent;
const sampleLabel = t('示例','Sample');
const work = {mail:'', ledger:'', batch:[], skipped:[], index:0};
let current = work;
const sample = () => current !== work;

function followup(result) {
  const type = result.evidence[0]?.type;
  const parts = result.refs.map(r=>r.value).join(sep);
  if (result.status === 'conflict') return t('来信中的编号未能对应同一行记录。烦请按货票确认下列编号的对应关系。','Could you confirm which IDs belong together for each shipment? ') + parts;
  if (result.status === 'multiple') return t('烦请确认这封邮件具体适用于哪些柜号或业务编号？相关编号为 ','Which containers or job IDs does this update cover for ') + parts + t('。','?');
  if (type === 'quote' && /\b(?:holds?|holding|held)\b|保价|锁价/i.test(result.current)) {
    return t('请确认可保留的运价、有效期和适用条件。','Could you confirm the rate you can hold, its validity period and applicable conditions?');
  }
  if (type === 'quote') return t('请确认起运港、目的港、箱型、箱量和货好日期，以便核价。','Could you confirm origin, destination, equipment type, quantity and cargo-ready date for the quote?');
  if (['missing','unknown'].includes(result.status)) return t('烦请提供或核实这票货的订舱号、提单号或柜号，以便我们核对。','Could you confirm the booking, bill of lading or container number so we can check the shipment?');
  const question = {
    schedule:t('请确认最新的预计时间和所在时区。','Could you confirm the updated schedule and time zone?'),
    release:t('请确认最新放行状态及尚未解除的限制。','Could you confirm the release status and any outstanding holds?'),
    free:t('请按柜号确认适用的免堆截止日和通知来源。','Could you confirm the storage LFD and source for each container?'),
    pickup:t('请确认提送货地点及可预约时段。','Could you confirm the location and appointment window?'),
    documents:t('请确认文件版本和提交期限。','Could you confirm the document version and submission deadline?'),
    booking:t('请确认订舱状态和相关截点。','Could you confirm the booking status and cutoffs?'),
    payment:t('请确认相关账单号及费用明细。','Could you confirm the invoice number and itemized charges?'),
  };
  return parts + ' — ' + (question[type] || t('请确认需要我们跟进的事项。','Could you clarify the action needed from us?'));
}

function report(result,i) {
  const {evidence,refs,rows,status,unknown,quoted} = result;
  const topics = evidence.length ? evidence : [{type:'other',word:''}];
  const records = rows.map(row => [rowNumber(row.line), ...Object.keys(labels)
    .filter(k=>row[k]).map(k=>labels[k]+' '+row[k])].join(' · '));
  const facts = [
    [t('分类依据','Topics & evidence'),topics.map(({type,word})=>categories[type][0]+(word ? ' · “'+word+'”' : '')).join('\n')],
    [t('来信编号','Email references'),refs.map(r=>labels[r.kind]+' '+r.value).join(' · ') || none],
  ];
  if (unknown.length) facts.push([t('未匹配','Unmatched'),unknown.join(sep)]);
  if (records.length) facts.push([status === 'conflict' ? t('仅部分匹配','Partial matches') : t('台账候选','Ledger candidates'), records.join('\n')]);
  const skipped = current.skipped.length;
  if (skipped) facts.push([t('无编号，已跳过的台账行','Skipped ledger rows without IDs'),current.skipped.join(sep)]);
  const next = topics.map(({type})=>categories[type][1]).join(' ');
  const heading = (sample()?sampleLabel+' · ':'') + line(i) + ' · ' + outcomes[status][0];
  const reason = outcomes[status][1] + (quoted ? ' '+quoteNote : '') +
    (skipped ? t(' 已跳过 '+skipped+' 行无编号记录。',' Skipped '+skipped+' ledger '+(skipped===1?'row':'rows')+' without IDs.') : '');
  const ask = followup(result);
  const summary = [heading,reason,...facts.map(([key,val])=>key+' — '+val),next,ask].join('\n');
  return {facts,next,reason,ask,summary,records};
}

function node(tag, text) {
  const element = document.createElement(tag);
  element.textContent = text;
  return element;
}
function clearFeedback() {
  el('feedback').textContent = '';
  el('fallback').hidden = true;
  el('fallback').value = '';
}
function select(index) {
  current.index = index;
  const result = current.batch[index];
  const data = report(result,index);
  clearFeedback();
  [...el('picker').children].forEach((b,i)=>b.setAttribute('aria-pressed', String(index===i)));
  el('preview').textContent = current.batch.length > 1 ? result.preview : '';
  el('state').textContent = outcomes[result.status][0];
  el('reason').textContent = data.reason;
  el('facts').replaceChildren(...data.facts.flatMap(([k,v])=>[node('dt',k),node('dd',v)]));
  el('next').replaceChildren(node('strong',t('下一步','Next step')),node('p',data.next));
  const prompt = node('details','');
  prompt.append(node('summary',t('预览追问','Preview follow-up')),node('p',data.ask));
  el('next').append(prompt);
}

function render() {
  const n = current.batch.length;
  el('error').hidden = true;
  el('error').textContent = '';
  el('sample-note').hidden = !sample();
  el('clear').textContent = sample() ? t('退出示例','Exit example') : t('清空','Clear all');
  for (const k of ['mail','ledger']) el(k).readOnly = sample();
  el('run').hidden = sample();
  el('demo').setAttribute('aria-pressed',String(sample()));
  el('demo').textContent = sample() ? t('返回我的记录','Back to my entries')+' ↩' : demoText;
  el('back').textContent = sample() ? t('查看示例原文','View sample emails')+' ↑' : backText;
  el('empty').hidden = !!n;
  el('results').hidden = !n;
  el('count').textContent = n ? (sample() ? sampleLabel+' · ' : '')+n+t(' 封邮件',n===1?' email':' emails') : '';
  el('picker').replaceChildren();
  clearFeedback();
  cancelBrief?.();
  el('brief').hidden = !n || sample();
  if (!n) {
    for (const key of ['preview','state','reason','facts','next']) el(key).replaceChildren();
    return;
  }
  current.batch.forEach((r,i)=>{
    const b = node('button',line(i));
    b.type='button';
    b.setAttribute('aria-label',line(i)+' · '+outcomes[r.status][0]);
    b.addEventListener('click',()=>select(i));
    el('picker').append(b);
  });
  select(current.index);
}
function run(index=0) {
  current.index = index;
  for (const k of ['mail','ledger']) current[k] = el(k).value;
  try {
    const data = ledger(current.ledger);
    current.batch = triage(current.mail,data);
    current.skipped = data.skipped;
  } catch (error) {
    current.batch = [];
    render();
    el('error').textContent = (error.line ? rowNumber(error.line)+' · ' : '') + (errors[error.message] || t('请检查输入格式。','Check the input format.'));
    el('error').hidden = false;
    const input = el(['noMail','mailSize','tooMany'].includes(error.message)?'mail':'ledger');
    input.focus();
    return;
  }
  render();
  if (!sample()) document.dispatchEvent(new Event('hl-triage-run'));
  el('output').focus({preventScroll:true});
  if (matchMedia('(max-width: 900px)').matches) el('output').scrollIntoView({block:'start'});
}

for (const k of ['mail','ledger']) {
  el(k).addEventListener('input',()=>{
    current[k] = el(k).value;
    if (current.batch.length || !el('error').hidden) {
      current.batch = [];
      current.index = 0;
      render();
    }
  });
}
function switchMode(index) {
  if (sample()) current = work;
  else current = {mail:el('example-mail').content.textContent,ledger:el('example-rows').content.textContent,batch:[],index};
  for (const k of ['mail','ledger']) el(k).value = current[k];
  if (sample()) run(index);
  else render();
}
el('demo').onclick = ()=>switchMode(0);
el('try').onclick = ()=>switchMode(1);
el('run').onclick = ()=>run();
el('clear').onclick = ()=>{
  if (sample()) switchMode(0);
  else if ((!work.mail && !work.ledger) || window.confirm(t('清除本页的来信、台账和结果？','Clear emails, ledger and results from this page?'))) {
    Object.assign(work,{mail:'',ledger:'',batch:[],skipped:[],index:0});
    el('mail').value = el('ledger').value = '';
    render();
  }
  el('mail').focus();
};

function usedExport() {
  if (!sample()) document.dispatchEvent(new Event('hl-triage-export'));
}
async function copy(askOnly) {
  const selected = current.batch[current.index];
  const data = report(selected, current.index);
  const text = askOnly ? (sample() ? sampleLabel+' · ' : '')+data.ask : data.summary;
  clearFeedback();
  try {
    await navigator.clipboard.writeText(text);
    if (current.batch[current.index] !== selected) return;
    usedExport();
    el('feedback').textContent = t('已复制。请先核实再使用。','Copied. Review before use.');
  } catch {
    if (current.batch[current.index] !== selected) return;
    el('fallback').value = text;
    el('fallback').hidden = false;
    el('fallback').select();
    el('feedback').textContent = t('请选择文字手动复制。','Select the text to copy manually.');
  }
}
el('copy').onclick = ()=>copy(false);
el('ask').onclick = ()=>copy(true);
el('save').onclick = ()=>{
  const rows = [[t('序号','Email'),t('分类','Topics'),t('状态','Status'),t('来信编号','References'),
    t('未匹配编号','Unmatched IDs'),t('相关台账行','Related rows'),t('说明','Review'),t('下一步','Next step'),t('追问','Follow-up')]];
  current.batch.forEach((r,i)=>{
    const data = report(r,i);
    rows.push([(sample()?sampleLabel+' ':'')+line(i),data.facts[0][1],outcomes[r.status][0],
      data.facts[1][1],r.unknown.join(sep),data.records.map((s,j)=>j===0?s:'   '+s).join('\n'),data.reason,data.next,data.ask]);
  });
  // No subject or body. Quote every field and protect spreadsheet formula prefixes.
  const cell = s => '"' + s.replace(/^(\s*[=+@-])/,"'$1").replaceAll('"','""') + '"';
  const csv = rows.map(row=>row.map(cell).join(',')).join('\r\n');
  const link = document.createElement('a');
  link.href = URL.createObjectURL(new Blob(['\ufeff',csv],{type:'text/csv;charset=utf-8'}));
  link.download = 'freight-triage-' + (sample()?'example-':'') + (en?'en':'zh') + '.csv';
  link.click();
  setTimeout(()=>URL.revokeObjectURL(link.href),30000);
  usedExport();
  el('feedback').textContent = t('导出内容包含货运编号，不含原邮件。','Export includes shipment IDs and excludes raw emails.');
};
let cancelBrief;
el('brief').onclick=()=>{
  if (sample() || !current.batch.length) return;
  const brief=window.open(t('/freight-morning-brief/','/en/freight-morning-brief/')+'#from-triage','_blank');
  const note=el('feedback');
  if(!brief) {
    note.textContent=t('请允许本站打开新标签页再试。','Allow a new tab for this site and try again.');
    return;
  }
  el('brief').disabled=true;
  const ready=event=>{
    if(event.origin!==location.origin || event.source!==brief || event.data?.type!=='hl-brief-ready') return;
    brief.postMessage({type:'hl-triage-rows',mail:current.mail,text:current.ledger},location.origin);
    cancelBrief();
    note.textContent=t('已带入新标签页。后续修改需重新带入。','Sent to the brief tab. Reopen to include later edits.');
  };
  const timer=setTimeout(()=>{
    cancelBrief();
    note.textContent=t('晨报页面未连接，请重试。','Could not connect to the brief. Try again.');
  },20000);
  cancelBrief=()=>{
    clearTimeout(timer);
    window.removeEventListener('message',ready);
    el('brief').disabled=false;
    cancelBrief=null;
  };
  window.addEventListener('message',ready);
};
render();
el('app').hidden = false;
