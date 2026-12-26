import {calendarDate, releases, review} from './lfd-rules.mjs';

const en = document.documentElement.lang === 'en';
const t = (zh, english) => en ? english : zh;
const el = id => document.getElementById('lfd-' + id);
const fields = Object.fromEntries([...document.querySelectorAll('#lfd-app [data-field]')]
  .map(input => [input.dataset.field, input]));
const labels = Object.fromEntries(Object.entries(fields).map(([name, input]) =>
  [name, input.labels[0].querySelector('span').textContent]));
const title = i => t('AB'[i] + ' 柜', 'Container ' + 'AB'[i]);
const states = {
  hold: t('存在提柜限制', 'Pickup blocked'),
  expired: t('已过免堆截止日', 'Free time has ended'),
  late: t('提柜计划晚于截止日', 'Pickup after LFD'),
  incomplete: t('还有信息待核实', 'Checks pending'),
  cutoff: t('核实当日截点', 'Check the gate cutoff'),
  review: t('等待最终复核', 'Ready for final review'),
};
const sep = t('、', ', ');
const demoLabel = t('示例', 'Example');
const today = () => {
  const now = new Date();
  return [now.getFullYear(), now.getMonth() + 1, now.getDate()].map(v => String(v).padStart(2,'0')).join('-');
};
function blank(date = today()) {
  return {review: date, pickup: '', original: '', notice: '', source: 'unknown',
    carrier: 'unknown', customs: 'unknown', terminal: 'unknown', slot: 'unknown'};
}
const sample = { ...blank('2027-05-05'), original: '2027-05-06', pickup: '2027-05-07',
  customs: 'clear', slot: 'booked' };
const examples = [
  {...sample, notice: '2027-05-08', carrier: 'hold'},
  {...sample, source: 'original', carrier: 'clear', terminal: 'clear'},
];
const mine = [blank()];
let records = mine;
let index = 0;
let previous = 0;
const demo = () => records !== mine;
const active = () => records[index];
const usable = record => Boolean(record.original || record.notice || record.pickup ||
  [...releases, 'slot'].some(k => record[k] !== 'unknown'));
const choice = (key, value) => [...fields[key].options].find(o => o.value === value).textContent;
const display = value => value || t('未填', 'Not entered');
const restrictions = {
  carrier: t('船司未放行','Carrier hold'),
  customs: t('海关未放行','Customs hold'),
  terminal: t('码头暂不可提柜','Terminal unavailable'),
};

function describe(data) {
  const r = review(data);
  const checks = [];
  const ask = [];
  const add = (kind, text) => checks.push({kind, text});
  let time = t('适用截止日待确认', 'LFD not yet verified');
  if (r.confirmed === null) {
    if (r.conflict) {
      add('warn', t('两个截止日不同。请核对通知适用的柜号和费用项目。',
        'Dates differ. Verify which container and charge the notice covers.'));
      const earlier = [data.original, data.notice].sort()[0];
      if (data.pickup && data.pickup > earlier) {
        add('warn', t('计划提柜晚于较早的日期 ' + earlier + '，请先确认。',
          'Pickup falls after the earlier date (' + earlier + '). Confirm before relying on the later one.'));
      }
    } else add('wait', data.original || data.notice ?
      t('请向相关方确认适用日期，再选择已核实的来源。','Confirm the applicable LFD, then select its verified source.') :
      t('填入免堆截止日，并核实日期来源。','Enter a storage LFD and verify its source.'));
    ask.push(t('当前适用的免堆截止日及依据','the applicable storage LFD and its source'));
  } else {
    const date = data[data.source];
    time = t('免堆截止日 ', 'LFD ') + date;
    if (r.days !== null) {
      const n = Math.abs(r.days);
      const unit = n === 1 ? ' day' : ' days';
      time += ' · ' + (r.days === 0 ? t('当天截止','Due today') : r.days < 0 ?
        t('已过 ' + n + ' 天', n + unit + ' past') : t('还剩 ' + n + ' 天', n + unit + ' left'));
    }
    if (r.days !== null && r.days < 0) {
      add('warn', t('核对日已过截止日。核实费用、延期和限制。','LFD has passed. Check charges, extensions and holds.'));
      ask.push(t('逾期后的费用和限制','any charges and holds after the LFD'));
    } else if (r.days === 0) {
      add('warn',t('今天截止，请核实闸口关闭时间。','LFD is today. Verify gate closing time.'));
    }
    if (r.conflict) add('info', choice('source', data.source) + t('，另一日期仅作留档。','. Keep both dates on file.'));
  }
  if (!data.review) add('wait',t('请补充码头当地核对日。','Enter the terminal-local review date.'));
  if (r.pastPickup) {
    add('warn',t('计划提柜日早于核对日，请更新计划。','Pickup is before the review date. Update the plan.'));
    ask.push(t('最新提柜计划','the revised pickup plan'));
  }
  if (!data.pickup) {
    add('wait', t('补充提柜日，检查是否赶在截止前。','Add a pickup date to compare with the LFD.'));
    ask.push(t('计划提柜日','the planned pickup date'));
  } else if (r.gap !== null && !r.pastPickup) {
    if (r.gap < 0) {
      const n = -r.gap;
      add('warn',t('计划提柜晚于截止日 ' + n + ' 天，请核实费用或改约。',
        'Pickup is ' + n + (n === 1 ? ' day' : ' days') + ' after LFD. Check charges or reschedule.'));
      ask.push(t('能否提前提柜或申请延期','earlier pickup or extension options'));
    } else if (r.gap === 0) {
      add('warn',t('提柜日就是截止日，请核实当天最晚进闸时间。','Pickup is on the LFD. Check the last gate-in time.'));
      ask.push(t('当天最晚进闸时间','the last gate-in time'));
    } else add('ok', t('计划提柜早于截止日。','Pickup is before the LFD.'));
  }
  if (r.blocked.length) {
    const holds = r.blocked.map(k => restrictions[k]).join(sep);
    checks.unshift({kind:'warn',text:t(holds + '，请核实原因和解除条件。', holds + '. Check the reason and next steps.')});
    ask.push(t('如何处理当前限制（' + holds + '）', 'next steps for the restriction (' + holds.toLowerCase() + ')'));
  }
  if (r.missing.length) {
    const missing = r.missing.map(k => labels[k]).join(sep);
    add('wait',t('核实' + missing + '。','Verify ' + missing.toLowerCase() + '.'));
    ask.push(missing.toLowerCase());
  }
  if (!r.missing.length && !r.blocked.length) add('ok',t('已填写船司和海关均放行，码头可提柜。','Releases and availability marked clear.'));
  if (r.pendingSlot) {
    add('wait', data.slot === 'needed' ? t('尚未预约，请落实可用时段。','Book a pickup slot.') :
      t('确认是否需要预约及可用时段。','Check appointment requirements and slots.'));
    ask.push(t('提柜预约要求与可用时段','appointment requirements and open slots'));
  } else add('ok',choice('slot', data.slot) + t('。请在出车前复核闸口安排。','. Recheck gate hours before departure.'));
  const dates = [data.original, data.notice].filter(Boolean);
  const context = r.conflict && r.confirmed === null ?
    t('两份记录的免堆截止日分别是 ', 'The two LFDs on file are ') + dates.join(t(' 和 ', ' and ')) + t('。', '. ') : '';
  const question = context + t('烦请确认', 'Could you confirm ') +
    (ask.length ? ask.join(sep) : t('最新可提状态及闸口开放时间', 'current availability and gate hours')) + t('？','?');
  return {state:states[r.state],time,checks,question};
}

function formatted(questionOnly) {
  const lines = records.map((data,i) => {
    if (!usable(data)) return '';
    const result = describe(data);
    const prefix = (demo() ? demoLabel + ' · ' : '') + title(i);
    if (questionOnly) return prefix + ' — ' + result.question;
    return [prefix + ' · ' + result.state, result.time,
      ...Object.entries(data).map(([key,value]) => labels[key] + ' — ' +
        (fields[key].options ? choice(key,value) : display(value))),
      ...result.checks.map(c => '• ' + c.text), result.question].join('\n');
  }).filter(Boolean);
  if (!questionOnly) lines.push(el('result').querySelector('.lfd-scope').textContent);
  return lines.join('\n\n');
}

function render() {
  const data = active();
  const result = describe(data);
  for (const key of ['original','notice']) {
    const option = fields.source.querySelector('[value="' + key + '"]');
    option.disabled = calendarDate(data[key]) === null;
  }
  el('id').textContent = [demo() && demoLabel, title(index), t('核对结果','Review')].filter(Boolean).join(' · ');
  el('state').textContent = result.state;
  el('time').textContent = result.time;
  el('list').replaceChildren(...result.checks.map(({kind,text}) => {
    const item = document.createElement('li');
    item.dataset.kind = kind;
    item.textContent = text;
    return item;
  }));
  const other = records[1-index];
  el('other').hidden = !other;
  if (other) {
    const summary = describe(other);
    const pickup = other.pickup ? t('计划提柜 ', 'Pickup ') + other.pickup : '';
    const headline = document.createElement('strong');
    headline.textContent = title(1-index) + ' · ' + (usable(other) ? summary.state : t('尚未填写','Empty'));
    el('other').replaceChildren(headline);
    if (usable(other)) el('other').append([pickup, summary.time].filter(Boolean).join(' · '));
  }
  const count = records.filter(usable).length;
  const invalid = Object.values(fields).some(field => !field.validity.valid);
  el('error').hidden = !invalid;
  if (invalid) el('state').textContent = t('请检查日期格式','Check date format');
  const preview = el('result').querySelector('.lfd-preview');
  preview.hidden = !count || invalid;
  preview.querySelector('p').textContent = formatted(true);
  el('copy').textContent = count > 1 ? t('复制双柜清单','Copy both records') : t('复制交接清单','Copy handoff');
  for (const id of ['copy','ask','save']) el(id).disabled = !count || invalid;
  el('clear').textContent = index ? t('移除 B 柜','Remove B') : t('清空 A 柜','Clear A');
  el('feedback').textContent = '';
  el('fallback').hidden = true;
  el('fallback').value = '';
}

function show(i) {
  index = i;
  if (!active()) records.push(blank(records[0].review));
  for (const [key,field] of Object.entries(fields)) field.value = active()[key];
  el('sample').setAttribute('aria-pressed',String(demo()));
  el('sample').textContent = demo() ? t('返回我的记录','Back to my entries') : t('试用双柜示例','Try a two-container example');
  el('demo').hidden = !demo();
  el('a').setAttribute('aria-pressed',String(i === 0));
  el('b').setAttribute('aria-pressed',String(i === 1));
  el('b').textContent = records.length === 2 ? title(1) : t('+ 添加 B 柜','+ Add B');
  el('label').textContent = (demo() ? demoLabel + ' · ' : '') + title(i);
  render();
}

for (const [key,field] of Object.entries(fields)) {
  field.addEventListener('input', () => {
    active()[key] = field.validity.valid ? field.value : '';
    if (key === 'original' || key === 'notice') {
      active().source = fields.source.value = 'unknown';
    }
    render();
  });
}
el('a').onclick = () => { if (index !== 0) show(0); };
el('b').onclick = () => { if (index !== 1) show(1); };
el('sample').onclick = () => {
  if (demo()) {
    records = mine;
    show(previous);
  } else {
    previous = index;
    records = examples.map(row => ({...row}));
    show(0);
  }
};
el('clear').onclick = () => {
  if (usable(active()) && !window.confirm(t('清除本柜输入？另一柜不受影响。','Clear this container? The other record will stay unchanged.'))) return;
  if (index) records.pop();
  else records[0] = blank();
  show(0);
  el('a').focus();
};

async function copy(questionOnly) {
  const text = formatted(questionOnly);
  const sampleMode = demo();
  const feedback = el('feedback');
  try {
    await navigator.clipboard.writeText(text);
    if (!sampleMode) document.dispatchEvent(new Event('hl-lfd-copy'));
    feedback.textContent = t('已复制，请在发送前补上对应柜号。','Copied. Add the container references before sending.');
  } catch {
    const fallback = el('fallback');
    fallback.hidden = false;
    fallback.value = text;
    fallback.select();
    feedback.textContent = t('请选择文本并手动复制。','Select the text and copy it manually.');
  }
}
el('copy').onclick = () => copy(false);
el('ask').onclick = () => copy(true);
el('save').onclick = () => {
  const file = new Blob([formatted(false)],{type:'text/plain;charset=utf-8'});
  const link = document.createElement('a');
  link.href = URL.createObjectURL(file);
  link.download = 'lfd-' + (demo() ? 'example-' : '') + (en ? 'en' : 'zh') + '.txt';
  link.click();
  setTimeout(() => URL.revokeObjectURL(link.href),30000);
};
show(0);
el('app').hidden = false;
