// ===================== CRIADOR DE PERSONAGEM (30/12/2026): esquema de servidor de RP. Identidade, corpo, rosto por regiões, cabelo e barba, roupa =====================
// Medidas em passos de -10 a 10 (0 = de fábrica), todas dentro da FICHA: salvam, passam pela rede e valem para qualquer pessoa. A lista delas e medeC ficam no começo de avatar.js; as contas do rosto, em gente/corpo.js (op.rx)
const MESC=['janeiro','fevereiro','março','abril','maio','junho','julho','agosto','setembro','outubro','novembro','dezembro'],ORIC=['Do porto','Do rancho','Da mata','Da serra','Do mangue','De além-mar','Ninguém sabe'],SOBC=['Barreto','Falcão','Moura','Tavares','Rocha','Navarro','Salgado','Ferraz','Coutinho','Prado','Lobo','Vidal'];
// roupas prontas: [nome dele, nome dela, peças, diferença dela]
const PRONC=[
['Corsário','Corsária',{tp:2,c1:0xefe6d2,c2:0x2b3f63,cx:0xe9b93f,bt:1,c3:0xd8c8a8,bo:0x2f2019,ch:6,c5:0x2b3f63,ln:0,c4:0xb8432a}],
['Marujo','Maruja',{tp:1,c1:0xefe6d2,c2:0x2f5a86,cx:0xefe6d2,bt:0,c3:0x3f5f86,bo:0x3a3230,ch:0,c5:0x3a3230,ln:1,c4:0xb8432a}],
['Contramestre','Contramestra',{tp:0,c1:0xefe6d2,c2:0xa8362a,cx:0xe9b93f,bt:1,c3:0x3a3a44,bo:0x5b3018,ch:6,c5:0x4a2c1c,ln:1,c4:0xe9b93f}],
['Sombra','Sombra',{tp:5,c1:0x55565c,c2:0x2b2a30,cx:0x8a8d94,bt:1,c3:0x2f2c30,bo:0x1f1712,ch:2,c5:0x2a282c,ln:1,c4:0x7a1f1a}],
['Taverneiro','Taverneira',{tp:4,c1:0xe9b93f,c2:0x7a2f3f,cx:0xefe6d2,bt:0,c3:0x4b4238,bo:0x5b3018,ch:0,c5:0x7a4a26,ln:1,c4:0x5d7a58},{bt:3,c3:0x2f5a66}],
['Ferreiro','Ferreira',{tp:3,c1:0x8d8371,c2:0x4a2c1c,cx:0xe9d9b0,bt:0,c3:0x3a3230,bo:0x2f2019,ch:0,c5:0x3a3230,ln:0,c4:0xb8432a}],
['Lavrador','Lavradora',{tp:1,c1:0x5d7a58,c2:0x3a4a34,cx:0xefe6d2,bt:0,c3:0x6a5a44,bo:0x7a4a26,ch:1,c5:0xd9b06c,ln:1,c4:0xc9752d}],
['Náufrago','Náufraga',{tp:4,c1:0xd9cdb0,c2:0x8d8371,cx:0xd9cdb0,bt:2,c3:0x8a7a5e,bo:0x7a4a26,ch:0,c5:0xd9b06c,ln:0,c4:0x8d8371}]];
const prontoC=(i,sx)=>({...PRONC[i][2],...(sx&&PRONC[i][3]||{})}),ROUK=new Set(['tp','c1','c2','cx','bt','c3','bo','ch','c5','ln','c4']);
// ---------- nome
const limpaC=t=>String(t||'').replace(/[<>&"'`]/g,'').replace(/\s+/g,' ').trimStart(),nomeC=t=>limpaC(t).trim().slice(0,28);
function partesNC(p){const n=nomeC(p.nome),s=p.sob?nomeC(p.sob):'';if(s&&n.endsWith(' '+s))return[n.slice(0,-s.length-1),s];const i=n.lastIndexOf(' ');return i<0?[n,'']:[n.slice(0,i),n.slice(i+1)]}
function juntaNC(p,n,s){p.nome=nomeC(n+' '+s);p.sob=nomeC(s);$('nome').value=p.nome;medeNC()}
const medeNC=()=>{const n=$('nome').value.length;$('nome').style.fontSize=n>20?'17px':n>14?'20px':''};
function sorteiaN(sx){return[escolhe(NOMES[sx]),escolhe(SOBC)]}
function identC(p){if(!p.dia)Object.assign(p,{dia:1+floor(random()*28),mes:floor(random()*12),ida:18+floor(random()*28),ori:floor(random()*ORIC.length)});if(!p.sob&&!/ /.test(p.nome||'')){p.sob=escolhe(SOBC);p.nome=nomeC((p.nome||escolhe(NOMES[p.sx]))+' '+p.sob)}}
// ---------- desenho do painel
const escC=t=>t.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const barC=(k,n,v,a=-10,b=10,t=v>0?'+'+v:v)=>`<div class="sl"><span>${n}</span><button data-ps="${k}:-1" aria-label="${n}: menos">‹</button><input type="range" min="${a}" max="${b}" step="1" value="${v}" data-x="${k}" aria-label="${n}"><button data-ps="${k}:1" aria-label="${n}: mais">›</button><b data-vx="${k}">${t}</b></div>`;
const barsC=(L)=>()=>L.map(([k,n])=>barC(k,n,CRI.p[k]||0)).join('');
const cmC=p=>Math.round((p.sx?162:172)*p.al),setaC=(k,n,t)=>`<div class="sl st"><span>${n}</span><button data-ps="${k}:-1" aria-label="${n}: anterior">‹</button><em data-vx="${k}">${t}</em><button data-ps="${k}:1" aria-label="${n}: próximo">›</button></div>`;
const LIMC={al:p=>p.sx?[149,175]:[158,186],ida:()=>[18,80]};
function identH(){const p=CRI.p,[n,s]=partesNC(p);return`<label class="cp"><span>Nome</span><input data-id="n" maxlength="16" autocomplete="off" autocapitalize="words" spellcheck="false" value="${escC(n)}"></label><label class="cp"><span>Sobrenome</span><input data-id="s" maxlength="14" autocomplete="off" autocapitalize="words" spellcheck="false" value="${escC(s)}"></label>${barC('ida','Idade',p.ida,18,80,p.ida)}${setaC('dia','Dia em que nasceu',p.dia)}${setaC('mes','Mês em que nasceu',MESC[p.mes])}${setaC('ori','De onde veio',ORIC[p.ori])}`}
const chipsC=()=>`<div class="chips">${REGC.map(([k,n])=>`<button data-rg="${k}" aria-pressed="${CRI.rg===k}">${n}</button>`).join('')}<button data-rg="marcas" aria-pressed="${CRI.rg==='marcas'}">Marcas</button></div>`;
const botC=(a,b)=>()=>`<div class="bx">${a?`<button data-fz="sorte">Sortear</button>`:''}${b?`<button data-fz="zera">Voltar ao normal</button>`:''}</div>`;
function secsC(){const p=CRI.p,g=(n,k,v,z)=>({n,k,v,z}),c=(n,k,v)=>({n,k,c:v}),h=f=>({h:f}),T=t=>h(()=>`<h3>${t}</h3>`);switch(CRI.ab){
 case'ident':return[g('','sx',[0,1],'corpo'),h(identH)];
 case'corpo':return[{n:'Porte',k:'po',v:[0,1,2],t:['Magro','Médio','Forte']},h(()=>barC('al','Altura',cmC(p),...LIMC.al(p),cmC(p)+' cm')),h(barsC(CORC)),c('Pele','pe',PELES),h(botC(1,1))];
 case'rosto':{const r=REGC.find(r=>r[0]===CRI.rg);return[h(chipsC),...(r?[...(r[0]==='cabeca'?[g('Formato','rs',[0,1,2],'rosto')]:[]),h(barsC(r[2])),...(r[0]==='olhos'?[c('Cor dos olhos','ol',OLC)]:[]),h(botC(1,1))]:[g('Marcas','mk',[0,1,2],'rosto')])]}
 case'cabelo':return[g('Corte','cab',[...CABS.keys()],'cabelo'),c('Cor do cabelo','cc',CABC),...(p.sx?[]:[g('Barba','bb',[0,1,2,3,4,5],'rosto'),...(p.bb?[c('Cor da barba','cb',CABC)]:[])])];
 default:return[{n:'Conjuntos prontos',k:'pr',v:PRONC.map((_,i)=>i),z:'corpo',nm:PRONC.map(q=>q[p.sx])},g('Parte de cima','tp',[0,1,2,3,4,5],'cima'),c('Camisa','c1',ROUC),...(temC2(p)?[c(p.tp===0?'Colete':p.tp===4?'Corpete':'Casaco','c2',ROUC)]:[]),...(temCx(p)?[c('Detalhes','cx',ROUC)]:[]),g('Parte de baixo','bt',p.sx?[0,1,2,3]:[0,1,2],'baixo'),c(p.bt===3?'Saia':'Calça','c3',ROUC),c('Botas','bo',[0x5b3018,0x2f2019,0x8a4a22,0xa8703a,0x3a3230,0x7a2f3f,0xd8c8a8]),g('Chapéu','ch',[0,6,1,2,3,4,5],'chapeu'),...(p.ch?[c('Cor do chapéu','c5',[0xd9b06c,0xb98548,0x7a4a26,0x3a2a22,0x2a282c,...ROUC])]:[]),{n:'Lenço no pescoço',k:'ln',v:[0,1],t:['Sem','Com']},...(p.ln?[c('Cor do lenço','c4',ROUC)]:[])]}}
// ---------- mudar
const guardaC=()=>{const c=CRI,j=JSON.stringify(c.p);if(c.un[c.un.length-1]!==j){c.un.push(j);if(c.un.length>40)c.un.shift()}};
function voltaC(){const c=CRI;let j;while((j=c.un.pop())&&j===JSON.stringify(c.p));if(!j)return;c.p=JSON.parse(j);$('nome').value=c.p.nome;medeNC();vestir();SOM.madeira();painelC(true)}
// valor de uma barra ou seta; a malha só é refeita uma vez por quadro
function valC(k,v){const p=CRI.p;if(k==='al'){const [a,b]=LIMC.al(p);v=cl(v,a,b);p.al=v/(p.sx?162:172);EU.g.scale.setScalar(p.al);return v+' cm'}if(k==='ida')return p.ida=cl(v,18,80);if(k==='dia'||k==='mes'||k==='ori'){const [a,n]=k==='dia'?[1,[31,29,31,30,31,30,31,31,30,31,30,31][p.mes]]:[0,k==='mes'?12:ORIC.length];p[k]=a+((v-a)%n+n)%n;if(k==='mes'){p.dia=min(p.dia,[31,29,31,30,31,30,31,31,30,31,30,31][p.mes]);const d=document.querySelector('[data-vx=dia]');if(d)d.textContent=p.dia}return k==='dia'?p.dia:k==='mes'?MESC[p.mes]:ORIC[p.ori]}v=cl(Math.round(v),-10,10);p[k]=v;CRI.suja=1;return v>0?'+'+v:v}
function entraC(t){const p=CRI.p,D=t.dataset;if(D.id){const [n,s]=partesNC(p);if(D.id==='n')juntaNC(p,limpaC(t.value).trim(),s);else juntaNC(p,n,limpaC(t.value).trim());return true}if(!D.x)return false;if(CRI.pg!==D.x){CRI.pg=D.x;guardaC()}const r=valC(D.x,+t.value);t.nextElementSibling.nextElementSibling.textContent=r;return true}
function cliqueC(b){const D=b.dataset,p=CRI.p;if(D.ps){const [k,d]=D.ps.split(':');guardaC();CRI.pg='';const a=k==='al'?cmC(p):p[k]||0,r=valC(k,a+ +d),L=b.parentElement;L.querySelector('[data-vx]').textContent=r;const i=L.querySelector('input');if(i)i.value=k==='al'?cmC(p):p[k];SOM.toque();return true}
 if(D.rg){CRI.rg=D.rg;const r=REGC.find(r=>r[0]===D.rg);CRI.ra=r?r[3]:.4;SOM.toque();painelC(true);$('pec').scrollTop=0;return true}
 if(D.fz){guardaC();const K=CRI.ab==='corpo'?KCO:(REGC.find(r=>r[0]===CRI.rg)||REGC[0])[2].map(q=>q[0]);for(const k of K)p[k]=D.fz==='zera'?0:sorteC(9);vestir();SOM.madeira();painelC(true);return true}
 return!b.parentElement.dataset.i}
const sorteC=n=>Math.round((random()+random()-1)*n);
// pessoa sorteada: rosto e corpo variam pouco, para sair sempre alguém possível
function sorteiaC_(sx=random()<.5?0:1){const p=sorteia();if(p.sx!==sx){p.sx=sx;p.cab=sx?6:1;p.bb=0;if(p.bt===3&&!sx)p.bt=0}for(const k of KRX)p[k]=sorteC(6);for(const k of KCO)p[k]=sorteC(4);p.al=(sx?153+floor(random()*18):162+floor(random()*20))/(sx?162:172);if(random()<.5)Object.assign(p,prontoC(floor(random()*PRONC.length),sx));const [n,s]=sorteiaN(sx);p.nome=nomeC(n+' '+s);p.sob=s;identC(p);return p}
// trocar de homem para mulher leva junto o que serve aos dois
function trocaSx(v){const p=CRI.p,m=cmC(p),[n,s]=partesNC(p);p.sx=v;p.cab=v?6:1;p.bb=0;p.al=cl(m+(v?-10:10),...LIMC.al(p))/(v?162:172);if(p.bt===3&&!v)p.bt=0;if(p.pr!=null)Object.assign(p,prontoC(p.pr,v));if(NOMES[1-v].includes(n))juntaNC(p,escolhe(NOMES[v]),s)}
// ---------- modelos do criador: cada ajuste cria uma malha; joga fora as que não servem mais
let MDC=null;function limpaMC(fim){if(!MDC)return;const L=Object.keys(CORPOS).filter(k=>!MDC.has(k));if(L.length>(fim?1:40))for(const k of L.slice(0,fim?-1:-20))delete CORPOS[k];if(fim)MDC=null}
// ---------- câmera: arrastar para o lado gira, para cima e para baixo sobe e desce, dois dedos aproximam
const FOCC={ident:[.98,2.62],corpo:[.98,2.62],rosto:[1.51,.64],cabelo:[1.5,.86],roupa:[1,2.05],chapeu:[1.55,.95],botas:[.42,1.25]};
const alvoCC=()=>{const c=CRI,[y,d]=FOCC[c.fo||c.ab],D=cl(d*c.zo,.42,2.9);return[cl(y+c.py,.2,1.75),D]};
function abaC(k){const c=CRI;c.ab=k;c.fo=null;c.zo=1;c.py=0;c.ra=k==='rosto'?(REGC.find(r=>r[0]===c.rg)?.[3]??.4):k==='cabelo'?.6:null;vestir()}
function olhoCC(){const c=CRI;c.zo=1;c.py=0;c.fo=c.fo?null:['rosto','cabelo'].includes(c.ab)?'corpo':'rosto';SOM.toque()}
{const P=new Map;let d0=0,z0=1;const c=$('c');c.addEventListener('pointerdown',e=>{if(!CRI)return;const q=giro(e.clientX,e.clientY);P.set(e.pointerId,q);CRI.ra=null;if(P.size===2){const [a,b]=[...P.values()];d0=hypot(a[0]-b[0],a[1]-b[1]);z0=CRI.zo}});
 addEventListener('pointermove',e=>{const o=P.get(e.pointerId);if(!CRI||!o)return;const q=giro(e.clientX,e.clientY);P.set(e.pointerId,q);if(P.size===2){const [a,b]=[...P.values()],d=hypot(a[0]-b[0],a[1]-b[1]);if(d0>20)CRI.zo=cl(z0*d0/max(d,20),.35,2.4)}else{const dy=q[1]-o[1];if(abs(dy)>abs(q[0]-o[0])*.6)CRI.py=cl(CRI.py+dy*.0021*alvoCC()[1],-1.2,.8)}});
 for(const k of ['pointerup','pointercancel'])addEventListener(k,e=>P.delete(e.pointerId));c.addEventListener('wheel',e=>{if(CRI)CRI.zo=cl(CRI.zo*Math.exp(e.deltaY*.001),.35,2.4)},{passive:true})}
function criadorT(dt){const c=CRI;if(c.suja){c.suja=0;vestir(1)}if(c.ra!=null){const d=wr(c.ra-c.r);c.r+=d*min(1,dt*5);c.rv=0;if(abs(d)<.01)c.ra=null}}
