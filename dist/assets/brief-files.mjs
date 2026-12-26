// Local ledger import and value-only Office Open XML export. No workbook code is executed.
const MIME = 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet';
const encoder = new TextEncoder();
const MiB = 1024 * 1024;
const maxText = 100000;

function requireValue(ok, code='fileFormat') {
  if (!ok) throw new Error(code);
}

function decode(bytes) {
  const encoding = bytes[0] === 255 && bytes[1] === 254 ? 'utf-16le'
    : bytes[0] === 254 && bytes[1] === 255 ? 'utf-16be' : 'utf-8';
  return new TextDecoder(encoding,{fatal:true}).decode(bytes);
}

export async function readLedgerFile(file) {
  const ext = file.name.split('.').pop().toLowerCase();
  requireValue(['xlsx','txt','csv','tsv'].includes(ext),'fileType');
  requireValue(file.size <= 5 * MiB,'fileSize');
  try {
    const bytes = new Uint8Array(await file.arrayBuffer());
    const value = ext === 'xlsx' ? await firstSheet(bytes) : decode(bytes).replace(/\r\n?/g,'\n');
    requireValue(value.length <= maxText,'ledgerSize');
    requireValue(value.trim() && !value.includes('\0'));
    return value;
  } catch (err) {
    if (['fileFormula','fileSize','ledgerSize'].includes(err.message)) throw err;
    throw new Error('fileFormat');
  }
}

// Both ZIP32 paths use standard CRC-32. No files are extracted onto disk.
const crcTable = Uint32Array.from({length:256}, (_,n) => {
  for (let k=0;k<8;k++) n = (n >>> 1) ^ ((n & 1) ? 0xedb88320 : 0);
  return n;
});
function crc32(bytes) {
  let crc = 0xffffffff;
  for (const b of bytes) crc = crcTable[(crc ^ b) & 255] ^ (crc >>> 8);
  return (crc ^ 0xffffffff) >>> 0;
}

async function inflate(input, size) {
  const stream = new Blob([input]).stream().pipeThrough(new DecompressionStream('deflate-raw'));
  const reader = stream.getReader();
  const out = new Uint8Array(size);
  let used = 0;
  try {
    while (true) {
      const {done,value} = await reader.read();
      if (done) break;
      requireValue(used + value.length <= size,'fileSize');
      out.set(value,used);
      used += value.length;
    }
    requireValue(used === size);
    return out;
  } finally {
    await reader.cancel().catch(()=>{});
  }
}

function archive(bytes) {
  const view = new DataView(bytes.buffer, bytes.byteOffset, bytes.byteLength);
  const u16 = i=>view.getUint16(i,true);
  const u32 = i=>view.getUint32(i,true);
  let end = bytes.length - 22;
  const low = Math.max(0,end - 65535);
  while (end >= low && (u32(end) !== 0x06054b50 || end + 22 + u16(end+20) !== bytes.length)) end--;
  requireValue(end >= low && !u32(end+4) && u16(end+8) === u16(end+10));
  const count = u16(end+10);
  const directory = u32(end+16);
  requireValue(directory + u32(end+12) === end);
  requireValue(count <= 512,'fileSize');
  const entries = new Map();
  let total = 0, pos = directory;
  for(let n=0;n<count;n++) {
    requireValue(u32(pos) === 0x02014b50 && !(u16(pos+8) & 1));
    const nameLen = u16(pos+28);
    const name = decode(bytes.subarray(pos+46,pos+46+nameLen));
    const size = u32(pos+24);
    total += size;
    requireValue(total <= 24 * MiB,'fileSize');
    requireValue(!entries.has(name));
    entries.set(name,{size,method:u16(pos+10),compressed:u32(pos+20),crc:u32(pos+16),offset:u32(pos+42)});
    pos += 46 + nameLen + u16(pos+30) + u16(pos+32);
  }
  requireValue(pos === end);

  return async function xml(path,root,optional=false) {
    if (optional && !entries.has(path)) return null;
    const {size,method,compressed,crc,offset} = entries.get(path);
    requireValue(size <= 4 * MiB,'fileSize');
    requireValue(u32(offset) === 0x04034b50 && !(u16(offset+6) & 1) && u16(offset+8) === method);
    const nameEnd = offset+30+u16(offset+26);
    const data = nameEnd+u16(offset+28);
    requireValue(decode(bytes.subarray(offset+30,nameEnd))===path && data+compressed<=directory);
    const input = bytes.subarray(data,data+compressed);
    requireValue(method===8 || (method===0 && compressed===size));
    const output = method===8 ? await inflate(input,size) : input;
    requireValue(crc32(output)===crc);
    const text = decode(output);
    requireValue(!/<!DOCTYPE|<!ENTITY/i.test(text));
    const document = new DOMParser().parseFromString(text,'application/xml');
    requireValue(document.documentElement.localName===root && !document.getElementsByTagName('parsererror').length);
    return document.documentElement;
  };
}

const children = (node, name) => node ? Array.from(node.children).filter(el=>el.localName===name) : [];
const child = (node,name) => children(node,name)[0];
const attr = (node,name) => node?.getAttribute(name);
const stringText = node => Array.from(node.children).map(el=>el.localName==='t' ? el.textContent :
  el.localName==='r' ? child(el,'t')?.textContent || '' : '').join('');

// Excel stores most dates as numbers, using one of two calendar epochs.
// Only unambiguous dates and plain zero masks get special treatment.
function numericFormats(styles, epoch1904) {
  const formats = new Map(children(child(styles,'numFmts'),'numFmt').map(el=>{
    const code = attr(el,'formatCode') || '';
    requireValue(code.length<=1024);
    return [Number(attr(el,'numFmtId')),code.replace(/"[^"]*"|\\.|\[[^\]]*\]/g,'')];
  }));
  const stylesByIndex = children(child(styles,'cellXfs'),'xf').map(el=>Number(attr(el,'numFmtId')));
  return (value,index,includeTime) => {
    const format = stylesByIndex[index] ?? 0;
    const pattern = formats.get(format) || '';
    if (/^0{2,48}$/.test(pattern) && /^\d+$/.test(value)) return value.padStart(pattern.length,'0');
    const calendar = [14,15,16,17,22,27,28,29,30,31,34,35,36,50,51,52,53,54,57,58].includes(format)
      || /[yd]/i.test(pattern) && /m/i.test(pattern);
    const clock = [18,19,20,21,22].includes(format) || /h/i.test(pattern);
    if (!calendar && !(clock && includeTime)) return value.replace(/^(\d+)\.0+$/,'$1');
    const days = Math.floor(Number(value));
    requireValue(days>=0 && days<3000000 && (epoch1904 || days!==60));
    const base = epoch1904 ? Date.UTC(1904,0,1) : Date.UTC(1899,11,days<60 ? 31 : 30);
    const date = new Date(base+Math.round(Number(value)*86400000)).toISOString();
    if (includeTime && clock) return (calendar ? date.slice(0,10)+' ' : '')+date.slice(11,16);
    return date.slice(0,10);
  };
}

async function firstSheet(bytes) {
  const xml = archive(bytes);
  const book = await xml('xl/workbook.xml','workbook');
  const sheet = child(child(book,'sheets'),'sheet');
  const id = Array.from(sheet.attributes).find(a=>a.localName==='id')?.value;
  const rels = await xml('xl/_rels/workbook.xml.rels','Relationships');
  const rel = children(rels,'Relationship').find(r=>attr(r,'Id')===id);
  requireValue(id && attr(rel,'Type')?.endsWith('/worksheet') && attr(rel,'TargetMode')!=='External');
  const target = attr(rel,'Target');
  const path = target.startsWith('/') ? target.slice(1) : 'xl/'+target;
  requireValue(/^xl\/worksheets\/[\w.-]+\.xml$/.test(path));
  const shared = await xml('xl/sharedStrings.xml','sst',true);
  const strings = children(shared,'si').map(stringText);
  const styles = await xml('xl/styles.xml','styleSheet',true);
  const epoch1904 = /^(1|true)$/.test(attr(child(book,'workbookPr'),'date1904'));
  const numeric = numericFormats(styles,epoch1904);
  const worksheet = await xml(path,'worksheet');
  requireValue(!worksheet.getElementsByTagNameNS('*','f').length,'fileFormula');

  const rows = [];
  let width = 0, budget = maxText, labels;
  for (const row of children(child(worksheet,'sheetData'),'row')) {
    const cells = [];
    let column = 0;
    for (const cell of children(row,'c')) {
      const ref = attr(cell,'r');
      if (ref) {
        const match = /^([A-Z]{1,3})\d+$/.exec(ref);
        requireValue(match);
        column = Array.from(match[1]).reduce((n,c)=>26*n+c.charCodeAt(0)-64,0);
      } else column++;
      const type = attr(cell,'t') || 'n';
      const raw = child(cell,'v')?.textContent || '';
      if (!raw && type!=='inlineStr') continue;
      requireValue(column<=64,'ledgerSize');
      requireValue(column>cells.length);
      let value;
      const includeTime = /^(?:复核时间|review by)/i.test(labels?.[column-1]?.trim() || '');
      if (type==='s') {
        requireValue(/^\d+$/.test(raw) && strings[Number(raw)]!==undefined);
        value = strings[Number(raw)];
      } else if (type==='inlineStr') value = stringText(child(cell,'is'));
      else if (type==='n') {
        requireValue(Number.isFinite(Number(raw)));
        value = numeric(raw,Number(attr(cell,'s')),includeTime);
      } else if (type==='d') value = includeTime ? raw.replace('T',' ') : raw.split('T')[0];
      else if (type==='str' || type==='b') value = raw;
      else throw new Error('fileFormat');
      budget -= value.length;
      requireValue(budget>=0,'ledgerSize');
      cells[column-1] = value.replace(/_x([0-9a-f]{4})_/gi,(_,s)=>String.fromCharCode(parseInt(s,16)))
        .replace(/[\t\r\n]+/g,' ').replace(/"/g,'""');
    }
    if (!cells.length) continue;
    const rowNumber = attr(row,'r') ? Number(attr(row,'r')) : rows.length+1;
    requireValue(Number.isInteger(rowNumber) && rowNumber>rows.length);
    requireValue(rowNumber<=501,'ledgerSize');
    rows[rowNumber-1]=cells;
    labels ??= cells;
    width = Math.max(width,cells.length);
  }
  return rows.map(cells=>{
    cells.length=width;
    return cells.map(s=>s.includes('"') || (width===1 && s.includes(',')) ? '"'+s+'"' : s).join('\t');
  }).join('\n');
}

// Fixed, uncompressed ZIP parts keep exporting synchronous and dependency-free.
function zip(parts) {
  const local = [], central = [];
  let offset = 0, length = 0;
  for (const [filename,xml] of Object.entries(parts)) {
    const name = encoder.encode(filename);
    const data = encoder.encode(xml);
    const header = new DataView(new ArrayBuffer(30));
    header.setUint32(0,0x04034b50,true);
    header.setUint16(4,20,true);
    header.setUint16(12,33,true); // 1980-01-01
    header.setUint32(14,crc32(data),true);
    header.setUint32(18,data.length,true);
    header.setUint32(22,data.length,true);
    header.setUint16(26,name.length,true);
    const entry = new DataView(new ArrayBuffer(46));
    entry.setUint32(0,0x02014b50,true);
    entry.setUint16(4,20,true);
    new Uint8Array(entry.buffer).set(new Uint8Array(header.buffer,4),6);
    entry.setUint32(42,offset,true);
    local.push(header,name,data);
    central.push(entry,name);
    offset += header.byteLength+name.length+data.length;
    length += entry.byteLength+name.length;
  }
  const end = new DataView(new ArrayBuffer(22));
  end.setUint32(0,0x06054b50,true);
  end.setUint16(8,central.length/2,true);
  end.setUint16(10,central.length/2,true);
  end.setUint32(12,length,true);
  end.setUint32(16,offset,true);
  return new Blob([...local,...central,end],{type:MIME});
}

const sheetNS='http://schemas.openxmlformats.org/spreadsheetml/2006/main';
const packageNS='http://schemas.openxmlformats.org/package/2006';
const relationshipNS='http://schemas.openxmlformats.org/officeDocument/2006/relationships';
const contentType='application/vnd.openxmlformats-officedocument.spreadsheetml.';
const styles=`<styleSheet xmlns="${sheetNS}">
  <fonts count="2">
    <font><sz val="11"/><color rgb="FF22352B"/><name val="Calibri"/></font>
    <font><b/><sz val="11"/><color rgb="FFFFFFFF"/><name val="Calibri"/></font>
  </fonts>
  <fills count="4">
    <fill><patternFill patternType="none"/></fill>
    <fill><patternFill patternType="gray125"/></fill>
    <fill><patternFill patternType="solid"><fgColor rgb="FF233B2D"/></patternFill></fill>
    <fill><patternFill patternType="solid"><fgColor rgb="FFF1F5EF"/></patternFill></fill>
  </fills>
  <borders count="1"><border/></borders>
  <cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs>
  <cellXfs count="3">
    ${[0,2,3].map(fill=>`<xf numFmtId="49" fontId="${fill===2 ? 1 : 0}" fillId="${fill}" borderId="0" xfId="0" applyAlignment="1" applyFill="1" applyFont="1" applyNumberFormat="1"><alignment wrapText="1" vertical="center"/></xf>`).join('')}
  </cellXfs>
  <cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles>
</styleSheet>`;
function letter(n) {
  return (n>26 ? letter(Math.floor((n-1)/26)) : '') + String.fromCharCode(65+(n-1)%26);
}
function literal(value) {
  return value.replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F\uFFFE\uFFFF]/g,'')
    .replace(/_x[0-9a-f]{4}_/gi,m=>'_x005F_'+m.slice(1))
    .replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
}
function width(value) {
  return value.replace(/[^\x00-\x7f]/g,'xx').length;
}

export function workbook(rows) {
  const count = rows[0]?.length;
  requireValue(count && count<=64 && rows.length<=2500,'ledgerSize');
  const table = rows.map(row=>Array.from({length:count},(_,i)=>String(row[i]??'')));
  const columns = table[0].map((name,i)=> {
    const size = Math.min(54,Math.max(14,width(name)+5,...table.map(row=>width(row[i])+3)));
    return `<col min="${i+1}" max="${i+1}" width="${size}" customWidth="1"/>`;
  });
  const body = table.map((row,i)=>{
    const cells=row.map((value,j)=>{
      requireValue(value.length<=32767,'ledgerSize');
      // Inline string cells preserve zeros, literal URLs and formula-like text.
      return `<c r="${letter(j+1)}${i+1}" s="${i===0 ? 1 : i%2 ? 0 : 2}" t="inlineStr"><is><t xml:space="preserve">${literal(value)}</t></is></c>`;
    });
    return `<row r="${i+1}"${i ? '' : ' ht="36" customHeight="1"'}>${cells.join('')}</row>`;
  });
  const range='A1:'+letter(count)+table.length;
  return zip({
    '[Content_Types].xml':`<Types xmlns="${packageNS}/content-types">
      <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
      <Default Extension="xml" ContentType="application/xml"/>
      <Override PartName="/xl/workbook.xml" ContentType="${contentType}sheet.main+xml"/>
      <Override PartName="/xl/styles.xml" ContentType="${contentType}styles+xml"/>
      <Override PartName="/xl/worksheets/sheet1.xml" ContentType="${contentType}worksheet+xml"/>
    </Types>`,
    '_rels/.rels':`<Relationships xmlns="${packageNS}/relationships">
      <Relationship Id="rId1" Type="${relationshipNS}/officeDocument" Target="xl/workbook.xml"/>
    </Relationships>`,
    'xl/workbook.xml':`<workbook xmlns="${sheetNS}" xmlns:r="${relationshipNS}">
      <sheets><sheet name="HarnessLoop" sheetId="1" r:id="rId1"/></sheets>
    </workbook>`,
    'xl/_rels/workbook.xml.rels':`<Relationships xmlns="${packageNS}/relationships">
      <Relationship Id="rId1" Type="${relationshipNS}/worksheet" Target="worksheets/sheet1.xml"/>
      <Relationship Id="rId2" Type="${relationshipNS}/styles" Target="styles.xml"/>
    </Relationships>`,
    'xl/styles.xml':styles,
    'xl/worksheets/sheet1.xml':`<worksheet xmlns="${sheetNS}">
      <dimension ref="${range}"/>
      <sheetViews><sheetView workbookViewId="0"><pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/></sheetView></sheetViews>
      <cols>${columns.join('')}</cols>
      <sheetData>${body.join('')}</sheetData>
      <autoFilter ref="${range}"/>
    </worksheet>`,
  });
}
