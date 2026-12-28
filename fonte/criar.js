// ===================== ALFORJE: aba "Alforje" (o que se carrega) e aba "Criar" (receitas por categoria, uma aberta de cada vez) =====================
// receita nova no alforje: entra em FAZV (pesca.js) e na categoria aqui; as de bancada vêm de REC e aqui só mostram onde se faz
let ABA=0,CAT=null;
const DEF=k=>({k:'f_'+k,...FAZV[k],ch:()=>k==='vara'&&varas().length>2?'já tem 3':k==='fogueira'?naoFg():temT(k)?'já tem':''}),DEB=(p,i)=>({...REC[p][i],i:RI[REC[p][i].n],on:p==='banca'?'na carpintaria':'na forja'});
const CATS={fogo:{n:'Fogo e comida',i:'fogo',l:()=>[DEF('fogueira')]},
 pesca:{n:'Pesca',i:'vara',l:()=>[DEF('linha'),DEF('vara')]},
 mat:{n:'Materiais',i:'tecido',l:()=>[{k:'rasga',n:'Rasgar um pano da roupa',i:'camisa',c:{},ch:()=>S.fez.rasga===S.dia?'amanhã':''},DEB('banca',0),DEB('forja',0)]},
 fer:{n:'Ferramentas',i:'machado',l:()=>[DEF('mtosco'),DEF('ptosco'),...[2,3,4,5,1].map(i=>DEB('forja',i))]},
 obra:{n:'Rancho',i:'martelo',l:()=>[1,2].map(i=>DEB('banca',i))}};
const daC=r=>!r.on&&!r.ch()&&tem(r.c),nC=c=>c.l().filter(daC).length;
const cardC=r=>r.on?`<div class="t p">${ic(r.i)}<span>${r.n}</span>${r.ja&&r.ja()?'<span class="pr">pronto</span>':cst(r)+`<span class="onde">${r.on}</span>`}</div>`:btV(r.k,r.i,r.n,r.ch(),!daC(r),cst(r));
const painelCri=()=>Object.entries(CATS).map(([k,c])=>{const q=nC(c),a=CAT===k;return`<button class="cat" data-cat="${k}" aria-expanded="${a}">${ic(c.i)}<span>${c.n}</span>${q?`<b>${q}</b>`:''}<i></i></button>${a?`<div class="gr rc">${c.l().map(cardC).join('')}</div>`:''}`}).join('');
const abasA=()=>`<div class="ab2" role="tablist">${['Alforje','Criar'].map((n,i)=>`<button role="tab" data-aba="${i}" aria-selected="${ABA===i}">${n}</button>`).join('')}</div>`;
function clicaC(D){if(D.aba!=null){ABA=+D.aba;if(ABA&&!CAT)CAT=Object.keys(CATS).find(k=>nC(CATS[k]))||'pesca';const c=$('pn').querySelector('.cp');if(c)c.scrollTop=0;SOM.toque();return 1}
 if(D.cat){CAT=CAT===D.cat?'':D.cat;SOM.toque();if(CAT)setTimeout(()=>{const b=$('pn').querySelector('.cat[aria-expanded=true]'),c=b&&b.closest('.cp');if(c)c.scrollTop+=b.getBoundingClientRect()[DEITA?'right':'top']*(DEITA?-1:1)-c.getBoundingClientRect()[DEITA?'right':'top']*(DEITA?-1:1)-12});return 1}}
