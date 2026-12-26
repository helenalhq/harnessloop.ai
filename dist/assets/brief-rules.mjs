import {ledger, triage} from './triage-rules.mjs';
import {calendarDate, review, releases, updateField} from './lfd-rules.mjs';

export const fields = ['container','job','booking','bill','mbl','hbl'];
export const options = {
  source:['unknown','original','notice'], carrier:['unknown','hold','clear'],
  customs:['unknown','hold','clear'], terminal:['unknown','hold','clear'],
  slot:['unknown','needed','booked','exempt'],
};
const columns = {
  original:['原码头免堆截止','原免堆截止','原截止','免堆截止','Original storage LFD','Original LFD','LFD'],
  notice:['通知中的免堆截止','通知免堆截止','通知截止','Reported storage LFD','Reported LFD','Notice LFD'],
  pickup:['计划提柜','提柜日期','提柜','Pickup date','Planned pickup','Pickup'],
  carrier:['船司状态','船司放行','船司','Carrier status','Carrier release','Carrier'],
  customs:['海关状态','海关放行','海关','Customs status','Customs release','Customs'],
  terminal:['码头状态','码头可提','码头','Terminal status','Terminal availability','Terminal'],
  slot:['提柜预约','预约','Pickup appointment','Appointment','Slot'],
  owner:['负责人','Owner'], due:['复核时间(码头当地时间)','复核时间','Review by (terminal local time)','Review by'],
  action:['下一步','Next check','Next step'],
};
const norm = s => s.normalize('NFKC').toLowerCase().replace(/[\s_-]+/g,'').replace(/日$/,'');
function readRow(row,date,seed) {
  const meta = Object.entries(row.cells || {}).map(([key,value])=>[norm(key),value]);
  const get = name => {
    const names=columns[name].map(norm);
    const values=new Set(meta.filter(([k,v])=>v && names.includes(k)).map(([,v])=>v));
    if (values.size>1) throw Object.assign(Error('columns'),{line:row.line});
    return [...values][0] || '';
  };
  const check = {review:date,source:'unknown'};
  const invalid = [];
  for (const key of ['original','notice','pickup']) {
    const value = get(key);
    check[key] = calendarDate(value) !== null ? value : '';
    if (!check[key] && value && !/^(?:unknown|n\/a|待核实|未知|-)$/i.test(value)) invalid.push(key);
  }
  for (const key of releases) {
    const value = get(key);
    check[key] = /^(?:(?:carrier|customs|terminal) )?(?:hold|on hold|blocked|held|unavailable|not released|未放行|扣留|暂不可提柜|不可提)$/i.test(value) ? 'hold' :
      /^(?:released|clear|cleared|available|已放行|可提柜|可提)$/i.test(value) ? 'clear' : 'unknown';
  }
  const slot = get('slot');
  check.slot = /^(booked|已预约)$/i.test(slot) ? 'booked' : /^(exempt|not required|无需预约)$/i.test(slot) ? 'exempt' :
    /^(needed|未预约|需预约|required)$/i.test(slot) ? 'needed' : 'unknown';
  if (seed) {
    for (const key of ['original','notice','pickup','review']) {
      if (calendarDate(seed[key]) !== null) check[key]=seed[key];
    }
    for (const [key,choices] of Object.entries(options)) {
      if (choices.includes(seed[key])) check[key]=seed[key];
    }
  }
  return {row,check,invalid,owner:get('owner').slice(0,64),due:get('due').slice(0,64),
    action:get('action').slice(0,240), fromChecker:!!seed, fromMail:false};
}

// Only a single labeled calendar date is eligible. Never infer the year or a release.
function dateHints(text) {
  const hints = new Set();
  for (const line of text.split('\n')) {
    if (/[?？]|original|prior|previous|estimated|unconfirmed|cancel|原|预计|待确认|取消|是否/i.test(line)) continue;
    const m = line.match(/(?:\bLFD\b|last free day|免堆截止日?|免堆期)(?:\s*(?:is|extended to|updated to|为|延至|改为|更新为|[:：]))*\s*(\d{4}-\d\d-\d\d)\b/i);
    if (m && calendarDate(m[1]) !== null && (line.match(/\d{4}-\d\d-\d\d/g)||[]).length===1) hints.add(m[1]);
  }
  return [...hints];
}
function infer(plan,index) {
  const record = plan.records[index];
  if ((record.check.notice && !record.fromMail) || record.override || record.fromChecker) return;
  const hints = new Set(plan.emails.filter(e=>e.targets.length===1 && e.targets[0]===index &&
    e.status==='candidate' && e.rows[0]===record.row)
    .flatMap(e=>e.hints));
  record.fromMail=hints.size===1;
  updateField(record.check,'notice',record.fromMail?[...hints][0]:'');
}

export function createBrief({mail='',text='',date,seed=[],sample=false}) {
  if (calendarDate(date)===null) throw Error('date');
  if (!mail.trim() && !text.trim() && !seed.length) throw Error('empty');
  const data=ledger(text);
  const records=data.rows.map(row=>readRow(row,date));
  // A single identical container can be combined. Never erase a hold from either source.
  for (const [n,s] of seed.entries()) {
    const same = records.filter(r=>s.container && r.row.container===s.container);
    if (same.length>1 || same[0]?.fromChecker) throw Error('duplicateChecker');
    const incoming=readRow({container:s.container,checker:s.checker===2?2:n+1},date,s);
    if (!same.length) {records.push(incoming);continue}
    const rec=same[0];
    rec.row.checker=incoming.row.checker;
    rec.fromChecker=true;
    const a=rec.check, b=incoming.check;
    rec.differences=[];
    for (const k of ['original','notice','pickup']) {
      if (a[k] && b[k] && a[k]!==b[k]) rec.differences.push(k+' '+a[k]);
      if (b[k]) a[k]=b[k];
    }
    for (const k of releases) {
      if (a[k]!==b[k] && a[k]!=='unknown' && b[k]!=='unknown') rec.differences.push(k);
      if (a[k]==='hold' || b[k]==='hold') a[k]='hold';
      else if (b[k]!=='unknown') a[k]=b[k];
    }
    a.review=b.review;
    a.source=rec.differences.some(v=>/^(original|notice) /.test(v))?'unknown':b.source;
    if (rec.differences.some(v=>v.startsWith('pickup ')) ||
        (a.slot!==b.slot && a.slot!=='unknown' && b.slot!=='unknown')) a.slot='unknown';
    else if (b.slot!=='unknown' && b.pickup) a.slot=b.slot;
  }
  const positions=new Map(records.map((r,i)=>[r.row,i]));
  for (const r of records) {
    if (!r.row.line && r.fromChecker && r.row.container) {
      data.rows.push(r.row);
      data.lookup.set(r.row.container,[...(data.lookup.get(r.row.container)||[]),{row:r.row,name:'container'}]);
    }
  }
  const emails=mail.trim() ? triage(mail,data).map((r,n)=>{
    const candidates=r.rows.map(row=>positions.get(row));
    const entry={...r,n,manual:false,targets:['candidate','group'].includes(r.status)?candidates.slice():[],
      hints:dateHints(r.current || ''),owner:'',action:'',due:''};
    Object.defineProperty(entry,'current',{value:r.current});
    return entry;
  }) : [];
  const skipped=data.unidentified.map(row=>{
    const {owner,action,due}=readRow(row,date);
    return {line:row.line,owner,action,due};
  });
  const plan={records,emails,skipped,date,sample};
  records.forEach((_,i)=>infer(plan,i));
  if (sample && records[1]) records[1].check.source='original';
  return plan;
}

export function assign(plan,index,targets) {
  const e=plan.emails[index];
  if (!e || targets.some(i=>!Number.isInteger(i) || !plan.records[i])) throw Error('target');
  const previous=e.targets;
  e.targets=[...new Set(targets)];
  e.manual=true;
  for (const i of new Set([...previous,...e.targets])) infer(plan,i);
}
export function change(record,key,value) {
  if (['owner','due','action'].includes(key)) { record[key]=value; return; }
  if (key==='notice') {
    record.override=true;
    record.fromMail=false;
  }
  if (value) record.invalid=record.invalid.filter(k=>k!==key);
  updateField(record.check,key,value);
}

export function sampleData(en) {
  return {date:'2027-05-05',sample:true,
    text: (en?'Booking,B/L,Container,Original LFD,Pickup,Carrier,Customs,Terminal,Slot,Owner':
      '订舱号,提单号,柜号,原截止,计划提柜,船司,海关,码头,预约,负责人')+'\n'+
      (en?'BK-20431,BL-031,BOX-A,2027-05-06,2027-05-07,hold,clear,unknown,booked,Alex\nBK-20431,BL-031,BOX-B,2027-05-06,2027-05-07,clear,clear,clear,booked,Alex\nBK-20432,BL-032,BOX-C,,,,,,,Sam':
        'BK-20431,BL-031,BOX-A,2027-05-06,2027-05-07,未放行,已放行,待核实,已预约,小陈\nBK-20431,BL-031,BOX-B,2027-05-06,2027-05-07,已放行,已放行,可提,已预约,小陈\nBK-20432,BL-032,BOX-C,,,,,,,小林'),
    mail: en?'BOX-A • Storage notice\nLFD extended to 2027-05-08\nCarrier hold still in place.\n---\nBOX-B • Pickup booked for 7 May.\n---\nETA for BOX-C? Please confirm.\n---\nRate request for Shanghai to Long Beach.':
      'BOX-A · 码头免堆通知\n免堆截止日延至 2027-05-08\n船司仍未放行。\n---\nBOX-B · 已预约 5 月 7 日提柜。\n---\n请确认 BOX-C 的到港时间。\n---\n上海至长滩整柜询价，请报价。'};
}

export function words(en) {
  const t=(a,b)=>en?b:a;
  return {
    booking:t('订舱号','Booking'),bill:t('提单号','B/L'),container:t('柜号','Container'),job:t('业务编号','Job ID'),
    mbl:t('主单号','MBL'),hbl:t('分单号','HBL'),
    original:t('原截止','Original LFD'),notice:t('通知截止','Reported LFD'),pickup:t('计划提柜','Pickup date'),
    review:t('核对日','Review date'),source:t('已核实的日期来源','Verified LFD source'),
    carrier:t('船司','Carrier'),customs:t('海关','Customs'),terminal:t('码头可提','Terminal'),slot:t('提柜预约','Appointment'),
    unknown:t('待核实','Unknown'),clear:t('已放行','Released'),hold:t('未放行','On hold'),
    available:t('可提柜','Available'),unavailable:t('不可提','Unavailable'),
    booked:t('已预约','Booked'),needed:t('需预约','Needed'),exempt:t('无需预约','Exempt'),
    action:t('下一步','Next step'),owner:t('负责人','Owner'),due:t('复核时间','Review by'),
    match:t('归票','Match'),mail:t('邮件','Email'),example:t('示例','Example'),
    status:t('处理状态','Review status'),evidence:t('来源','Evidence'),risk:t('需关注','Flags'),topic:t('邮件类别','Topics'),
    checks:{hold:t('提柜受限','Pickup blocked'),late:t('计划晚于截止','Pickup after LFD'),expired:t('已过截止','Past LFD'),
      incomplete:t('待核实','Checks pending'),cutoff:t('当日截点','Check cutoff'),review:t('待最终复核','Final review'),
      missing:t('缺少编号','Missing ID'),multiple:t('多行候选','Multiple rows'),conflict:t('编号冲突','Conflicting IDs'),
      unknown:t('台账未命中','No match'),noLedger:t('未提供台账','No ledger'),
      group:t('同票多柜候选','Multi-container candidate'),candidate:t('候选','Candidate'),manual:t('人工归票','Manually linked')},
    topics:{release:t('放行与扣留','Release & holds'),free:t('免堆与滞期','Free time'),schedule:t('船期与到港','Schedule'),
      pickup:t('提送货','Pickup'),payment:t('费用与付款','Billing'),booking:t('订舱','Booking'),
      documents:t('单证','Documents'),quote:t('询价与报价','Rates'),other:t('待分类','Unclassified')},
    row:n=>t('第 '+n+' 行','Row '+n), seed:n=>t('核对器 ','Checker ')+('AB'[n-1]||n),
  };
}
export function choice(key,value,w) {
  if (key==='terminal' && value!=='unknown') return value==='clear'?w.available:w.unavailable;
  return w[value];
}
export function identifier(row,w) {
  return fields.map(key=>row[key]).find(Boolean) || (row.checker?w.seed(row.checker):w.row(row.line));
}
const unique = values => [...new Set(values.filter(Boolean))].join(' · ');
const mailIds = e=>e.refs.map(ref=>ref.value).join(', ');
export function snapshot(plan,en) {
  const t=(a,b)=>en?b:a;
  const w=words(en);
  const subject = emails=>unique(emails.flatMap(e=>e.evidence.length?e.evidence.map(a=>w.topics[a.type]):[w.topics.other]));
  const mailLabel = e=>w.mail+' '+(e.n+1);
  const list=plan.records.map((rec,i)=>{
    const {row,check:c}=rec;
    const mails=plan.emails.filter(e=>e.targets.includes(i));
    const r=review(c);
    const notes=[];
    const steps=[];
    const warn=(a,b)=>notes.push(t(a,b));
    if (r.blocked.length) {
      notes.push(...r.blocked.map(k=>w[k]+' · '+choice(k,'hold',w)));
      steps.push(t('确认解除限制的条件，暂缓派车','Resolve holds before dispatch'));
    }
    if (r.days<0) warn('已过截止 '+(-r.days)+' 天',(-r.days)+(r.days===-1?' day':' days')+' past LFD');
    if (!c.review) warn('请确认码头当地核对日期','Confirm the terminal-local review date');
    if (r.gap<0) warn('提柜晚于截止日','Pickup after LFD');
    if (r.gap<0 || r.days<0) steps.push(t('核实费用、可否提前或延期','Check charges, earlier pickup or extension'));
    if (r.unconfirmedPast) warn('有未核实的截止日已过','An unverified LFD has passed');
    if (r.confirmed===null) {
      if(r.conflict) warn('两份截止日不一致','LFD dates differ');
      else warn('截止日待确认','Unverified LFD');
      steps.push(t('核实适用免堆截止日','Verify the applicable LFD'));
    }
    if (r.gap===0 || r.days===0) {
      warn('核实当日进闸截点','Verify gate cutoff');
      steps.push(t('确认闸口时间','Verify gate hours'));
    }
    if (!c.pickup || r.pastPickup) warn('提柜计划待更新','Update pickup plan');
    if (r.missing.length) notes.push(t('待核实 ','Check ')+r.missing.map(k=>w[k]).join(' / '));
    if (r.pendingSlot) warn('预约待核实','Check appointment');
    if (!row.container) warn('请补充柜号','Confirm container ID');
    if (rec.invalid.length) notes.push(t('日期未导入 ','Dates not imported ')+rec.invalid.map(k=>w[k]).join(' / '));
    if (rec.fromMail) warn('通知日期来自邮件，需核对原文','Reported LFD read from email. Check the original');
    const hints = [...new Set(mails.flatMap(e=>e.hints))];
    if (hints.some(d=>d!==c.notice)) notes.push(t('另核邮件日期 ','Check email dates ')+hints.join(', '));
    if (mails.some(e=>e.evidence.some(v=>v.type==='release'))) {
      warn('复核最新放行邮件','Recheck release correspondence');
    }
    if (mails.some(e=>e.evidence.some(v=>v.type==='schedule'))) steps.push(t('向船司核对最新船期','Verify schedule with carrier'));
    if (mails.some(e=>e.status==='group')) warn('逐柜核实通知范围','Check notice per container');
    if (rec.differences?.length) notes.push(t('核对器与台账有差异，原台账 ','Checker differs from ledger. Check ledger ')+
      rec.differences.map(v=>v.replace(/^\w+/,k=>w[k])).join(' / '));
    const source=unique([row.line&&w.row(row.line),row.checker&&w.seed(row.checker)]);
    const followups=mails.filter(e=>e.owner||e.due||e.action).map(e=>unique([mailLabel(e),e.owner,e.due,e.action])).join(' / ');
    const state=r.state;
    const dateRisk=r.days<0||r.gap<0||r.unconfirmedPast||r.days===0||r.gap===0||
      r.pastPickup||(r.conflict && r.confirmed===null);
    const rank=state==='hold'?0:dateRisk?1:
      state==='review' && !notes.length?4:3;
    const timing=r.days===null?'':r.days===0?t('今天截止','LFD today'):r.days>0?
      t('距截止 '+r.days+' 天',r.days+(r.days===1?' day':' days')+' to LFD'):'';
    const next=steps.length?unique(steps):notes.length?notes[0]:t('出车前复核闸口安排','Recheck gate before dispatch');
    return {key:'r'+i,rec,mails,rank,state,title:identifier(row,w),label:w.checks[state],issues:notes,timing,
      evidence:unique([source,...mails.map(mailLabel)]),topics:subject(mails),
      match:unique(mails.map(e=>w.checks[e.manual?'manual':e.status])),
      refs:unique(mails.map(mailIds)),next,followups,confirmed:r.confirmed!==null?c[c.source]:''};
  });
  for (const e of plan.emails.filter(e=>!e.targets.length)) {
    const reason=w.checks[e.status];
    const next=e.status==='conflict'?t('按票核实冲突编号','Reconcile conflicting IDs'):
      e.evidence.some(v=>v.type==='quote')?t('确认航线、箱型及货好日','Confirm route, equipment and cargo date'):
      e.status==='multiple'?t('确认具体柜号','Confirm affected containers'):t('补充编号或核对台账','Obtain IDs or check ledger');
    list.push({key:'e'+e.n,rec:e,rank:2,state:e.status,title:mailLabel(e),mails:[e],label:e.manual?t('待重新归票','Link pending'):reason,
      issues:[mailIds(e)||reason],match:reason,topics:subject([e]),evidence:mailLabel(e),refs:mailIds(e),next});
  }
  for (const item of plan.skipped) list.push({key:'s'+item.line,rec:item,rank:2,state:'missing',title:w.row(item.line),
    label:w.checks.missing,mails:[],issues:[t('台账行缺少可用编号','Ledger row has no usable ID')],evidence:w.row(item.line),
    match:w.checks.missing,next:t('核对原始台账并补齐编号','Check the original ledger for missing IDs')});
  return list.sort((a,b)=>a.rank-b.rank);
}

export function matrix(plan,en) {
  const w=words(en);
  const head=[w.review,w.status,w.container,w.owner,w.due,w.action,w.risk,w.evidence,w.match,w.topic,
    ...fields.slice(1).map(k=>w[k]),en?'Email IDs':'邮件中的编号',en?'Email follow-ups':'邮件跟进任务',
    w.original,w.notice,w.source,en?'Verified LFD':'已核实截止日',w.pickup,...[...releases,'slot'].map(k=>w[k])];
  const rows=snapshot(plan,en).map(item=>{
    const {row={},check:c,owner,due,action}=item.rec;
    return [c?c.review:plan.date,(plan.sample?w.example+' · ':'')+item.label,row.container,owner,due,action||item.next,
      unique([item.timing,...item.issues]),item.evidence,item.match,item.topics,...fields.slice(1).map(k=>row[k]),item.refs,item.followups,
      c?.original,c?.notice,c?w[c.source]:'',item.confirmed,c?.pickup,
      ...[...releases,'slot'].map(k=>c?choice(k,c[k],w):'')].map(s=>s||'');
  });
  return [head,...rows];
}

export function copyText(plan,en) {
  const w=words(en);
  const lines=[(plan.sample?w.example+' · ':'')+(en?'Freight exception brief':'货代异常晨报')+' · '+plan.date];
  for (const item of snapshot(plan,en)) {
    const {check:c,owner,due,action,row}=item.rec;
    const ids=row?fields.filter(k=>row[k]).map(k=>w[k]+' '+row[k]):[item.refs];
    const details=c?[c.review!==plan.date && w.review+' '+(c.review||w.unknown),item.timing,c.original&&w.original+' '+c.original,c.notice&&w.notice+' '+c.notice,
      item.confirmed&&(en?'Verified LFD ':'已核实截止日 ')+item.confirmed,c.pickup&&w.pickup+' '+c.pickup,
      ...[...releases,'slot'].map(k=>w[k]+' '+choice(k,c[k],w))]:[];
    lines.push([unique([item.label,...ids]),unique([item.evidence,item.match,item.topics]),
      unique(details),unique(item.issues),unique([owner,due,action||item.next]),item.followups].filter(Boolean).join('\n'));
  }
  lines.push(en?'Verify against source records. No dispatch or release authorization.':'请核对原始凭据。本晨报不构成派车或放行指令。');
  return lines.join('\n\n');
}
