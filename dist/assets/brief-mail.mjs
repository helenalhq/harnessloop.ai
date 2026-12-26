// Read redacted text or the first inline plain-text body in each EML.
// MIME framing is byte-oriented. Decode only the selected subject and text part.
const MiB = 1024 * 1024;
const fail = code => { throw new Error(code); };
const newlines = text => text.replace(/\r\n?/g,'\n');

function decode(bytes, charset='utf-8') {
  try {
    return new TextDecoder(charset,{fatal:true}).decode(bytes);
  } catch {
    fail('mailEncoding');
  }
}

function binary(bytes) {
  let value = '';
  for (let n=0; n<bytes.length; n+=8192) value += String.fromCharCode(...bytes.subarray(n,n+8192));
  return value;
}

function decodedPart(raw, method, charset) {
  if (method === 'base64') {
    try { raw = atob(raw); } catch { fail('mailEncoding'); }
  } else if (method === 'quoted-printable') {
    raw = raw.replace(/=[ \t]*\n/g,'').replace(/=([A-Fa-f0-9]{2})/g,(_,code)=>String.fromCharCode(parseInt(code,16)));
  } else if (!['7bit','8bit','binary',''].includes(method)) fail('mailEncoding');
  const bytes = new Uint8Array(raw.length);
  for (let i=0;i<raw.length;i++) bytes[i] = raw.charCodeAt(i);
  return decode(bytes,charset);
}

function subject(raw) {
  const words = /=\?([^\s?]{1,64})\?([bq])\?([^?\s]*)\?=/gi;
  let text = '', start = 0;
  for (const match of raw.matchAll(words)) {
    const [,charset,encoding,payload] = match;
    const gap = raw.slice(start,match.index);
    if (gap.trim()) text += decodedPart(gap,'');
    text += encoding.toLowerCase()==='b' ? decodedPart(payload,'base64',charset) :
      decodedPart(payload.replace(/_/g,' '),'quoted-printable',charset);
    start = match.index+match[0].length;
  }
  return (text+decodedPart(raw.slice(start),'')).replace(/[\r\n\t]+/g,' ').trim();
}

function parameter(type, name) {
  const match = type.match(new RegExp(';[ \\t]*'+name+'[ \\t]*=[ \\t]*(?:"([^"]*)"|([^;\\s]+))','i'));
  return match && (match[1] ?? match[2]);
}

function message(bytes) {
  let title = '', count = 0;
  function part(raw, depth) {
    if (depth>8 || ++count>128) fail('mailFile');
    const split = raw.indexOf('\n\n');
    if (split<0 || split>65536) fail('mailFile');
    const headers = Object.create(null);
    for (const line of raw.slice(0,split).replace(/\n[ \t]+/g,' ').split('\n')) {
      const colon = line.indexOf(':');
      if (colon<1) fail('mailFile');
      const name = line.slice(0,colon).trim().toLowerCase();
      if (name==='content-type' || name==='content-disposition' || name==='content-transfer-encoding' || name==='subject') {
        if (name in headers) fail('mailFile');
        // A trailing byte in a UTF-8 subject can equal 0xA0. Trim only after decoding it.
        const value = line.slice(colon+1);
        headers[name] = name==='subject' ? value : value.trim();
      }
    }
    const type = headers['content-type'] || 'text/plain';
    const media = type.split(';',1)[0].trim().toLowerCase();
    const disposition = headers['content-disposition'] || '';
    if ((disposition && !/^inline(?:\s*;|$)/i.test(disposition)) ||
        /;\s*(?:file)?name(?:\*\d*)?\*?\s*=/i.test(type+';'+disposition)) return '';
    if (!depth) title = subject(headers.subject || '');
    const body = raw.slice(split+2);
    if (media==='text/plain') {
      const method = (headers['content-transfer-encoding'] || '').toLowerCase();
      return newlines(decodedPart(body,method,parameter(type,'charset') || 'utf-8')).trim();
    }
    // Never open an attached message or use an HTML alternative.
    if (!/^multipart\/(?:mixed|alternative|related|signed|report)$/.test(media)) return '';
    const token = parameter(type,'boundary');
    if (!token || token.length>70) fail('mailFile');
    const marker = '--'+token;
    let start, selected = '', parts = 0;
    for (const line of body.matchAll(/^--[^\n]*/gm)) {
      const delimiter = line[0].trimEnd();
      if (delimiter!==marker && delimiter!==marker+'--') continue;
      if (++parts>128) fail('mailFile');
      if (!selected && start!==undefined) selected = part(body.slice(start,line.index),depth+1);
      if (delimiter===marker+'--') return selected;
      start = line.index+line[0].length+1;
    }
    fail('mailFile');
  }
  const body = part(newlines(binary(bytes)),0);
  if (!body) fail('mailPlain');
  // A signature divider inside one EML must not create a second shipment.
  return [title,body].filter(Boolean).join('\n').replace(/^[ \t]*---[ \t]*$/gm,'—');
}

export async function readMailFiles(files) {
  const list = Array.from(files);
  if (!list.length) fail('noMail');
  if (list.length>20) fail('mailSize');
  let size = 0;
  for (const file of list) {
    if (!/\.(eml|txt)$/i.test(file.name)) fail('mailFile');
    size += file.size;
    if (file.size>2*MiB || size>6*MiB) fail('mailFileSize');
  }
  const messages = [];
  let length = 0;
  for (const file of list) {
    let bytes;
    try { bytes = new Uint8Array(await file.arrayBuffer()); } catch { fail('mailFile'); }
    if (bytes.length!==file.size) fail('mailFile');
    const text = /\.eml$/i.test(file.name) ? message(bytes) : newlines(decode(bytes));
    if (text.includes('\0')) fail('mailEncoding');
    if (text.length>60000) fail('mailSize');
    const entries = text.split(/^[ \t]*---[ \t]*$/m).map(s=>s.trim()).filter(Boolean);
    if (!entries.length) fail('noMail');
    for (const entry of entries) {
      length += entry.length+(messages.length ? 5 : 0);
      if (length>60000 || messages.length>=20) fail('mailSize');
      messages.push(entry);
    }
  }
  return messages.join('\n---\n');
}
