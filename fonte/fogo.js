// ===================== FOGO E COMIDA: fogueira de montar, fogão a lenha, panela, espeto e pratos =====================
// S.fgs: fogueiras montadas [{x,z,h}] (h = horas de fogo que restam); S.fgo: horas de fogo do fogão de casa; S.pan: {d: refeições que restam, m: máximo}
const FOGO={fogao:{galho:2,madeira:6},fogueira:{galho:.5,madeira:6},max:12,prato:2,pedra:4,panela:90,refs:300,velha:90,quantas:3};
Object.assign(NOME,{ensopado:'Ensopado',canjica:'Canjica'});Object.assign(CO,{ensopado:65,canjica:50});
IC.ensopado=IC.panela;IC.canjica=IC.fome;IC.galho="M78 450L64 436 214 278 128 222 138 200 238 252 300 186 288 78 314 74 328 158 430 50 452 70 338 196 424 210 420 236 312 226 246 298 268 392 244 398 222 322Z";
// no espeto: gasta a comida e um graveto. Na panela: até duas coisas, só no fogão
const ESPT={peixe:45,mandioca:30,milho:24},ROCAP=['feijao','abobora','tomate','mandioca','milho'];
const PRATO={ensopado:()=>S.inv.peixe>0&&(S.inv.mandioca>0||!S.inv.tomate)?{peixe:1,mandioca:1}:{peixe:1,tomate:1},canjica:()=>({milho:1,leite:1}),marmita:()=>{const c={};let n=0;for(const k of ROCAP)for(let i=0;i<S.inv[k]&&n<2;i++){c[k]=(c[k]||0)+1;n++}return n>1?c:{feijao:1,abobora:1}}};
let FGA=null;const FGM=[];                      // FGA: o fogo aberto no painel ('fogao', 'rancho' ou a própria fogueira)
const fgs=()=>S.fgs||=[],horaF=o=>o==='fogao'?S.fgo||0:o==='rancho'?99:o.h,durH=h=>h>=1?`${Math.floor(h)} h${h%1>=.17?' '+Math.floor(h%1*6)*10:''}`:`${max(5,Math.ceil(h*12)*5)} min`;
// ---- fogueira montada
function mkFg(f){const g=new THREE.Group(),a=[];for(let i=0;i<9;i++){const r=i*PI*2/9;a.push([esf(.15+hash(i,3)*.05),i%2?0x8d8a84:0x767169,[sin(r)*.52,.07,cos(r)*.52],[i,i*2,0]])}
 for(let i=0;i<5;i++){const r=i*PI*2/5;a.push([new THREE.CylinderGeometry(.045,.06,.78,5),i%2?0x6b4426:0x7d5230,[sin(r)*.17,.2,cos(r)*.17],[cos(r)*-.95,0,sin(r)*.95]])}peca(a,g);
 const c=chama.clone();c.position.set(0,.08,0);g.add(c);g.ch=c;g.f=f;g.position.set(f.x,alt(f.x,f.z)-.02,f.z);scene.add(g);g.o={x:f.x,z:f.z,r:0};OBS.push(g.o);FGM.push(g)}
function refazFg(){for(const g of FGM){scene.remove(g);g.children[0].geometry.dispose();OBS.splice(OBS.indexOf(g.o),1)}FGM.length=0;fgs().forEach(mkFg)}
// chão seco, firme e livre, perto da pessoa
function lugarFg(){const P=S.eu;if(S.bordo||S.mont||nadando||DEN)return null;for(const v of [0,.7,-.7,1.4,-1.4,2.4,-2.4,PI]){const x=P.x+sin(P.r+v)*1.7,z=P.z+cos(P.r+v)*1.7,h=alt(x,z);if(deck(x,z)!=null||h<supA(x,z)+.25||abs(h-alt(P.x,P.z))>.6||abs(alt(x+.5,z)-h)>.35||abs(alt(x,z+.5)-h)>.35)continue;if(OBS.some(o=>o.r>0&&hypot(o.x-x,o.z-z)<o.r+.7))continue;if(fgs().some(f=>hypot(f.x-x,f.z-z)<1.3))continue;const e={x,z};empurraS(e,.7);if(hypot(e.x-x,e.z-z)>.01)continue;return[x,z]}return null}
const naoFg=()=>fgs().length>=FOGO.quantas?'já tem 3':S.chuva>0?'está chovendo':lugarFg()?'':'sem lugar aqui';
FAZV.fogueira={n:'Fogueira',i:'fogo',g:'pronta',c:{galho:5,pedra:4},f:()=>{const p=lugarFg();if(!p)return;const f={x:+p[0].toFixed(2),z:+p[1].toFixed(2),h:5*FOGO.fogueira.galho};fgs().push(f);mkFg(f)}};
// o tempo do jogo gasta a lenha; a chuva apaga o que está descoberto
function gastaFg(h){S.fgo=max(0,(S.fgo||0)-h);for(const f of fgs())f.h=S.chuva>0?0:max(0,f.h-h)}
// fogo aceso mais perto, para a luz da noite
function luzFg(P,R){let m=null,d=R;const v=(x,z)=>{const e=hypot(P.x-x,P.z-z);if(e<d){d=e;m=[x,z]}};v(...L.fogo);for(const f of S.fgs||[])if(f.h>0)v(f.x,f.z);return m}
let fgF=0;function fogoT(dt){fgF-=dt;const s=fgF<0;if(s)fgF=.45;for(const g of FGM){const a=g.f.h>0;g.ch.visible=a;if(!a)continue;const k=min(1,.55+g.f.h*.3);g.ch.scale.copy(chama.scale).multiplyScalar(k*.85);if(s&&hypot(S.eu.x-g.f.x,S.eu.z-g.f.z)<40)pof(g.f.x+(random()-.5)*.2,g.position.y+1,g.f.z,.25+random()*.3,1.4,.1,1.5,.14,0xb8aca2)}}
// ---- ações
function acoesF(ad){ad(...L.fogo,3.4,'Usar a fogueira',.1,()=>abreFg('rancho'));for(const f of fgs())ad(f.x,f.z,2.4,f.h>0?'Usar a fogueira':'Acender a fogueira',.1,()=>abreFg(f))}
const abreFg=o=>{FGA=o;abre('fogo')};
// ---- painel
function painelG(){const o=FGA,h=horaF(o),fo=o==='fogao',T=fo?FOGO.fogao:FOGO.fogueira,ab=o&&o.h!=null,ch=ab&&S.chuva>0,N=noFg(o),lo=N.length>=VAGA(o);
 let t='';if(o!=='rancho')t+=`<div class="sep">${ic('fogo')}${ch?'A chuva apagou':h>0?'Fogo para '+durH(h):'Apagado: ponha lenha'}</div><div class="gr rc">${['madeira','galho'].map(k=>btV('g_l'+k,k,k==='madeira'?'Pôr madeira':'Pôr graveto','+'+durH(T[k]),ch||!S.inv[k]||h>FOGO.max-.1,'',S.inv[k])).join('')}${ab?btV('g_desm','pedra','Desmanchar','',false):''}</div>`;
 t+=`<div class="sep">${ic('tempo')}No fogo${N.length&&h<=0&&N.some(q=>q.h>0)?': parado, sem lenha':''}</div><div class="gr rc">${N.map((q,i)=>fichaF('g_c',i,NOME[q.o],q.o,q,q.q)).join('')}${vagaF(VAGA(o)-N.length)}</div>`;
 const M=Object.keys(COZ).filter(k=>S.inv[k]>0);t+=`<div class="sep">${ic('saco')}Do seu alforje</div><div class="gr rc">${M.map(k=>{const c=COZ[k],g=c.pan||fo?{}:{galho:1};return btV('g_e'+k,k,NOME[c.o],h<=0?'sem fogo':lo?'fogo cheio':c.pan&&!temPd()?'falta panela':relF(c.h),h<=0||lo||c.pan&&!temPd()||!tem(g),c.pan||fo?'':cst({c:g}),S.inv[k])}).join('')||'<span style="grid-column:1/-1">Nada para cozinhar. Traga peixe, carne, mandioca ou milho.</span>'}</div>`;
 if(fo)t+=`<div class="sep">${ic('panela')}Na panela</div><div class="gr rc">${temPd()?Object.keys(PRATO).map(k=>{const c=PRATO[k]();return btV('g_p'+k,k,NOME[k],h<=0?'sem fogo':lo?'fogo cheio':relF(HPR),h<=0||lo||!tem(c),cst({c}))}).join(''):'<span>Falta uma panela. O ferreiro faz e vende; às vezes aparece uma velha no que você revira.</span>'}</div>`;if(temPd())t+=`<div class="gr">${tlP()}</div>`;return t}
const tlP=()=>S.pan?`<div class="t p">${ic('panela')}<span>Panela de ferro</span>${porcF(S.pan.d,FOGO.refs)}</div>`:'';
function clicaG(b){const o=FGA,q=b[0],k=b.slice(1);
 if(b==='panela'){if(S.din<FOGO.panela||temPn())return;S.din-=FOGO.panela;novaPn();SOM.ok();return}
 if(b==='cpan'){if(!S.pan||!tem(CPAN))return;gasta(CPAN);S.pan.m=max(FOGO.refs*.5,S.pan.m-FOGO.refs*.1);S.pan.d=S.pan.m;[0,130,260].forEach(t=>setTimeout(SOM.bate,t));aviso('Panela consertada');return}
 if(b==='desm'){const i=fgs().indexOf(o);if(i<0)return;fgs().splice(i,1);refazFg();SOM.madeira();fecha();for(const it of noFg(o)){const n=it.h>0?it.k:it.o;S.inv[n]=(S.inv[n]||0)+it.q}ganha('pedra',FOGO.pedra);return}
 const h=horaF(o);if(q==='l'){if(!S.inv[k]||h>FOGO.max-.1||o.h!=null&&S.chuva>0)return;const v=(o==='fogao'?FOGO.fogao:FOGO.fogueira)[k];S.inv[k]--;if(o==='fogao')S.fgo=min(FOGO.max,h+v);else o.h=min(FOGO.max,h+v);SOM.madeira();som(700,.25,'sawtooth',.03,200);return}
 if(q==='c'){pegaFg(o,+k);return}if(h<=0)return;
 if(q==='e'){poeFg(o,k);return}
 if(q==='p'&&o==='fogao'&&PRATO[k]&&S.pan&&S.pan.d>0){const c=PRATO[k]();if(!tem(c)||noFg(o).length>=VAGA(o))return;gasta(c);S.fgo=max(HPR+.1,h-FOGO.prato+HPR);noFg(o).push({k,o:k,q:1,h:HPR,t:HPR});SOM.ok();S.fez.cozinhou=1;CM.fogao.tr=.4;if(--S.pan.d<=0)aviso('A panela furou. O ferreiro conserta.',4);else if(S.pan.d===20)aviso('A panela está quase furando.',3)}}
// ---- panela: comprar, forjar, achar e consertar
const CPAN={minerio:1,carvao:1},temPn=()=>S.pan&&S.pan.d>FOGO.refs*.5,novaPn=()=>S.pan={d:FOGO.refs,m:FOGO.refs};
REC.forja.push({n:'Panela de ferro',d:'Para cozinhar no fogão',c:{ferro:2},ja:temPn,f:novaPn});RI['Panela de ferro']='panela';
const consP=()=>(S.pan&&S.pan.d<S.pan.m*.95?`<div class="sep">${ic('martelo')}Consertar a panela</div><div class="gr rc">${btV('g_cpan','panela','Panela de ferro',Math.ceil(S.pan.d/FOGO.refs*100)+'%',!tem(CPAN),cst({c:CPAN}))}</div>`:'');
const painelN=()=>(temPn()?'':`<div class="sep">${ic('loja')}Comprar</div><div class="gr">${btV('g_panela','panela','Panela de ferro','$'+FOGO.panela,S.din<FOGO.panela)}</div>`)+consP();
function achaPn(p){if(S.pan||random()>=p)return;S.pan={d:FOGO.velha,m:FOGO.refs*.5};setTimeout(()=>{flut('panela','');SOM.meta();aviso('Você achou uma panela velha.',4)},2600)}
// revirar: a chance cresce a cada vez, e na terceira vem
const revPn=()=>{if(!S.pan)achaPn(.34*(S.fez.rpn=(S.fez.rpn||0)+1))};
