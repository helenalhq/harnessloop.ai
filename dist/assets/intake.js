(() => {
  const form=document.querySelector('[data-intake][data-enabled="1"]');
  if(!form || !globalThis.crypto?.randomUUID) return;
  const button=form.querySelector('button[type="submit"]'), status=form.querySelector('[data-intake-status]');
  const label=button.textContent;
  let id=crypto.randomUUID(), busy=false, submitted=false;
  button.disabled=false;
  form.addEventListener('input',()=>{ if(!busy){id=crypto.randomUUID(); status.textContent='';} });
  form.addEventListener('submit',async e=>{
    e.preventDefault();
    if(busy || submitted || !form.reportValidity())return;
    busy=true;button.disabled=true; button.textContent=form.dataset.sending;status.textContent='';
    const controls=[...form.querySelectorAll('input,textarea')];
    const data=Object.fromEntries(new FormData(form));
    Object.assign(data,{id,locale:form.dataset.lang});
    controls.forEach(c=>c.readOnly=true);
    try {
      const r=await fetch('/api/leads/',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data),signal:AbortSignal.timeout(12000)});
      const body=await r.json();
      if(r.ok && body.id===id){
        submitted=true;form.reset();status.textContent=form.dataset.success+body.id;
        document.dispatchEvent(new Event('hl-inquiry-received'));
      }else{
        status.textContent=form.dataset[body.error]||form.dataset.unavailable;
        if(body.error==='conflict')id=crypto.randomUUID();
      }
    }catch{status.textContent=form.dataset.unavailable;}
    finally{busy=false;button.disabled=submitted;button.textContent=label; if(!submitted)controls.forEach(c=>c.readOnly=false);}
  });
})();
