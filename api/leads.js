// Use Vercel's classic IncomingMessage/ServerResponse adapter for this static project.
module.exports = async function leads(req, res) {
  res.setHeader('Cache-Control','no-store');
  res.setHeader('Content-Type','application/json; charset=utf-8');
  if (req.method!=='POST') {
    res.setHeader('Allow','POST');
    return res.status(405).end('{"error":"method"}');
  }
  try {
    const {handler}=await import('../lib/lead-intake.mjs');
    const headers=new Headers();
    for(const name of ['origin','content-type','content-length','x-vercel-forwarded-for']){
      const value=req.headers[name];
      if(typeof value==='string') headers.set(name,value);
    }
    if(Number(headers.get('content-length')||0)>8192) return res.status(400).end('{"error":"invalid"}');
    const body=typeof req.body==='string'?req.body:JSON.stringify(req.body??null);
    const result=await handler()(new Request('https://harnessloop.ai/api/leads/',{method:'POST',headers,body}));
    return res.status(result.status).end(await result.text());
  } catch {
    return res.status(503).end('{"error":"unavailable"}');
  }
};
