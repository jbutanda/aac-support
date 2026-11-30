/* Shared symbol library helpers for the board makers (GoTalk Overlay Maker, Core Board Maker).
   ARASAAC pictograms: Sergio Palao, property of the Government of Aragón, CC BY-NC-SA 4.0 (arasaac.org).
   Search runs in the browser against the public ARASAAC API; nothing about the user or student is sent, only the search word. */
(function(){
  const API='https://api.arasaac.org/v1/pictograms/';
  const url=id=>`https://static.arasaac.org/pictograms/${id}/${id}_300.png`;
  const pickKw=(kws,term)=>{const k=(kws||[]).map(x=>x.keyword).filter(Boolean);const t=(term||'').toLowerCase();
    return k.find(x=>x.toLowerCase()===t)||k.find(x=>x.toLowerCase().includes(t))||k[0]||term};
  /* Resolves to [{id,kw}], [] when nothing matches; rejects when the library can't be reached. */
  const search=(lang,term)=>fetch(API+lang+'/search/'+encodeURIComponent(term))
    .then(r=>r.status===404?[]:r.ok?r.json():Promise.reject(new Error('status '+r.status)))
    .then(js=>(Array.isArray(js)?js:[]).filter(p=>!p.sex&&!p.violence).slice(0,48).map(p=>({id:p._id,kw:pickKw(p.keywords,term)})));
  /* The first keyword for a pictogram in another language, or '' */
  const word=(lang,id)=>fetch(API+lang+'/'+id).then(r=>r.ok?r.json():null)
    .then(p=>(p&&p.keywords&&p.keywords[0]&&p.keywords[0].keyword)||'').catch(()=>'');
  /* Shrinks a picked, pasted or dropped image file to a small JPEG data URL so it can be kept on this computer */
  const shrink=(f,cb,m=420)=>{const r=new FileReader();r.onload=()=>{const im=new Image();im.onload=()=>{const k=Math.min(1,m/Math.max(im.width,im.height));
    const cv=document.createElement('canvas');cv.width=Math.round(im.width*k);cv.height=Math.round(im.height*k);const g=cv.getContext('2d');
    g.fillStyle='#fff';g.fillRect(0,0,cv.width,cv.height);g.drawImage(im,0,0,cv.width,cv.height);cb(cv.toDataURL('image/jpeg',.82))};im.src=r.result};r.readAsDataURL(f)};
  /* An image file from a paste event, or null */
  const pasted=e=>{const it=[...(e.clipboardData&&e.clipboardData.items||[])].find(x=>x.type&&x.type.startsWith('image/'));return it?it.getAsFile():null};
  const credit={en:'Symbols from ARASAAC (arasaac.org): Sergio Palao, Government of Aragón, CC BY-NC-SA.',
                es:'Símbolos de ARASAAC (arasaac.org): Sergio Palao, Gobierno de Aragón, CC BY-NC-SA.'};
  window.AAC_SYM={url,search,word,shrink,pasted,credit,pickKw};
})();
