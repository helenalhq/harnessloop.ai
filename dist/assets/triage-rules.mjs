// Deterministic, local-only triage. Match complete identifiers, never customer names.
const topics = [
  ['release', /扣留|查验|清关|放行|报关|海关|扣货|\b(?:customs|holds?|held|release[ds]?|clearance|do not release)\b/i],
  ['free', /免堆|免箱|免租|滞[箱港期]|堆存|\b(?:lfd|last free day|free (?:time|storage|days?)|demurrage|detention)\b/i],
  ['schedule', /到港|抵港|开船|离港|船期|延误|晚点|甩柜|改船|航次|预计到达|\b(?:eta|etd|arrival|departure|delays?|delayed|sailing|schedule|rolled|rollover)\b/i],
  ['pickup', /提[柜箱货]|派车|送货|还空|还柜|预约|签收|\b(?:pick[ -]?up|truck(?:ing)?|delivery|appointment|empty return|drayage)\b/i],
  ['quote', /询价|报价|运价|费率|\b(?:quote|quotation|rfq|rates?|pricing)\b/i],
  ['payment', /账单|费用|付款|支付|发票|收款|对账|\b(?:invoice[s]?|paid|payment|charges?|fees?|billing|remittance)\b/i],
  ['documents', /补料|单证|文件|提单草稿|核单|装箱单|提单确认|舱单|电放|\b(?:draft b\/?l|bill of lading draft|documents?|packing list|shipping instructions?|vgm|manifest|paperwork)\b/i],
  ['booking', /订舱(?:确认|申请|取消|变更|需求|安排)|舱位|退舱|请订舱|\b(?:book(?:ing)? (?:request|confirmation|confirmed|cancell?ed|amendment|space)|space request|new booking|please book)\b/i],
];

const fields = ['booking','bill','container','job'];
const aliases = {
  booking: /^(?:booking|bkg|bk|订舱|订仓|订舱编号)$/,
  bill: /^(?:billoflading|bl|hbl|mbl|bol|提单|海运提单)$/,
  container: /^(?:container|cntr|ctnr|box|箱|柜|集装箱|货柜)$/,
  job: /^(?:job|file|shipment|ref|reference|业务|工作|票|货票|操作)$/,
};
const labels = {
  booking: /(?:\b(?:booking|bk|bkg)|订[舱仓])$/i,
  bill: /(?:\b(?:[hm]?b\/?l|bol|bill of lading)|提单)$/i,
  container: /(?:\b(?:container|cntr|ctnr|box)|集装箱|货柜|箱|柜)$/i,
  job: /(?:\b(?:job|file|shipment|ref|reference)|业务|操作|货票|工作)$/i,
};
const clean = s => s.normalize('NFKC').replace(/[‐‑–]/g,'-').trim();
const key = s => clean(s).toUpperCase();
const mergeBox = s => s.replace(/\b([A-Z]{3}[UJZ])[- ]?(\d{6})[- ]?(\d)\b/gi, '$1$2$3');

function header(value) {
  const text = value.toLowerCase().replace(/[\s#._/-]/g,'').replace(/(?:number|no|id|编号|号码|号)$/,'');
  return fields.find(k => aliases[k].test(text));
}

function fail(code, line = 0) {
  const error = new Error(code);
  error.line = line;
  throw error;
}

// Accept tab-separated spreadsheet rows or single-line CSV with quoted cells.
function columns(line, separator, number) {
  const cells = [];
  let value = '', quoted = false;
  for (let i = 0; i < line.length; i++) {
    const ch = line[i];
    if (ch === '"') {
      if (quoted && line[i+1] === '"') { value += ch; i++; }
      else quoted = !quoted;
    } else if (!quoted && ch === separator) {
      cells.push(value.trim());
      value = '';
    } else value += ch;
  }
  if (quoted) fail('columns', number);
  return [...cells,value.trim()];
}

export function ledger(text) {
  if (text.length > 100000) fail('ledgerSize');
  const rows = [];
  const lookup = new Map();
  let layout, separator;
  for (const [n, line] of text.replace(/\r\n?/g,'\n').split('\n').entries()) {
    if (!line.trim()) continue;
    const normalized = line.normalize('NFKC');
    separator ??= normalized.includes('\t') ? '\t' : ',';
    const cells = columns(normalized, separator, n+1);
    if (!layout) {
      const names = cells.map(header);
      const recognized = names.filter(Boolean);
      if (recognized.length && cells.every((c,i) => names[i] || !/\d/.test(c))) {
        if (new Set(recognized).size !== recognized.length) fail('columns', n+1);
        layout = names;
        continue;
      }
      if (cells.length !== 3 && cells.length !== 4) fail('columns', n+1);
      layout = fields.slice(0, cells.length);
    }
    if (cells.length !== layout.length) fail('columns', n+1);
    const row = {line:n+1};
    for (const [i,name] of layout.entries()) {
      if (!name || !cells[i] || /^(?:-|n\/a|未知|待定|无)$/i.test(cells[i])) continue;
      const value = mergeBox(key(cells[i]));
      if (!/^[A-Z0-9]+(?:[._/-][A-Z0-9]+)*$/.test(value) || value.length > 48 ||
          value.length < 3 || !/\d/.test(value) && !/^BOX-[A-Z]$/.test(value)) fail('identifier', n+1);
      row[name] = value;
      if (!lookup.has(value)) lookup.set(value, []);
      lookup.get(value).push({row, name});
    }
    if (!fields.some(k => row[k])) fail('emptyRow', n+1);
    rows.push(row);
    if (rows.length > 500) fail('ledgerSize');
  }
  if (layout && !rows.length) fail('noRows');
  return {rows, lookup};
}

function explicitField(prefix) {
  const before = prefix.replace(/[\s:：#=]*(?:\b(?:number|no\.?|id|ref\.?)|编号|号码|号)?[\s:：#=]*$/i,'');
  return fields.find(k => labels[k].test(before));
}

function fallbackField(value) {
  if (/^(?:[A-Z]{3}[UJZ]\d{7}|BOX-[A-Z0-9]+|CNTR-\w+)$/.test(value)) return 'container';
  if (/^(?:BK|BKG|BOOKING)-?\d/.test(value)) return 'booking';
  if (/^(?:[HM]?BL|BOL)-?\d/.test(value)) return 'bill';
  if (/^(?:JOB|REF)-?\d/.test(value)) return 'job';
}

function references(text, lookup) {
  const ids = new Map();
  const source = mergeBox(text.replace(/https?:\/\/\S+/gi,' ')
    .replace(/[\w.+-]+(?:@[\w.-]+)?/g, s => s.includes('@') ? ' ' : s)
    .replace(/\bNo\.(?=[A-Z0-9])/gi,'No. '));
  let lastNumber;
  for (const token of source.matchAll(/[A-Z0-9]+(?:[._/-][A-Z0-9]+)*/gi)) {
    const id = token[0].toUpperCase();
    if (!/\d/.test(id) && !/^BOX-[A-Z]$/.test(id)) continue;
    if (/^\d{4}[-./]\d{1,2}[-./]\d{1,2}$/.test(id)) continue;
    let explicit = explicitField(source.slice(Math.max(0, token.index-60),token.index));
    // A list like "B/L: 00123, 00456" labels both numbers, even when one is unknown.
    const numeric = /^\d{3,48}$/.test(id);
    if (numeric && lastNumber && /^[ \t]*[,、/][ \t]*$/.test(source.slice(lastNumber.end,token.index))) {
      explicit = lastNumber.field;
    }
    lastNumber = numeric && explicit ? {field:explicit,end:token.index+id.length} : undefined;
    // A slash can be part of a reference. Prefer an exact ledger match to a list.
    const parts = id.split('/');
    if (parts.length > 1 && !lookup.has(id) &&
        parts.every(v => lookup.has(v) || fallbackField(v) || (explicit && /^\d{3,48}$/.test(v)))) {
      for (const value of parts) add(value, explicit);
    } else add(id, explicit);
  }
  return [...ids.values()];

  function add(value, explicit) {
    if (value.length < 3 || value.length > 48 || !/\d/.test(value) && !/^BOX-[A-Z]$/.test(value)) return;
    const hits = lookup.get(value) || [];
    const inferred = fallbackField(value);
    // Bare dates and amounts do not establish a shipment, even if a row has the same digits.
    if (!explicit && !inferred && !(hits.length && /[A-Z]/.test(value))) return;
    const field = explicit || (hits.length ? null : inferred);
    const matches = hits.filter(h => !field || h.name === field);
    const kind = field || (new Set(matches.map(h => h.name)).size === 1 ? matches[0].name : 'reference');
    ids.set(kind + ':' + value, {kind, value, matches: new Set(matches.map(h => h.row))});
    if (ids.size > 40) fail('tooMany');
  }
}

function analyze(message, data) {
  const original = clean(message);
  const current = original.split(/^(?:-{2,}\s*(?:original message|forwarded message|原始邮件|转发邮件)\s*-*|On .{1,300} wrote:|在.{1,200}写道:)/im)[0]
    .split(/\n[ \t]*(?:From|发件人):[^\n]*\n[ \t]*(?:Sent|发送时间|Date|日期):/i)[0]
    .replace(/^[ \t]*>.*$/gm,'').trim();
  const evidence = [];
  for (const [type,pattern] of topics) {
    const hit = current.match(pattern);
    if (hit) evidence.push({type,word:hit[0]});
  }
  if (!evidence.length && /订舱|\bbooking\b/i.test(current)) evidence.push({type:'booking',word:current.match(/订舱|\bbooking\b/i)[0]});
  const refs = references(current, data.lookup);
  const known = refs.filter(r => r.matches.size);
  const unknown = refs.filter(r => !r.matches.size);
  const common = known.length ? data.rows.filter(row => known.every(r => r.matches.has(row))) : [];
  const status = !refs.length ? 'missing' : !data.rows.length ? 'noLedger' : !known.length ? 'unknown' :
    unknown.length || !common.length ? 'conflict' : common.length > 1 ? 'multiple' : 'candidate';
  const rows = common.length ? common : data.rows.filter(row => known.some(r => r.matches.has(row)));
  return {preview:current.split('\n',1)[0].slice(0,100), evidence, refs:refs.map(({kind,value})=>({kind,value})), rows, status,
    unknown: data.rows.length ? unknown.map(r=>r.value) : [], quoted: current !== original};
}

export function triage(mail, text = '') {
  if (mail.length > 60000) fail('mailSize');
  const messages = mail.replace(/\r\n?/g,'\n').split(/^[ \t]*---[ \t]*$/m).filter(s => s.trim());
  if (!messages.length) fail('noMail');
  if (messages.length > 20) fail('mailSize');
  const data = ledger(text);
  return messages.map(message => analyze(message,data));
}
