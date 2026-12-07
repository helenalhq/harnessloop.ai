import {createHmac} from 'node:crypto';

const origins = new Set(['https://harnessloop.ai', 'https://www.harnessloop.ai']);
const fields = new Set(['id','email','task','outcome','systems','locale','company_site']);
const json=(status,body)=>Response.json(body,{status,headers:{'Cache-Control':'no-store'}});
const error=(status,code)=>json(status,{error:code});
const uuid=/^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i;

function allowedOrigin(value,env){
  if(env.VERCEL_ENV === 'production') return origins.has(value);
  return env.VERCEL_ENV === 'preview' && [env.VERCEL_URL,env.VERCEL_BRANCH_URL].some(host=>host && value==='https://'+host);
}
async function boundedJson(request){
  if(Number(request.headers.get('content-length')||0)>8192 || !request.body) return null;
  const reader=request.body.getReader(), decoder=new TextDecoder('utf-8',{fatal:true});
  let count=0, body='';
  try {
    while(true){
      const {done,value}=await reader.read();
      if(done) break;
      count+=value.byteLength;
      if(count>8192){await reader.cancel();return null;}
      body+=decoder.decode(value,{stream:true});
    }
    return JSON.parse(body+decoder.decode());
  } catch { return null; }
}
function validate(x){
  if(!x || typeof x!=='object'||Array.isArray(x)||Object.keys(x).some(k=>!fields.has(k)))return null;
  const text=(key,min,max)=>{
    if(typeof x[key]!=='string')return null;
    const s=x[key].trim();
    return s.length>=min && s.length<=max && !/[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]/.test(s)?s:null;
  };
  const email=text('email',5,254);
  if(!email||!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)||!['zh','en'].includes(x.locale)||typeof x.id!=='string'||!uuid.test(x.id))return null;
  const task=text('task',4,400),outcome=text('outcome',4,1200),systems=text('systems',0,240);
  return task&&outcome&&systems!==null&&x.company_site===''?{id:x.id,email,task,outcome,systems,locale:x.locale}:null;
}
export function handler({env=process.env,save=saveLead}={}){
  return async request=>{
    if(request.method!=='POST')return error(405,'method');
    if(!allowedOrigin(request.headers.get('origin'),env)) return error(403,'origin');
    if(env.LEAD_INTAKE_ENABLED!=='1'||!env.LEAD_DB_URL||!env.LEAD_DB_SECRET||!env.LEAD_HMAC_SECRET||env.LEAD_HMAC_SECRET.length<32)return error(503,'unavailable');
    if(!/^application\/json(?:\s*;|$)/i.test(request.headers.get('content-type')||''))return error(415,'format');
    const data=validate(await boundedJson(request));
    if(!data)return error(400,'invalid');
    // Vercel overwrites its own proxy header. Fall back to one shared bucket, not a client-set header.
    const ip=(request.headers.get('x-vercel-forwarded-for')||'unknown').split(',')[0].trim().slice(0,100);
    const p=[env.VERCEL_ENV,ip];
    const hashed=createHmac('sha256',env.LEAD_HMAC_SECRET).update(p.join(':')).digest('hex');
    try {
      const result=await save(env,data,hashed);
      if(result==='limited')return error(429,'limited');
      if(result==='conflict')return error(409,'conflict');
      if(result!=='saved')return error(503,'unavailable');
      return json(200,{id:data.id});
    }catch{return error(503,'unavailable');}
  };
}
export async function saveLead(env,x,token){
  const url=new URL(env.LEAD_DB_URL);
  if(url.protocol!=='https:'||!url.hostname.endsWith('.supabase.co')||url.username||url.password||url.port||url.pathname!=='/'||url.search||url.hash) throw Error('storage origin');
  const response=await fetch(new URL('/rest/v1/rpc/harnessloop_save_lead',url),{
    method:'POST',
    // A modern Supabase secret key is passed server-to-server in the apikey header.
    headers:{apikey:env.LEAD_DB_SECRET,'Content-Type':'application/json'},
    body:JSON.stringify({p_env:env.VERCEL_ENV,p_id:x.id,p_email:x.email,p_task:x.task,p_outcome:x.outcome,p_systems:x.systems,p_locale:x.locale,p_bucket:token}),
    signal:AbortSignal.timeout(7000),redirect:'error',
  });
  if(!response.ok) throw Error('storage unavailable');
  return await response.json();
}
