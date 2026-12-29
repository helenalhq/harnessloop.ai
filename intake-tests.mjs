import assert from 'node:assert/strict';
import {randomUUID} from 'node:crypto';
import {handler} from './lib/lead-intake.mjs';
const row={id:randomUUID(),email:'qa@example.invalid',task:'Synthetic freight brief',outcome:'Synthetic source evidence',systems:'Sample inbox',locale:'en',company_site:''};
const origin='https://branch.harnessloop.test';
const env={VERCEL_ENV:'preview',VERCEL_BRANCH_URL:'branch.harnessloop.test',LEAD_INTAKE_ENABLED:'1',
  LEAD_DB_URL:'https://dummy.supabase.co',LEAD_DB_SECRET:'mock',LEAD_HMAC_SECRET:'test-only-over-thirty-two-characters'};
const request=(x=row, more={})=>new Request(origin+'/api/leads',{method:'POST',headers:{origin,'content-type':'application/json',...more},body:JSON.stringify(x)});
let writes=[];
const handle=handler({env,save:async(...args)=>{writes.push(args);return 'saved';}});
let r=await handle(request());
assert.equal(r.status,200);assert.deepEqual(await r.json(),{id:row.id});
assert.equal(writes[0][1].email,row.email);assert.match(writes[0][2],/^[a-f0-9]{64}$/);
assert.equal((await handle(request(row,{origin:'https://harnessloop.ai'}))).status,403);
assert.equal((await handle(request({...row,email:'incorrect'}))).status,400);
assert.equal((await handle(request({...row,bad:'unexpected'}))).status,400);
assert.equal((await handle(request({...row,company_site:'bot'}))).status,400);
assert.equal((await handle(request({...row,task:'界'.repeat(8200)}))).status,400);
assert.equal((await handle(request(row,{'content-type':'text/plain'}))).status,415);
assert.equal(writes.length,1);
assert.equal((await handle(new Request(origin+'/api/leads'))).status,405);
assert.equal((await handler({env:{...env,LEAD_INTAKE_ENABLED:'0'}})(request())).status,503);
for(const [saved,expected] of [['conflict',409],['limited',429],['unavailable',503]]){
 const r=await handler({env,save:async()=>saved})(request());assert.equal(r.status,expected);
 assert.equal((await r.json()).id,undefined);
}
assert.equal((await handler({env,save:async()=>{throw Error('offline');}})(request())).status,503);
console.log('PASS intake API: confirmed receipt, no receipt on failed save, fields, origin, limits and feature gate.');

// Client emits a conversion signal only after the backend confirms this submission's id.
const {readFileSync}=await import('node:fs');
const vm=await import('node:vm');
const client=readFileSync('dist/assets/intake.js','utf8');
async function exerciseClient(mode) {
  let listener, events=[];
  const input={readOnly:false};
  const button={textContent:'submit',disabled:true};
  const status={textContent:''};
  const form={dataset:{lang:'en',sending:'sending',success:'received ',unavailable:'not received'},querySelector:s=>s.includes('button')?button:status,querySelectorAll:()=>[input],addEventListener:(name,fn)=>{if(name==='submit')listener=fn},reportValidity:()=>true,reset(){}};
  const document={querySelector:()=>form,dispatchEvent:e=>events.push(e.type)};
  const context={document,crypto:{randomUUID:()=>row.id},fetch:async()=>({ok:mode!=='failed',json:async()=>({id:mode==='matched'?row.id:'different'})}),Event,FormData:class{*[Symbol.iterator](){}},AbortSignal};
  vm.runInNewContext(client,context);
  await listener({preventDefault(){}});
  return events;
}
assert.deepEqual(await exerciseClient('matched'), ['hl-inquiry-received']);
assert.deepEqual(await exerciseClient('mismatch'), []);
assert.deepEqual(await exerciseClient('failed'), []);
