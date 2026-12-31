// ===================== CRIADOR DE PERSONAGEM (30/12/2026): esquema de servidor de RP. Identidade, corpo, rosto por regiões, cabelo e barba, roupa =====================
// Medidas em passos de -10 a 10 (0 = de fábrica), todas dentro da FICHA: salvam, passam pela rede e valem para qualquer pessoa. A lista delas e medeC ficam no começo de avatar.js; as contas do rosto, em gente/corpo.js (op.rx)
const MESC=['janeiro','fevereiro','março','abril','maio','junho','julho','agosto','setembro','outubro','novembro','dezembro'],ORIC=['Do porto','Do rancho','Da mata','Da serra','Do mangue','De além-mar','Ninguém sabe'],SOBC=['Barreto','Falcão','Moura','Tavares','Rocha','Navarro','Salgado','Ferraz','Coutinho','Prado','Lobo','Vidal'];
// conjuntos prontos saíram (pedido do dono, 30/12/2026): todo mundo nasce civil. Roupa de pirata e de ofício vem com a profissão, porque é por ela que o povo trata a pessoa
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
function identH(){const p=CRI.p,[n,s]=partesNC(p);return`<label class="cpi"><span>Nome</span><input data-id="n" maxlength="16" autocomplete="off" autocapitalize="words" spellcheck="false" value="${escC(n)}"></label><label class="cpi"><span>Sobrenome</span><input data-id="s" maxlength="14" autocomplete="off" autocapitalize="words" spellcheck="false" value="${escC(s)}"></label>${barC('ida','Idade',p.ida,18,80,p.ida)}${setaC('dia','Dia em que nasceu',p.dia)}${setaC('mes','Mês em que nasceu',MESC[p.mes])}${setaC('ori','De onde veio',ORIC[p.ori])}`}
const chipsC=()=>`<div class="chips">${REGC.map(([k,n])=>`<button data-rg="${k}" aria-pressed="${CRI.rg===k}">${n}</button>`).join('')}<button data-rg="marcas" aria-pressed="${CRI.rg==='marcas'}">Marcas</button></div>`;
const botC=(a,b)=>()=>`<div class="bx">${a?`<button data-fz="sorte">Sortear</button>`:''}${b?`<button data-fz="zera">Voltar ao normal</button>`:''}</div>`;
const cxC=(t,x)=>`<section class="bl">${t?`<h3>${t}</h3>`:''}${x}</section>`;
// grade de fotos e fileira de cores: o clique cai em cliqueC
const fotC=(k,L,at,cl_='')=>`<div class="gr ${cl_}">${L.map(([v,n,sem])=>`<button data-es="${k}:${v}" aria-pressed="${at===v}" aria-label="${n}">${sem?`<svg viewBox="0 0 24 24" class="nada"><path d="M5 5l14 14M19 5 5 19"/></svg>`:'<canvas width="112" height="112"></canvas>'}${n&&!/^\d/.test(n)?`<em>${n}</em>`:''}</button>`).join('')}</div>`;
const corC=(k,L,at)=>`<div class="ti">${L.map(([v,a,b],i)=>`<button data-es="${k}:${v}" style="--a:${a};--b:${b||a}" aria-label="Cor ${i+1}" aria-pressed="${at===v}"></button>`).join('')}</div>`;
const trioC=(k,L,at)=>`<div class="sg">${L.map((n,i)=>`<button data-es="${k}:${i}" aria-pressed="${at===i}">${n}</button>`).join('')}</div>`;
const hexL=L=>L.map(v=>[v,hx(v)]);
// compartimentos da roupa: [título da divisão, [[campo, nome, pode ficar sem]]]
const GAVR=[['Parte de cima',[['ra','Camisa'],['rb','Por cima da camisa',1],['rc','Casaco',1]]],['Parte de baixo',[['rd','Calça e saia'],['rg','Avental',1],['rk','Perneira',1]]],['Pés e cabeça',[['rf','Calçado',1],['re','Chapéu',1]]],['Acessórios',[['rh','Lenço e xale',1],['ri','Bolsa',1],['rj','Óculos',1]]]];
const NOGR={rb:p=>p.sx?'Corpete':'Colete',rd:p=>p.sx?'Saia e calça':'Calça',rh:p=>p.sx?'Lenço e xale':'Lenço',re:p=>p.sx?'Chapéu e lenço':'Chapéu'};
const pecasDe=(k,sx)=>LUR[k].filter(n=>serveR(n,sx)&&!MOCS.has(n)),setR='<svg class="st_" viewBox="0 0 24 24"><path d="M5 9l7 7 7-7"/></svg>';
const palR=(n,t)=>{const c=CATR[n][3][t];return/^palha/.test(n)?[c.base,c.faixa]:[c.base,c.det]};
function gavC(k,n,sem){const p=CRI.p,L=pecasDe(k,p.sx);if(!L.length)return'';const q=tiraR(p[k]),ab=CRI.gv===k,nm=(NOGR[k]?NOGR[k](p):n);
 return`<div class="gv${ab?' ab':''}" data-gv="${k}"><button class="gt" data-ga="${k}" aria-expanded="${ab}"><span class="qd">${q?`<canvas width="112" height="112" data-mp="${q[0]}:${q[1]}"></canvas>`:'<svg viewBox="0 0 24 24" class="nada"><path d="M5 5l14 14M19 5 5 19"/></svg>'}</span><span class="tx"><b>${nm}</b><i>${q?CATR[q[0]][0]:'Sem'}</i></span>${q?`<u style="--a:${palR(...q)[0]};--b:${palR(...q)[1]}"></u>`:''}${setR}</button>${ab?`<div class="gd">${fotC(k,[...(sem?[[0,'Sem',1]]:[]),...L.map(n=>[poR(n,q&&q[0]===n?q[1]:0),CATR[n][0]])],p[k]||0)}${q&&CATR[q[0]][3].length>1?`<p>Cor</p>${corC(k,CATR[q[0]][3].map((c,i)=>[poR(q[0],i),...palR(q[0],i)]),p[k])}`:''}</div>`:''}</div>`}
const conjDe=sx=>CONJR.map((c,i)=>[c,i]).filter(([c])=>(c[1]==='m')===!!sx);
const poeConj=(p,i)=>{for(const k of LUK)p[k]=0;const v=CONJR[i][5];for(const n in v)p[LUDE[n]]=poR(n,v[n]);p.ch=p.re?7:0;return p};
const qualConj=p=>{const a=conjDe(p.sx).find(([c,i])=>{const q=poeConj({},i);return LUK.every(k=>(q[k]||0)===(p[k]||0))});return a?a[0][0]:null};
function roupaH(){const p=CRI.p,ab=CRI.gv==='conj',n=qualConj(p);return`<div class="gv cj${ab?' ab':''}" data-gv="conj"><button class="gt" data-ga="conj" aria-expanded="${ab}"><span class="tx"><b>Conjuntos</b><i>${n||'Escolher um pronto'}</i></span>${setR}</button>${ab?`<div class="gd">${fotC('conj',conjDe(p.sx).map(([c,i])=>[i,c[0]]),n?CONJR.findIndex(c=>c[0]===n&&(c[1]==='m')===!!p.sx):-1,'gd3')}</div>`:''}</div>`+GAVR.map(([t,L])=>{const h=L.map(q=>gavC(...q)).join('');return h?`<h3 class="dv">${t}</h3>${h}`:''}).join('')}
function telaC(){const p=CRI.p;switch(CRI.ab){
 case'ident':return cxC('',fotC('sx',[[0,'Homem'],[1,'Mulher']],p.sx,'gd2'))+cxC('Documento',identH());
 case'corpo':return cxC('Porte',trioC('po',['Magro','Médio','Forte'],p.po)+barC('al','Altura',cmC(p),...LIMC.al(p),cmC(p)+' cm'))+cxC('Pele',corC('pe',hexL(PELES),p.pe))+cxC('Medidas',barsC(CORC)()+botC(1,1)());
 case'rosto':{const r=REGC.find(r=>r[0]===CRI.rg);return chipsC()+(r?(r[0]==='cabeca'?cxC('Formato',fotC('rs',[0,1,2].map(i=>[i,i+1+'º formato']),p.rs)):'')+cxC(r[1],barsC(r[2])()+botC(1,1)()):cxC('Marcas',fotC('mk',[[0,'Sem'],[1,'Sardas'],[2,'Cicatriz']],p.mk)))}
 case'cabelo':return cxC('Corte',fotC('cab',CABL.map((v,i)=>[v,i+1+'º corte']),p.cab)+(p.cab?corC('cc',hexL(CABC),p.cc):''))+(p.sx?'':cxC('Barba',fotC('bb',[0,1,2,3,4,5].map(i=>[i,i+1+'ª barba']),p.bb)+(p.bb?corC('cb',hexL(CABC),p.cb>=0?p.cb:p.cc):'')));
 default:return roupaH()}}
// cada foto é tirada uma vez e fica guardada; duas por quadro para não travar
const FOTR=new Map;function fotosC(){const c=CRI,p=c.p;c.fila=[];const q=(cv,k,f)=>{const I=FOTR.get(k);if(I)cv.getContext('2d').putImageData(I,0,0);else c.fila.push([cv,k,f])};
 document.querySelectorAll('#pec canvas').forEach(cv=>{if(cv.dataset.mp){const [n,t]=cv.dataset.mp.split(':');return q(cv,'p'+n+t+p.sx,()=>fotoP(n,+t,p.sx))}const [k,v]=cv.parentElement.dataset.es.split(':');if(LUR[k]){const [n,t]=tiraR(+v);return q(cv,'p'+n+t+p.sx,()=>fotoP(n,t,p.sx))}
  if(k==='conj')return q(cv,'c'+v+p.pe+'_'+p.cab+p.cc+p.bb+p.rs,()=>fotoG({...poeConj({...p,al:1},+v)},'corpo'));
  const w={...p,al:1,[k]:+v};let z='rosto';if(k==='sx'){z='corpo';if(+v!==p.sx){Object.assign(w,roupaPara({...w},+v),{cab:+v?6:1,bb:0})}}if(k==='cab')z='cabelo';if(k!=='sx')w.ch=0;if(k==='rs')w.bb=0;if(z==='rosto')w.cab=1;q(cv,k+v+JSON.stringify(w),()=>fotoG(w,z,k==='cab'&&[6,8,9,11,14].includes(+v)?1.5:k==='cab'&&[13,16].includes(+v)?1.25:1))})}
function tiraFoto(cena,y,x0=0,z0=0){const o=R.getClearColor(new THREE.Color()).getHex(),oa=R.getClearAlpha();R.setRenderTarget(rtM);R.setClearColor(0,0);R.clear();R.render(cena,camM);R.readRenderTargetPixels(rtM,0,0,TMR,TMR,bufM);R.setRenderTarget(null);R.setClearColor(o,oa);const I=new ImageData(TMR,TMR);for(let j=0;j<TMR;j++)for(let i=0;i<TMR;i++){const a=((TMR-1-j)*TMR+i)*4,b=(j*TMR+i)*4;I.data[b]=SRG[bufM[a]];I.data[b+1]=SRG[bufM[a+1]];I.data[b+2]=SRG[bufM[a+2]];I.data[b+3]=bufM[a+3]}return I}
let pecM=null;function fotoP(n,t,sx){const g=pecaR(n,CATR[n][3][t],sx),b=g.boundingBox;if(!pecM){pecM=new THREE.Mesh(g,MAT2);cenM.add(pecM)}pecM.geometry=g;pecM.visible=true;if(bonM)bonM.g.visible=false;const x=(b.min.x+b.max.x)/2,y=(b.min.y+b.max.y)/2,z=(b.min.z+b.max.z)/2,w=hypot(b.max.x-b.min.x,b.max.z-b.min.z)*.96,h=b.max.y-b.min.y,D=max(w,h)*.55/Math.tan(11*PI/180)+.1;camM.position.set(x+sin(.5)*D,y+D*.2,z+cos(.5)*D);camM.lookAt(x,y,z);const I=tiraFoto(cenM);pecM.visible=false;return I}
function fotoG(p,z,s=1){if(!bonM){bonM=corpo(p,{},MAT);cenM.add(bonM.g)}bonM.g.visible=true;veste(bonM,p,{},false);passada(bonM,0,0);const av_=avJa(bonM),[y,d,a]=VISM[z],f=p.sx?.93:1;camM.position.set(sin(a)*d*s,y*f+.06*d-(s>1?.06:0),cos(a)*d*s);camM.lookAt(0,y*f-(s>1.3?.12:s>1?-.02:0),0);const I=tiraFoto(cenM);soltaA(av_);return I}
function umaFoto([cv,k,f]){if(!cv.isConnected)return;let I=FOTR.get(k);if(!I){I=f();if(FOTR.size>400)FOTR.delete(FOTR.keys().next().value);FOTR.set(k,I)}cv.getContext('2d').putImageData(I,0,0)}
// desenha o painel. rola = fica onde estava
function painelC(rola){const e=$('pec'),y=rola?e.scrollTop:0,ch=rola&&e.querySelector('.chips')?.scrollLeft||0;$('cria').dataset.ab=CRI.ab;e.innerHTML=telaC();e.scrollTop=y;const c=e.querySelector('.chips');if(c)c.scrollLeft=ch;fotosC()}
// quem troca de peça leva junto o que combina: colete só vai com casaca
function regraR(p,k){const n=q=>tiraR(p[q])?.[0],c=n('rc');if(k==='rc'&&p.rb&&c&&(p.sx||c!=='casaca'))p.rb=0;if(k==='rb'&&p.rb&&c&&(p.sx||c!=='casaca'))p.rc=0;if(k==='re')p.ch=p.re?7:0;return p}
// a mesma roupa no outro corpo: o que não serve vira a peça parecida
function roupaPara(p,sx){const T={camisola:'camisa',bata:'camisa',corpete:'colete',jaquetaF:'jaqueta',saia:'calcao',saiaDupla:'calcao',saiaRodada:'larga',saiaRoca:'ceroula',palhaLarga:'palha',touca:'toucaH',turbante:'lencoCab',chinela:'sapatoLaco',avental:'aventalCouro',lencoCruz:'lencoPesc',xale:'lencoPesc',pano:'lencoPesc',colete:'corpete',jaqueta:'jaquetaF',casaca:'jaquetaF',gibao:'corpete',larga:'saia',chapCouro:'palhaRoca',toucaH:'touca',aventalCouro:'avental',calcao:'saia'};for(const k of LUK){const q=tiraR(p[k]);if(!q)continue;let n=q[0];if(serveR(n,sx)&&!(sx&&n==='calcao')&&!(sx&&n==='camisa'))continue;n=sx&&n==='camisa'?'camisola':T[n];if(!n||LUDE[n]!==k){p[k]=0;if(n&&serveR(n,sx))p[LUDE[n]]=poR(n,CATR[n][3][q[1]]?q[1]:0);continue}p[k]=serveR(n,sx)?poR(n,CATR[n][3][q[1]]?q[1]:0):0}p.sx=sx;regraR(p,'rc');p.ch=p.re?7:0;return p}
function sorteiaR(p){const L=conjDe(p.sx),[c]=escolhe(L);poeConj(p,CONJR.indexOf(c));for(const k of LUK){const q=tiraR(p[k]);if(!q)continue;let n=q[0];if(['ra','rd','rf','re'].includes(k)&&random()<.3)n=escolhe(pecasDe(k,p.sx));p[k]=poR(n,floor(random()*CATR[n][3].length))}if(p.re&&random()<.25)p.re=0;p.ch=p.re?7:0;return p}
const FOGR={re:'chapeu',rj:'rosto',rf:'botas',rh:'peito',ra:'peito',rb:'peito',rc:'peito'};
// ---------- mudar
const guardaC=()=>{const c=CRI,j=JSON.stringify(c.p);if(c.un[c.un.length-1]!==j){c.un.push(j);if(c.un.length>40)c.un.shift()}};
function voltaC(){const c=CRI;let j;while((j=c.un.pop())&&j===JSON.stringify(c.p));if(!j)return;c.p=JSON.parse(j);$('nome').value=c.p.nome;medeNC();vestir();SOM.madeira();painelC(true)}
// valor de uma barra ou seta; a malha só é refeita uma vez por quadro
function valC(k,v){const p=CRI.p;if(k==='al'){const [a,b]=LIMC.al(p);v=cl(v,a,b);p.al=v/(p.sx?162:172);EU.g.scale.setScalar(p.al);return v+' cm'}if(k==='ida')return p.ida=cl(v,18,80);if(k==='dia'||k==='mes'||k==='ori'){const [a,n]=k==='dia'?[1,[31,29,31,30,31,30,31,31,30,31,30,31][p.mes]]:[0,k==='mes'?12:ORIC.length];p[k]=a+((v-a)%n+n)%n;if(k==='mes'){p.dia=min(p.dia,[31,29,31,30,31,30,31,31,30,31,30,31][p.mes]);const d=document.querySelector('[data-vx=dia]');if(d)d.textContent=p.dia}return k==='dia'?p.dia:k==='mes'?MESC[p.mes]:ORIC[p.ori]}v=cl(Math.round(v),-10,10);p[k]=v;CRI.suja=1;return v>0?'+'+v:v}
function entraC(t){const p=CRI.p,D=t.dataset;if(D.id){const [n,s]=partesNC(p);if(D.id==='n')juntaNC(p,limpaC(t.value).trim(),s);else juntaNC(p,n,limpaC(t.value).trim());return true}if(!D.x)return false;if(CRI.pg!==D.x){CRI.pg=D.x;guardaC()}const r=valC(D.x,+t.value);t.nextElementSibling.nextElementSibling.textContent=r;return true}
function cliqueC(b){const D=b.dataset,p=CRI.p;if(D.ga){const k=CRI.gv===D.ga?null:D.ga;CRI.gv=k;CRI.fo=k&&FOGR[k]||null;SOM.madeira();painelC(true);if(k){const e=$('pec'),g=e.querySelector(`[data-gv=${k}]`);if(g)e.scrollTop=max(0,g.offsetTop-e.firstElementChild.offsetTop-6)}return true}
 if(D.es){const i=D.es.indexOf(':'),k=D.es.slice(0,i),v=+D.es.slice(i+1);guardaC();if(k==='conj'){poeConj(p,v);CRI.fo=null}else if(k==='sx'){if(v===p.sx)return true;trocaSx(v)}else{p[k]=v;if(LUR[k]){regraR(p,k);CRI.fo=FOGR[k]||null}}vestir();SOM.toque();painelC(true);return true}
 if(D.ps){const [k,d]=D.ps.split(':');guardaC();CRI.pg='';const a=k==='al'?cmC(p):p[k]||0,r=valC(k,a+ +d),L=b.parentElement;L.querySelector('[data-vx]').textContent=r;const i=L.querySelector('input');if(i)i.value=k==='al'?cmC(p):p[k];SOM.toque();return true}
 if(D.rg){CRI.rg=D.rg;const r=REGC.find(r=>r[0]===D.rg);CRI.ra=r?r[3]:.4;SOM.toque();painelC(true);$('pec').scrollTop=0;return true}
 if(D.fz){guardaC();const K=CRI.ab==='corpo'?KCO:(REGC.find(r=>r[0]===CRI.rg)||REGC[0])[2].map(q=>q[0]);for(const k of K)p[k]=D.fz==='zera'?0:sorteC(9);vestir();SOM.madeira();painelC(true);return true}
 return true}
const sorteC=n=>Math.round((random()+random()-1)*n);
// pessoa sorteada: rosto e corpo variam pouco, para sair sempre alguém possível
function sorteiaC_(sx=random()<.5?0:1){const p=sorteia();if(p.sx!==sx){p.sx=sx;p.cab=sx?6:1;p.bb=0}sorteiaR(p);for(const k of KRX)p[k]=sorteC(6);for(const k of KCO)p[k]=sorteC(4);p.al=(sx?153+floor(random()*18):162+floor(random()*20))/(sx?162:172);const [n,s]=sorteiaN(sx);p.nome=nomeC(n+' '+s);p.sob=s;identC(p);return p}
// trocar de homem para mulher leva junto o que serve aos dois
function trocaSx(v){const p=CRI.p,m=cmC(p),[n,s]=partesNC(p);p.sx=v;p.cab=v?6:1;p.bb=0;p.al=cl(m+(v?-10:10),...LIMC.al(p))/(v?162:172);roupaPara(p,v);if(NOMES[1-v].includes(n))juntaNC(p,escolhe(NOMES[v]),s)}
// ---------- modelos do criador: cada ajuste cria uma malha; joga fora as que não servem mais
let MDC=null;function limpaMC(fim){if(!MDC)return;const L=Object.keys(CORPOS).filter(k=>!MDC.has(k));if(L.length>(fim?1:40))for(const k of L.slice(0,fim?-1:-20))delete CORPOS[k];if(fim)MDC=null}
// ---------- câmera: arrastar para o lado gira, para cima e para baixo sobe e desce, dois dedos aproximam
const FOCC={ident:[.98,2.62],corpo:[.98,2.62],rosto:[1.51,.64],cabelo:[1.5,.86],roupa:[1,2.05],chapeu:[1.6,1.05],botas:[.3,1.15],peito:[1.18,1.5]};
const alvoCC=()=>{const c=CRI,[y,d]=FOCC[c.fo||c.ab],D=cl(d*c.zo,.42,2.9);return[cl(y+c.py,.2,1.75),D]};
function abaC(k){const c=CRI;c.ab=k;c.fo=null;c.zo=1;c.py=0;c.ra=k==='rosto'?(REGC.find(r=>r[0]===c.rg)?.[3]??.4):k==='cabelo'?.6:null;vestir()}
function olhoCC(){const c=CRI;c.zo=1;c.py=0;c.fo=c.fo?null:['rosto','cabelo'].includes(c.ab)?'corpo':'rosto';SOM.toque()}
{const P=new Map;let d0=0,z0=1;const c=$('c');c.addEventListener('pointerdown',e=>{if(!CRI)return;const q=giro(e.clientX,e.clientY);P.set(e.pointerId,q);CRI.ra=null;if(P.size===2){const [a,b]=[...P.values()];d0=hypot(a[0]-b[0],a[1]-b[1]);z0=CRI.zo}});
 addEventListener('pointermove',e=>{const o=P.get(e.pointerId);if(!CRI||!o)return;const q=giro(e.clientX,e.clientY);P.set(e.pointerId,q);if(P.size===2){const [a,b]=[...P.values()],d=hypot(a[0]-b[0],a[1]-b[1]);if(d0>20)CRI.zo=cl(z0*d0/max(d,20),.35,2.4)}else{const dy=q[1]-o[1];if(abs(dy)>abs(q[0]-o[0])*.6)CRI.py=cl(CRI.py+dy*.0021*alvoCC()[1],-1.2,.8)}});
 for(const k of ['pointerup','pointercancel'])addEventListener(k,e=>P.delete(e.pointerId));c.addEventListener('wheel',e=>{if(CRI)CRI.zo=cl(CRI.zo*Math.exp(e.deltaY*.001),.35,2.4)},{passive:true})}
function criadorT(dt){const c=CRI;if(c.suja&&(c.sjT=(c.sjT||0)-dt)<=0){c.suja=0;c.sjT=.07;vestir(1)}if(c.ra!=null){const d=wr(c.ra-c.r);c.r+=d*min(1,dt*5);c.rv=0;if(abs(d)<.01)c.ra=null}}
