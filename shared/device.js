/* Robust demo AAC device: 70 core words (60 + a row of high-frequency words), a folder bar, folder pages,
   an ABC keyboard, and word forms (long-press a word, or turn on forms mode and tap it).
   Usage: const d=AAC.Device(el,{lang:()=>'en',onPick:(item,el)=>{}});  item = {id,en,es,c,img}
   Optional: autoHome:()=>bool  go back to Core after a folder word
             visible:()=>Set|null  core ids to show; the rest keep their spots but look blank (hide, don't move)
             formsMode:()=>bool, onFormsUsed:()=>{}  tap opens forms instead of saying the word
   Needs core.js and vocab.js loaded first; forms.js is optional. */
(function(){
const A=window.AAC,FOLD=window.AAC_FOLDERS||[],FORMS=window.AAC_FORMS||{},PL=(window.AAC_PLURAL||{}).en||{};
const vimg=n=>n?'../shared/symbols/v/'+n+'.svg':null;
FOLD.forEach(f=>f.items=f.w.map(([s,en,es,img])=>{const it={id:'f:'+f.id+':'+s,en,es,c:f.c,img:vimg(img)};A.byId[it.id]=it;return it}));
const HOME=[...A.W,...(A.W7||[])];
const KB=['q','w','e','r','t','y','u','i','o','p','a','s','d','f','g','h','j','k','l','ñ','z','x','c','v','b','n','m','’'];
const esPlural=w=>{if(/\s/.test(w))return '';const t=w.toLowerCase();if(/[aeiouáéó]$/.test(t))return w+'s';if(/z$/.test(t))return w.slice(0,-1)+'ces';
  return w.replace(/[áéíóú](?=[a-zñ]*$)/,m=>({á:'a',é:'e',í:'i',ó:'o',ú:'u'}[m]))+'es'};
/* The forms for an item in a language: [] when it has none */
const formsOf=(it,lang)=>{if(!it)return [];const base=it.id.replace(/^f:[^:]+:/,'');const f=FORMS[it.id]||(it.id.startsWith('f:')?null:FORMS[base]);
  if(f&&f[lang])return f[lang].split('|').filter(x=>x&&x!==it[lang]);
  if(it.id.startsWith('f:')&&PL[it.en]){return lang==='en'?[PL[it.en]]:[esPlural(it.es)].filter(Boolean)}
  return []};
A.formsOf=formsOf;
/* A message item for one form of a word */
A.formItem=(base,text)=>{const id='x:'+base.id+':'+text;const it=A.byId[id]||{id,en:text,es:text,c:base.c,img:base.img,base:base.id};A.byId[id]=it;return it};
A.Device=(root,opts)=>{
 const S={page:'core',spell:''};const L=()=>opts.lang();root.classList.add('dvroot');
 const vis=()=>opts.visible?opts.visible():null;
 const key=(it,extra='')=>{const v=vis(),hid=S.page==='core'&&v&&!v.has(it.id),fm=formsOf(it,L()).length;
   return `<button class="k ${it.c}${it.img?'':' txt'}${hid?' hid':''}${fm?' hasf':''}" data-id="${it.id}" aria-label="${A.esc(it[L()])}"${hid?' tabindex="-1" aria-hidden="true"':''} ${extra}>${it.img?`<img src="${it.img}" alt="">`:''}<span class="w">${A.esc(it[L()])}</span></button>`};
 const fkey=f=>`<button class="fk${S.page===f.id?' on':''}" data-f="${f.id}" aria-label="${A.esc(f[L()])}">${f.img?`<img src="${vimg(f.img)}" alt="">`:''}<span>${A.esc(f[L()])}</span></button>`;
 const render=()=>{const es=L()==='es';
  const bar=`<div class="fbar"><button class="fk home${S.page==='core'?' on':''}" data-f="core"><img src="../talker/symbols/i.svg" alt=""><span>${es?'Inicio':'Core'}</span></button>${FOLD.map(fkey).join('')}<button class="fk${S.page==='abc'?' on':''}" data-f="abc"><span class="abc">ABC</span><span>${es?'Teclado':'Spell'}</span></button></div>`;
  let grid;
  if(S.page==='core')grid=HOME.map(w=>key(w)).join('');
  else if(S.page==='abc')grid=`<div class="spell"><b>${A.esc(S.spell)||'<span class="ph">'+(es?'Escriba una palabra...':'Type a word...')+'</span>'}</b></div>${KB.map(c=>`<button class="k kb" data-k="${c}">${c}</button>`).join('')}<button class="k kb" data-k="del" aria-label="${es?'Borrar letra':'Delete letter'}">⌫</button><button class="k kb add" data-k="add">${es?'Agregar':'Add'} ✓</button>`;
  else{const f=FOLD.find(x=>x.id===S.page);grid=f.items.map(it=>key(it)).join('')}
  root.innerHTML=bar+`<div class="dgrid${S.page==='abc'?' kbd':''}">${grid}</div>`};
 const pick=(it,el)=>{opts.onPick(it,el);if(opts.autoHome&&opts.autoHome()&&S.page!=='core'&&S.page!=='abc'){S.page='core';render();opts.onNav&&opts.onNav(S.page)}};
 /* Word forms pop-up */
 let pop=null,popFrom=null;
 const closeForms=()=>{if(!pop)return;pop.remove();pop=null;if(popFrom&&document.body.contains(popFrom))popFrom.focus({preventScroll:true});popFrom=null};
 /* After a finger hold opens the panel, lifting the finger sends a stray tap; ignore that one */
 let swallow=false;
 const openForms=(id,from)=>{const it=A.byId[id];const fs=formsOf(it,L());if(!fs.length)return null;closeForms();popFrom=from||null;
  const es=L()==='es',words=[it[L()],...fs];
  pop=document.createElement('div');pop.className='formpop';pop.setAttribute('role','dialog');pop.setAttribute('aria-label',(es?'Formas de ':'Forms of ')+it[L()]);
  pop.innerHTML=`<div class="fpin"><div class="fphd"><span>${A.esc(it[L()])}</span><button type="button" class="fpx" aria-label="${es?'Cerrar':'Close'}">✕</button></div><div class="fpgrid">${words.map((w,i)=>`<button type="button" class="k ${it.c}${it.img?'':' txt'}" data-form="${i}">${it.img&&i===0?`<img src="${it.img}" alt="">`:''}<span class="w">${A.esc(w)}</span></button>`).join('')}</div></div>`;
  root.appendChild(pop);
  /* Open the panel right next to the word, not in the middle of the board, so it is never off screen */
  const anchor=from||root.querySelector(`.dgrid .k[data-id="${CSS.escape(id)}"]`),inner=pop.querySelector('.fpin');
  if(anchor&&inner){const rr=root.getBoundingClientRect(),kr=anchor.getBoundingClientRect(),ih=inner.offsetHeight,iw=inner.offsetWidth;
   let top=kr.bottom-rr.top+6;if(top+ih>rr.height-6)top=Math.max(6,kr.top-rr.top-ih-6);
   let left=kr.left-rr.left+kr.width/2-iw/2;left=Math.max(6,Math.min(left,rr.width-iw-6));
   inner.style.top=top+'px';inner.style.left=left+'px'}
  inner&&inner.scrollIntoView({block:'nearest',behavior:A.reduced&&A.reduced()?'auto':'smooth'});
  pop.addEventListener('click',e=>{if(swallow){swallow=false;return}if(e.target===pop||e.target.closest('.fpx')){closeForms();return}const b=e.target.closest('[data-form]');if(!b)return;const i=+b.dataset.form;
   const out=i===0?it:A.formItem(it,words[i]);closeForms();pick(out,b)});
  pop.addEventListener('keydown',e=>{if(e.key==='Escape'){e.stopPropagation();closeForms()}});
  const first=pop.querySelector('[data-form="1"]')||pop.querySelector('[data-form]');first&&first.focus({preventScroll:true});
  return pop};
 /* Long-press: hold a word about half a second to see its forms */
 let lp=0,lpFired=false;
 root.addEventListener('pointerdown',e=>{swallow=false;const b=e.target.closest('.dgrid .k[data-id]');lpFired=false;if(!b||pop)return;const id=b.dataset.id;if(!formsOf(A.byId[id],L()).length)return;
  clearTimeout(lp);lp=setTimeout(()=>{lpFired=true;swallow=e.pointerType!=='mouse';b.classList.add('lp');setTimeout(()=>b.classList.remove('lp'),200);openForms(id,b)},480)});
 ['pointerup','pointerleave','pointercancel'].forEach(t=>root.addEventListener(t,()=>clearTimeout(lp)));
 root.addEventListener('contextmenu',e=>{const b=e.target.closest('.dgrid .k[data-id]');if(!b)return;if(formsOf(A.byId[b.dataset.id],L()).length){e.preventDefault();clearTimeout(lp);lpFired=true;openForms(b.dataset.id,b)}});
 root.addEventListener('click',e=>{if(pop&&pop.contains(e.target))return;
  const fb=e.target.closest('[data-f]');if(fb){S.page=fb.dataset.f;render();opts.onNav&&opts.onNav(S.page);return}
  const kb=e.target.closest('[data-k]');if(kb){const k=kb.dataset.k;if(k==='del')S.spell=S.spell.slice(0,-1);else if(k==='add'){const w=S.spell.trim();if(w){const it={id:'t:'+w.toLowerCase(),en:w,es:w,c:'det',img:null};A.byId[it.id]=it;S.spell='';render();opts.onPick(it);return}}else S.spell+=k;render();return}
  const b=e.target.closest('.k[data-id]');if(!b||!A.byId[b.dataset.id])return;
  if(lpFired){lpFired=false;return}
  if(opts.formsMode&&opts.formsMode()&&formsOf(A.byId[b.dataset.id],L()).length){opts.onFormsUsed&&opts.onFormsUsed();openForms(b.dataset.id,b);return}
  pick(A.byId[b.dataset.id],b)});
 render();
 return {render,get page(){return S.page},home(){closeForms();S.page='core';render()},keyEl:id=>root.querySelector(`.dgrid .k[data-id="${CSS.escape(id)}"]`),
  folderOf:id=>{const m=/^(?:x:)?f:([^:]+):/.exec(id);return m?m[1]:'core'},go(p){closeForms();S.page=p;render()},
  openForms,closeForms,formEl:i=>pop&&pop.querySelector(`[data-form="${i}"]`)};
};
})();
