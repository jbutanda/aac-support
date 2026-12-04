/* Shared word bank for the literacy tools: decodable words.
   w word, p local picture (OpenMoji, already on the site) or null to look up an ARASAAC pictogram at runtime,
   s sounds, one element per phoneme (for blending and segmenting). Letters for spelling come from w. */
window.LIT_WORDS=(()=>{
const S=n=>'../shared/symbols/'+n+'.svg',T=n=>'../talker/symbols/'+n+'.svg';
return [
 {w:'sun',p:S('sun'),s:['s','u','n']},{w:'run',p:S('run'),s:['r','u','n']},{w:'bus',p:S('bus'),s:['b','u','s']},
 {w:'bed',p:S('bed'),s:['b','e','d']},{w:'red',p:S('red'),s:['r','e','d']},{w:'leg',p:S('leg'),s:['l','e','g']},
 {w:'dog',p:S('dog'),s:['d','o','g']},{w:'map',p:S('map'),s:['m','a','p']},{w:'sad',p:T('sad'),s:['s','a','d']},
 {w:'mad',p:S('mad'),s:['m','a','d']},{w:'big',p:T('big'),s:['b','i','g']},{w:'bell',p:S('bell'),s:['b','e','l']},
 {w:'hand',p:S('hand'),s:['h','a','n','d']},{w:'milk',p:S('milk'),s:['m','i','l','k']},{w:'flag',p:S('flag'),s:['f','l','a','g']},
 {w:'drum',p:S('drum'),s:['d','r','u','m']},{w:'arm',p:S('arm'),s:['a','r','m']},{w:'bag',p:S('backpack'),s:['b','a','g']},
 {w:'wet',p:S('water'),s:['w','e','t']},{w:'hot',p:T('hot'),s:['h','o','t']},{w:'sit',p:S('seat'),s:['s','i','t']},
 {w:'nap',p:S('bed'),s:['n','a','p']},{w:'kid',p:S('kid'),s:['k','i','d']},{w:'tub',p:S('bath'),s:['t','u','b']},
 {w:'cat',p:null,s:['k','a','t']},{w:'hat',p:null,s:['h','a','t']},{w:'pig',p:null,s:['p','i','g']},{w:'cup',p:null,s:['k','u','p']},
 {w:'pot',p:null,s:['p','o','t']},{w:'pin',p:null,s:['p','i','n']},{w:'ten',p:null,s:['t','e','n']},{w:'box',p:null,s:['b','o','k','s']},
 {w:'van',p:null,s:['v','a','n']},{w:'jam',p:null,s:['j','a','m']},{w:'fish',p:null,s:['f','i','sh']},{w:'ship',p:null,s:['sh','i','p']},
 {w:'bat',p:null,s:['b','a','t']},{w:'mop',p:null,s:['m','o','p']},{w:'net',p:null,s:['n','e','t']},{w:'bug',p:null,s:['b','u','g']},
 {w:'lip',p:null,s:['l','i','p']},{w:'fan',p:null,s:['f','a','n']},{w:'web',p:null,s:['w','e','b']},{w:'rug',p:null,s:['r','u','g']},
 {w:'log',p:null,s:['l','o','g']},{w:'wig',p:null,s:['w','i','g']},{w:'hen',p:null,s:['h','e','n']},{w:'pen',p:null,s:['p','e','n']},
 {w:'frog',p:null,s:['f','r','o','g']},{w:'crab',p:null,s:['k','r','a','b']},{w:'nest',p:null,s:['n','e','s','t']},{w:'lamp',p:null,s:['l','a','m','p']}
];
})();
/* Letter sounds as the speech engine will say them. Continuous sounds are stretched; stops get a short vowel. */
window.LIT_SOUNDS={a:'a',b:'buh',c:'kuh',d:'duh',e:'eh',f:'fff',g:'guh',h:'huh',i:'ih',j:'juh',k:'kuh',l:'lll',m:'mmm',n:'nnn',o:'ah',p:'puh',q:'kwuh',r:'rrr',s:'sss',t:'tuh',u:'uh',v:'vvv',w:'wuh',x:'ks',y:'yuh',z:'zzz',sh:'shhh',ch:'ch',th:'th'};
window.LIT_KEYWORDS={a:'apple',b:'ball',c:'cake',d:'dog',e:'egg',f:'fire',g:'go',h:'hand',i:'in',j:'juice',k:'key',l:'leg',m:'map',n:'nap',o:'on',p:'pizza',q:'quiet',r:'run',s:'sun',t:'tree',u:'up',v:'van',w:'water',x:'box',y:'yes',z:'zip'};
/* The usual teaching order for letter sounds (Light & McNaughton start with high-utility, visually distinct letters) */
window.LIT_ORDER=['m','a','s','t','p','i','n','d','o','g','b','e','r','u','l','h','f','k','c','w','j','v','y','z','x','q'];

/* Play a letter sound from the recorded clips (literacy/sounds/<letter>.mp3, espeak-ng phonemes, not letter names).
   Falls back to the speech engine with the LIT_SOUNDS string if the clip cannot play. cb runs when done. */
window.LIT_PLAY=(l,cb)=>{const f=(l||'').toLowerCase();const a=new Audio('sounds/'+f+'.mp3');let done=false;const end=()=>{if(done)return;done=true;if(cb)cb()};a.onended=end;a.onerror=()=>{if(done)return;done=true;AAC.speak(LIT_SOUNDS[f]||f,'en',cb)};a.play().catch(()=>a.onerror());setTimeout(end,2500)};
window.LIT_SHOW=l=>'/'+l+'/';
