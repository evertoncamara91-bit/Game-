// ===================== PESCA: só com a vara na mão. A da loja aguenta mais que a feita em casa =====================
// S.varas: [{l:1 da loja | 0 feita, d:0..100}]; a primeira é a que está em uso
const VARA=[{n:'Vara de galho',us:18,ch:.6,s:3.7},{n:'Vara da loja',us:60,ch:.78,s:3}],MERC={vara:22,linha:4,tecido:9};let vrM=false,vrB=false,vrT=0,vrP=0,vrA=0;
const varas=()=>S.varas||=[],vAt=()=>varas()[0];
// lugares: beira do rio e do riacho, praia, cais, ponte e embarcação parada
function aguaPerto(){const P=S.eu;if(nadando||S.mont)return false;if(S.bordo){const B=S.bordo;if(!nauA()||NAU.v>1)return false;return B.l?!!C.remos:abs(B.x)>1&&B.z<0}
 if(naPt(P.x,P.z))return alt(P.x,P.z)<AG-.4;const d=deck(P.x,P.z);if(d!=null)return P.z>240||P.z<200;
 if(riaD(P.x,P.z)<4.6)return true;if(P.z<205)return abs(P.x-rioX(P.z))<15&&alt(P.x,P.z)<.5;for(let i=0;i<8;i++)if(funda(P.x+cos(i*PI/4)*3,P.z+sin(i*PI/4)*3)>.35)return true;return false}
function usaVara(){const v=vAt();if(!v)return;v.d=max(0,v.d-100/VARA[v.l].us);if(v.d<=0){varas().shift();vrM=false;for(const [f,l] of [[300,.16],[170,.2]])som(f,l,'square',.1,f*.4);aviso('A vara quebrou.',3)}else if(v.d<22&&v.d+100/VARA[v.l].us>=22)aviso('A vara está rachando.',3);salvar()}
function pesca_(){const v=vAt();if(!v)return;if(random()<VARA[v.l].ch)ganha('peixe',1);else{flut('vara','escapou');SOM.toque()}usaVara()}
function acaoV(A){A=A.filter(a=>a.t!=='Pescar');const v=vAt();if(!v||!aguaPerto()||MI.on)return A;vrT=6;
 const im=A.some(a=>/bordo|Mercado|terra$|cais$/.test(a.t));if(S.bordo&&A.some(a=>a.t==='Descer em terra'))return A;
 // em cima de outra ação importante, a pesca espera a pessoa parar um pouco
 if(vrM)A.push({d:im&&vrP<1.5?9:-1.4,t:'Pescar',s:VARA[v.l].s,fer:'vara',pode:true,f:pesca_});
 // a bordo, a vara só entra depois de um tempo parado: antes disso o botão é o de descer ou pular
 else if(!S.bordo||vrP>2.5)A.push({d:S.bordo?-1:1.6,t:'Pegar a vara',s:.25,pode:true,f:()=>{vrM=true;vrT=6;SOM.madeira();S.viu.Pescar=0}});
 return A.sort((a,b)=>a.d-b.d)}
function pescaT(dt){if(vrB!==!!S.bordo){vrB=!!S.bordo;vrP=0}vrP=vel<.2&&NAU.v<1?vrP+dt:0;if(!vrM)return;if(!vAt()||MI.on||S.mont||nadando||DEN||S.bordo&&(NAU.v>1.5||S.bordo.l&&!C.remos)){vrM=false;return}if(vel>1&&(vrT-=dt)<0)vrM=false}
// vara em pé, na mão direita, enquanto anda ou espera
function seguraV(){vrA+=((vrM&&!(prog>0&&atual&&atual.fer))-vrA)*.2;if(vrA<.02)return;P1(bD,lerp(bD.rotation.x,-.35,vrA),0,lerp(bD.rotation.z,-.12,vrA),lerp(bD.j.rotation.x,-1.25,vrA));bD.m.rotation.x=.95*vrA}
// uma dica só, na primeira vez que para na beira sem vara
function dicaV(){if(!S.fez.vara&&!vAt()&&!S.bordo&&vrP>3&&aguaPerto()&&rodando&&!painel&&avT<=0){S.fez.vara=1;aviso('Para pescar é preciso uma vara. Tem na barraca da praia e na da ponte, ou faça a sua no alforje.',6)}}
// painéis
const durV=v=>`<span class="pr" style="background:${corW(v.d)}">${Math.ceil(v.d)}%</span>`,tlV=()=>varas().map((v,i)=>`<div class="t p">${ic('vara')}<span>${VARA[v.l].n}</span>${durV(v)}</div>`).join('');
const FAZV={linha:{n:'Linha de pesca',i:'corda',c:{fibra:2,tecido:1},f:()=>S.inv.linha++},vara:{n:'Vara de galho',i:'vara',c:{galho:2,linha:1},f:()=>varas().push({l:0,d:100})}};
const btV=(k,i,n,pr,des,cst='',q='')=>`<button class="t ${des?'p':''}" data-vp="${k}" ${des?'disabled':''}>${q!==''?`<b>${q}</b>`:''}${ic(i)}<span>${n}</span>${cst}${pr?`<span class="pr">${pr}</span>`:''}</button>`;
const painelV=()=>`<div class="sep">${ic('vara')}Pesca</div><div class="gr rc">${tlV()}${Object.entries(FAZV).map(([k,o])=>btV('f_'+k,o.i,o.n,'',!tem(o.c)||k==='vara'&&varas().length>2,cst(o))).join('')}${btV('rasga','camisa','Rasgar um pano da roupa',S.fez.rasga===S.dia?'amanhã':'',S.fez.rasga===S.dia)}</div>`;
const painelM=()=>`<div class="sep">${ic('loja')}Comprar</div><div class="gr">${btV('c_vara','vara','Vara de pesca','$'+MERC.vara,S.din<MERC.vara||varas().length>2,'',varas().length)}${btV('c_linha','corda','Linha de pesca','$'+MERC.linha,S.din<MERC.linha,'',S.inv.linha)}${btV('c_tecido','tecido','Tecido','$'+MERC.tecido,S.din<MERC.tecido,'',S.inv.tecido)}</div>${varas().length?`<div class="sep">${ic('vara')}Suas varas</div><div class="gr">${tlV()}</div>`:''}<div class="sep">${ic('moeda')}Vender</div><div class="gr">${S.inv.peixe?btV('v_peixe','peixe','Peixe','+$'+VENDE.peixe*S.inv.peixe,false,'',S.inv.peixe):'<span>Nenhum peixe para vender</span>'}</div>`;
function clicaV(k){const [a,b]=k.split('_');if(a==='f'){const o=FAZV[b];if(!tem(o.c))return;gasta(o.c);o.f();SOM.madeira();aviso(o.n+': pronta')}
 else if(k==='rasga'){if(S.fez.rasga===S.dia)return;S.fez.rasga=S.dia;S.inv.tecido++;som(900,.2,'sawtooth',.05,300);aviso('+1 tecido',1.6)}
 else if(a==='c'){if(S.din<MERC[b]||b==='vara'&&varas().length>2)return;S.din-=MERC[b];if(b==='vara'){varas().unshift({l:1,d:100})}else S.inv[b]++;SOM.ok()}
 else if(k==='v_peixe'){S.din+=VENDE.peixe*S.inv.peixe;S.inv.peixe=0;S.fez.vendeu=1;SOM.meta()}salvar()}
