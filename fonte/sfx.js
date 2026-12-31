// ===================== GRAVAÇÕES (31/12/2026, escolhidas pelo dono na Central de sons) =====================
// sons.json: som -> gravações em mp3 (feito por fonte/prototipos/sons/jogo.py, todas com a mesma altura). Aqui fica o volume de cada uma no jogo, de 0 a 1 e pouco.
const SXV={amigo:.4,aviso:.5,naopode:.32,moeda:.4,roupa:.35,passo_madeira:.17,passo_pedra:.17,passo_agua:.2,pulo:.25,pouso:.32,rola:.35,escada:.2,corda:.4,solta:.35,dor:.6,cansa:.35,come:.35,doente:.5,
 silvo_soco:.3,soco:.7,silvo:.4,silvo2:.45,faca:.4,corte:.6,pancada:.8,bloqueio:.65,defesa:.4,perdeu:.5,caiu:.5,revolver:.95,carabina:1.1,sniper:1.15,tirolonge:.55,passou:.4,recarga:.42,vazia:.4,saca:.35,guarda:.3,roleta:.16,luneta:.28,alvo:.45,garrafa:.5,sineta:.4,quebra:.6,
 machado:.55,arvore:.85,picareta:.5,martelo:.5,forja:.55,serra:.4,cava:.42,desmonta:.5,porta:.42,portaf:.42,porteira:.5,bau:.55,trincar:.22,pino:.5,trincou:.5,destranca:.55,senha:.35,canhaolonge:.7,bordada:.4,mastro:.9,barril:1.15,fortecai:1,velanegra:.7,range:.22,mergulho:.65,nado:.28,escapou:.35,vara:.5,
 acende:.45,fogueira:.5,fritura:.4,pefogo:.5,boi:.45,galo:.45,ovelha:.35,porco:.35,passaro:.16,gaivota:.2,coruja:.24,muleta:.6,contagem:.5,ilhasem:.55,assobioilha:.32,vento:1,uivo:1,onda:.5,chuva:1,trovao:.95,mata:1},
 SXLA=new Set(['fogueira','fritura','vento','uivo','chuva','mata']),SXD={},SXQ={},SXN=[];let sxTx=null,sxP=0,sxF=0,sxFila=[],sxLim=null,sxAC=null;
const sxOn=()=>AC&&AC.state==='running';
async function sxPega(){if(sxP)return;sxP=1;try{const r=await fetch('sons.json');if(!r.ok)throw 0;sxTx=await r.json();sxFila=Object.keys(sxTx)}catch(e){setTimeout(()=>sxP=0,20000)}}
// o som contínuo emenda o fim com o começo, para não estalar
function sxEm(b){const n=b.length,m=floor(b.sampleRate*.06),k=floor(b.sampleRate*.5),N=n-2*m-k;if(N<k*2)return b;const o=b.getChannelData(0),c=AC.createBuffer(1,N,b.sampleRate),d=c.getChannelData(0);for(let i=0;i<N;i++)d[i]=i<k?o[m+i]*Math.sqrt(i/k)+o[m+N+i]*Math.sqrt(1-i/k):o[m+i];return c}
function sxAbre(k){const L=sxTx&&sxTx[k];if(!L||SXD[k])return;const D=SXD[k]=[];for(const t of L)try{AC.decodeAudioData(b64(t).buffer,b=>D.push(SXLA.has(k)?sxEm(b):b),()=>{})}catch(e){}}
// saída dos sons gravados: um limitador, para muita coisa junta não chiar
function sxSai(){if(sxAC!==AC){sxAC=AC;for(const k in SXD)delete SXD[k];for(const k in SXQ)delete SXQ[k];SXN.length=0;sxLim=AC.createDynamicsCompressor();sxLim.threshold.value=-3;sxLim.knee.value=3;sxLim.ratio.value=20;sxLim.attack.value=.002;sxLim.release.value=.18;const q=AC.createGain();q.gain.value=.82;sxLim.connect(q).connect(sdS('e'))}return sxLim}
// toca um som. x e z: de onde vem (some com a distância e sai do lado certo); al: até onde se ouve
function sfx(k,v=1,x,z,al=45){if(!sxOn()||!(SXV[k]>0))return;const n=AC.currentTime;sxSai();if(!SXD[k])sxAbre(k);const D=SXD[k];if(!D||!D.length||n-(SXQ[k]||-1)<.035)return;let g=SXV[k]*v,p=0;
 if(x!=null){const dx=x-S.eu.x,dz=z-S.eu.z,d=hypot(dx,dz);if(d>=al)return;g*=(1-d/al)**1.6;p=-sin(wr(atan2(dx,dz)-CAM.yaw))*.7*min(1,d/5)}if(g<.004)return;for(let i=SXN.length;i--;)if(SXN[i]<n)SXN.splice(i,1);if(SXN.length>=18)return;SXQ[k]=n;
 const s=AC.createBufferSource(),q=AC.createGain();s.buffer=D[floor(random()*D.length)];s.playbackRate.value=.96+random()*.08;SXN.push(n+s.buffer.duration);q.gain.value=g;s.connect(q);if(p&&AC.createStereoPanner){const w=AC.createStereoPanner();w.pan.value=p;q.connect(w).connect(sxLim)}else q.connect(sxLim);s.start();sfx.n=(sfx.n||0)+1;(sfx.u||=[]).push(k);if(sfx.u.length>40)sfx.u.shift()}
// o mesmo som, e quem está na sala e perto também ouve, no lugar certo
let sxR=0;function sfxJ(k,v=1,x,z){sfx(k,v,x,z);if(!JPS.size||!JJ.on)return;const n=performance.now();if(n-sxR<110)return;sxR=n;mandaJJ({k:'s',s:k,v:f2J(v),x:f2J(x??S.eu.x),z:f2J(z??S.eu.z)})}
function sfxVJ(p,o){if(typeof o.s!=='string'||!Object.hasOwn(SXV,o.s)||DEN||CRI||!rodando)return;sfx(o.s,cl(nuJ(o.v),0,1),nuJ(o.x),nuJ(o.z),42)}
// tiro dos outros: de perto é a arma, de longe é o eco
function tiroL(w,x,z){const D=hypot(x-S.eu.x,z-S.eu.z);if(D>55)return sfx('tirolonge',1,x,z,280);if(w==='espingarda')return estouro(.4*cl(1.2-D/70,.2,1),.65,.42);sfx(w==='revolver'?'revolver':w==='precisao'?'sniper':'carabina',.8,x,z,110)}
const bateF=(t,id,x,z)=>sfxJ(id==='shovel-dig'?'cava':id==='mining'?'picareta':id==='hammering'?/forja|ferro|bigorna/i.test(t)?'forja':/serr/i.test(t)?'serra':'martelo':'machado',1,x,z);
// ---------- som contínuo: liga quando precisa e desliga sozinho
const SXC={};function sxC(k,g,t=.5){if(!sxOn())return;sxSai();let c=SXC[k];const n=AC.currentTime;if(c&&c.ac!==AC)c=SXC[k]=null;if(!c){if(g<.002)return;if(!SXD[k])sxAbre(k);const b=SXD[k]&&SXD[k][0];if(!b)return;const s=AC.createBufferSource(),q=AC.createGain();s.buffer=b;s.loop=true;q.gain.value=0;s.connect(q).connect(sxLim);s.start(0,random()*b.duration);c=SXC[k]={s,q,ac:AC,z:0}}c.q.gain.setTargetAtTime(g*SXV[k],n,t);if(g<.002){c.z=c.z||n;if(n-c.z>4){try{c.s.stop()}catch(e){}SXC[k]=null}}else c.z=0;return 1}
// ---------- passos: os meus e os dos outros, conforme o chão
const pisoS=(x,z,b)=>b?'passo_madeira':DEN||typeof SL!=='undefined'&&SL?'passo_madeira':abs(denI(x,z)[0])<IGR.w&&abs(denI(x,z)[1])<IGR.p?'passo_pedra':naPt(x,z)||deck(x,z)!=null?'passo_madeira':fundaE(x,z)>.04?'passo_agua':topoR(x,z)||z>176&&z<228&&x>-62&&x<52&&alt(x,z)>AG+1.1?'passo_pedra':'';
const pasS=v=>v>3.1?1.45:.82;let pasM=0,mtT=0,mtQ=0,ambT=0,slA={};
function passosT(dt){const P=S.eu,v=EU.mv||0;if(!S.mont&&!nadando&&!PU&&v>.35){pasM+=v*dt;if(pasM>pasS(v)){pasM=0;const k=pisoS(P.x,P.z,S.bordo);if(k)sfx(k,v>3.1?1:.6)}}else pasM=.5;
 for(const p of JPS.values()){const e=p.e;if(!e||!p.o||!p.o.g.visible||e.m||!(e.v>.35)||hypot(p.x-P.x,p.z-P.z)>22){p.pas=.5;continue}p.pas=(p.pas||0)+e.v*dt;if(p.pas>pasS(e.v)){p.pas=0;const k=pisoS(p.x,p.z,e.b||e.c);if(k)sfx(k,e.v>3.1?1:.6,p.x,p.z,22)}}}
// ---------- bichos e mar: sorteio pela hora do mundo, então quem está junto ouve a mesma coisa, do mesmo lugar
function sorteS(k,seg,chance,f){const n=floor(S.h*25/seg);if(slA[k]===n)return;const era=slA[k];slA[k]=n;if(era==null)return;const c=k.length*17+k.charCodeAt(0);if(hash(n,c)<chance)f(hash(n,c+31),hash(n,c+57))}
const longeS=(a,b,q=60)=>[(floor(S.eu.x/q)+a)*q,(floor(S.eu.z/q)+b)*q];
function vivoS(dt){const P=S.eu,h=S.h,dia=h>5.5&&h<18.5,sec=!(S.chuva>0),dm=S.bordo?0:min(max(0,costa(P.x)-P.z),abs(hypot(P.x-ILH.x,P.z-ILH.z)-26));
 if((mtT-=dt)<0){mtT=2;let n=0;for(const a of ARV)if(abs(a.x-P.x)<24&&abs(a.z-P.z)<24)n++;mtQ=S.bordo?0:cl((n-6)/12)}
 if(dia&&sec)sorteS('passaro',5,dm>25&&!S.bordo?.6:.12,(a,b)=>sfx('passaro',1,...longeS(a,b),75));
 if(dia&&dm<45)sorteS('gaivota',9,.55,(a,b)=>sfx('gaivota',1,...longeS(a,b),80));if(!dia&&!S.bordo&&dm>25)sorteS('coruja',21,.6,(a,b)=>sfx('coruja',1,...longeS(a,b),80));
 if(h>5&&h<6.6)sorteS('galo',11,.7,()=>sfx('galo',1,CU.x1+6,CU.z0,130));
 for(const o of BC){const k=o.b.k==='Pig'?'porco':o.b.k==='Sheep'?'ovelha':'';if(k&&hypot(o.b.x-P.x,o.b.z-P.z)<26)sorteS(k,13,.4,()=>sfx(k,1,o.b.x,o.b.z,28))}{const o=BOIS.find(o=>hypot(o.b.x-P.x,o.b.z-P.z)<30);if(o)sorteS('boi',19,.35,()=>sfx('boi',.7,o.b.x,o.b.z,34))}
 if(S.bordo)sorteS('range',5,.35+.3*cl(NAU.v/6),()=>sfx('range',.7+.3*cl(NAU.v/6)));if(!S.bordo&&dm<38)sorteS('onda',4,.8,()=>sfx('onda',1-dm/40))}
// fogo aceso e comida no fogo perto
function fogoS(){const P=S.eu;let f=0,c=0;const q=(x,z,o,l)=>{const d=hypot(x-P.x,z-P.z);if(d<11){const g=(1-d/11)**1.5;f=max(f,g);if(l&&l.some(k=>k.h>0))c=max(c,g)}};for(const o of fgs())if(o.h>0)q(o.x,o.z,o,noFg(o));return[f,c]}
// chamado a cada quadro
function sfxT(dt){if(!rodando)return;if(!sxP)sxPega();if(!sxOn())return;sxSai();if(sxFila.length&&(sxF-=dt)<0){sxF=.06;const k=sxFila.shift();if(!SXLA.has(k))sxAbre(k)}passosT(dt);if(DEN){for(const k of SXLA)sxC(k,0,.3);return}vivoS(dt);if((ambT-=dt)<0){ambT=.25;const [f,c]=fogoS();sxC('fogueira',f*.6);sxC('fritura',c*.45);sxC('mata',S.h>5.5&&S.h<18.5&&!(S.chuva>0)?mtQ*.13:0,1.2)}}
