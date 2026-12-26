import assert from 'node:assert/strict';
import {spawnSync} from 'node:child_process';
import {readLedgerFile, workbook} from './dist/assets/brief-files.mjs';

const file = (data,name='ledger.csv') => new File([data],name);
assert.equal(await readLedgerFile(file('\ufeff柜号,提单号\r\nBOX-1,000123')), '柜号,提单号\nBOX-1,000123');
assert.equal(await readLedgerFile(file(Buffer.from('\ufeffBooking\tContainer\n00001\tABCU1234567','utf16le'),'test.TSV')),
  'Booking\tContainer\n00001\tABCU1234567');
assert.equal(await readLedgerFile(file('\tBK-001\t\n','test.txt')), '\tBK-001\t\n');
for (const [data,name,code] of [
  ['data','fake.xls','fileType'], ['bad','fake.xlsx','fileFormat'],
  ['','ledger.csv','fileFormat'], ['x'.repeat(100001),'ledger.csv','ledgerSize'],
  ['a\0b','ledger.txt','fileFormat'], [new Uint8Array(5*1024*1024+1),'ledger.csv','fileSize'],
]) await assert.rejects(readLedgerFile(file(data,name)),{message:code});

const header = ['提单号', '柜号', '状态', '负责人', ...Array.from({length:24},(_,n)=>'Field '+n)];
const report = workbook([header,['00001234','MSCU1234567','待核实 & <review>\nUrgent','=1+2',...Array(24).fill('')]]);
assert.equal(report.type,'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet');
assert.throws(()=>workbook([['Results'],['a'.repeat(32768)]]),/ledgerSize/);
// Reject an excessive declared expansion before doing any decompression or XML parsing.
const oversized = Buffer.from(await report.arrayBuffer());
const directory = oversized.readUInt32LE(oversized.length-6);
oversized.writeUInt32LE(25*1024*1024,directory+24);
await assert.rejects(readLedgerFile(file(oversized,'invalid.xlsx')),{message:'fileSize'});
// Independently validate the ZIP, XML and data types. Python is also used for the site build.
const check=spawnSync('python3',['-c',String.raw`
import io,sys,zipfile,xml.etree.ElementTree as ET
with zipfile.ZipFile(io.BytesIO(sys.stdin.buffer.read())) as z:
    assert z.testzip() is None
    roots = {p: ET.fromstring(z.read(p)) for p in z.namelist()}
    assert set(roots)=={'[Content_Types].xml','_rels/.rels','xl/workbook.xml','xl/_rels/workbook.xml.rels','xl/worksheets/sheet1.xml','xl/styles.xml'}
    sheet=roots['xl/worksheets/sheet1.xml']
    assert sheet.find('.//{*}pane').attrib['state']=='frozen'
    assert sheet.find('{*}autoFilter').attrib['ref']=='A1:AB2'
    assert not sheet.findall('.//{*}f') and not sheet.findall('.//{*}hyperlink')
    cells=sheet.findall('.//{*}row')[1].findall('{*}c')
    assert all(c.attrib['t']=='inlineStr' for c in cells)
    assert [c.find('.//{*}t').text for c in cells[:4]]==['00001234','MSCU1234567','待核实 & <review>\nUrgent','=1+2']
`],{input:Buffer.from(await report.arrayBuffer())});
assert.equal(check.status,0,check.stderr.toString());
console.log('PASS local ledger files and Excel export: encodings, limits, ZIP integrity, literal cells and frozen headers');
