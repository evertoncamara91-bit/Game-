// ===================== MESMO MUNDO (29/12/2026): hora, estação, tempo, vento, maré e ondas iguais na sala; navio do amigo com tripulação; navio inimigo visto por todos ============
// Quem está há mais tempo na sala manda no relógio (chefeJ). Se sair, o próximo assume sozinho.
// ---------- relógio e tempo
function chefeJ(){let b=null,m=JJ.t0,i=JJ.id;for(const p of JPS.values())if(p.d>0&&(p.d<m||p.d===m&&p.id<i)){m=p.d;i=p.id;b=p}return b}
const segueJ=()=>JJ.on&&JPS.size>0&&!!chefeJ();
function mandaW(x){if(!JPS.size||segueJ()||!rodando||CRI)return;mandaJJ({k:'w',h:+S.h.toFixed(4),d:S.dia+DDJ,W:[S.cli?.k||'sol',+(S.cli?.h||1).toFixed(3)],u:+S.chuva.toFixed(3),T:+aguaU.t.value.toFixed(2),...(x?{x:f2J(x[0]),z:f2J(x[1])}:{})})}
function mundoW(p,o){if(chefeJ()!==p||!rodando||CRI||TRO)return;const h=nuJ(o.h),d=Math.round(nuJ(o.d,1e6));if(h<0||h>=24)return;
 let q=h-S.h;q-=24*Math.round(q/24);if(abs(q)>.05){if(JJ.hora&&q>0){for(let r=q;r>0;r-=.25)passa(min(r,.25),true)}else{S.h+=q;if(S.h<0)S.h+=24;if(S.h>=24)S.h-=24}}JJ.hora=1;DDJ=d-S.dia+(abs(h-S.h)>12?(h>S.h?-1:1):0);
 const k=Array.isArray(o.W)&&Object.hasOwn(TEMPO,o.W[0])?o.W[0]:null;if(k){S.cli={k,h:cl(nuJ(o.W[1]),.05,20)};S.chuva=MOLHA[k]?cl(nuJ(o.u),0,20):0}
 const T=nuJ(o.T,1e7)+.12,e=T-aguaU.t.value;aguaU.t.value+=abs(e)>1.2?e:e*.25;if(Number.isFinite(o.x)&&Number.isFinite(o.z)&&!DEN)raioC(nuJ(o.x),nuJ(o.z))}
if(JJON)setInterval(()=>{if(JJ.on)mandaW();else if(DDJ)DDJ=0},1500);
// ---------- meu navio para os outros; estado dele para quem está a bordo
const meuN=()=>!CAJ&&S.fr&&S.fr.at>=0&&S.fr.l[S.fr.at]?.st==='mar'?S.fr.l[S.fr.at]:null,CAMN=['c','v','a','bp','bi'];
const tripN=()=>[...JPS.values()].some(p=>p.e?.c&&p.e.c[0]===JJ.id);
function mandaQ(){const A=meuN();if(!A||!JPS.size)return;mandaJJ({k:'q',A:{c:f2J(A.c),v:f2J(A.v),a:f2J(A.a),bp:A.bp|0,bi:A.bi|0,vt:A.vt,m:A.m.map(f2J),n:A.n,mu:A.mu,an:A.an?1:0,bn:minBn(),bh:A.bh||0,tr:S.bordo&&A.tr||'',fv:(A.fv||[]).slice(-12).map(f=>f.slice(0,4).map(v=>typeof v==='number'?f2J(v):0)),fu:(A.fu||[]).slice(-14).map(f=>f.slice(0,6).map(v=>typeof v==='number'?f2J(v):v))}})}
let qJt=0;if(JJON)setInterval(()=>{if(JJ.on&&(tripN()||++qJt%5===0))mandaQ();if(CAJ)deltaCJ()},700);
function recebeQ(p,o){o=o.A;if(!o||typeof o!=='object')return;const A={};for(const k of CAMN)A[k]=cl(nuJ(o[k]),0,k[0]==='b'?999:100);A.vt=cl(nuJ(o.vt)|0,0,VTIPO.length-1);A.n=cl(nuJ(o.n)|0,0,20);A.mu=o.mu==='i'?'i':'p';A.m=Array.isArray(o.m)?o.m.slice(0,3).map(v=>cl(nuJ(v),0,100)):[];A.fu=Array.isArray(o.fu)?o.fu.slice(0,14).filter(f=>Array.isArray(f)&&f.length>=4&&f.every(v=>Number.isFinite(v)||v===undefined)):[];A.fv=Array.isArray(o.fv)?o.fv.slice(0,12).filter(f=>Array.isArray(f)&&f.length===4&&f.every(Number.isFinite)):[];A.an=o.an?1:0;A.bn=limpaBn(o.bn);A.bh=cl(nuJ(o.bh)|0,0,3);A.tr=typeof o.tr==='string'&&/^[bmcvVrps]{0,4}$/.test(o.tr)?o.tr:'';p.A=A;if(CAJ&&CAJ.p===p){deltaCJ();if(performance.now()>(CAJ.esp||0))poeA(A)}}
function poeA(A){const M=CLS[CAJ.A.k].mast,q=CAJ.A,mu=q.mu;Object.assign(q,A,{m:Array.from({length:M},(_,i)=>A.m[i]??100),mu:q.bp===undefined?A.mu:mu});q.b0={m:[...q.m]};for(const k of CAMN)q.b0[k]=q[k]}
// o que a tripulação conserta, esgota ou atira volta para o dono do navio
function deltaCJ(){const A=CAJ.A,b=A.b0;if(!b)return;const o={};let s=0;for(const k of CAMN)if(abs(A[k]-b[k])>.01){o[k]=f2J(A[k]-b[k]);b[k]=A[k];s=1}A.m.forEach((v,i)=>{if(abs(v-b.m[i])>.01){(o.m||={})[i]=f2J(v-b.m[i]);b.m[i]=v;s=1}});if(s){CAJ.esp=performance.now()+1500;certo(CAJ.p,{k:'b',o})}}
function aplicaB(p,o){const A=meuN();if(!A||!amigoJ(p)||!p.e?.c||p.e.c[0]!==JJ.id||!o||typeof o!=='object')return;for(const k of CAMN)if(Number.isFinite(o[k]))A[k]=cl(A[k]+(k[0]==='b'?cl(o[k],-30,0):cl(o[k],-40,60)),0,k[0]==='b'?999:100);if(o.m)A.m.forEach((v,i)=>{if(Number.isFinite(o.m[i]))A.m[i]=cl(v+cl(o.m[i],0,100),0,100)});hN_=''}
// ---------- entrar no navio do amigo
const navJ=p=>p.e?.n||null;
function pertoNJ(p,f=4.5){const n=navJ(p);if(!n)return false;const c=CLS[n[0]],[a,b]=[S.eu.x-n[1],S.eu.z-n[2]],co=cos(n[3]),s=sin(n[3]),x=a*co-b*s,z=a*s+b*co;return abs(x)<c.ox+(c.oz>5?6:0)+f&&abs(z)<c.oz+f+2}
function sobeCJ(p){const n=navJ(p);if(CAJ||S.bordo||S.mont||SL||DEN||TRO||!n||!amigoJ(p))return;cxJJ.hidden=true;guarda();som(180,.12,'triangle',.12,90);breu(()=>{const m=navJ(p);if(!m||CAJ||S.bordo)return;const c=CLS[m[0]];CAJ={p,k:m[0],nav0:{...S.nav},eu0:{x:S.eu.x,z:S.eu.z},A:{k:m[0],c:100,v:100,vt:1,m:Array(c.mast).fill(100),a:0,p:{},b:{},n:c.oz>5?6:0,mu:'p',sg:0,st:'mar',fu:[],fv:[]}};if(p.A)poeA(p.A);else Object.assign(CAJ.A,{bp:0,bi:0,b0:null});Object.assign(S.nav,{x:m[1],z:m[2],r:m[3]});NAU.v=NAU.w=0;rt.length=0;if(nadando){nadando=false;ndQ=0;document.body.classList.remove('nada')}vesteN(m[0]);S.bordo={x:c.senta?0:C.sobe[0],z:c.senta?1.05:C.sobe[1],r:0,l:0};vel=0;camOk=false;CAM.d=C.cam2;CAM.yaw=S.nav.r;modoB();aviso('Você está no navio de '+p.nome+'.',3.5)})}
function saiCJ(){const c=CAJ;CAJ=null;Object.assign(S.nav,c.nav0);NAU.v=NAU.w=0;NAU.F&&(NAU.F.ok=0);rt.length=0;hN_='';if(S.bordo){S.bordo=null;modoB()}salvar()}
function caiCJ(t){if(TRO)return;const ok=pula();if(!ok){S.bordo=null;modoB();naPraia()}aviso(t,4)}
// posição do navio em que estou de passageiro: vem do dono
function guiaCJ(){const p=CAJ.p,N=S.nav,n=p.nI||navJ(p);if(!n)return;Object.assign(N,{x:n[1],z:n[2],r:n[3]});NAU.w=wr(n[3]-(CAJ.r0??n[3]))*30;CAJ.r0=n[3];NAU.v=n[4];NAU.lat=0;NAU.av=9;NAU.ve=!C.remos&&n[4]>.3}
function tripJ(A){if(!CAJ||!S.bordo)return A;return A.filter(a=>/^(Disparar canhão|Subir no mastro|Balançar|Descer|Pular|Conversar|Largar a|Soltar|Beber|Puxar)/.test(a.t))}
const salvaCJ=()=>({...S,nav:CAJ.nav0,bordo:null,eu:{...S.eu,...CAJ.eu0}});
function acoesNJ(ad){if(CAJ||S.mont||!JPS.size)return;for(const p of JPS.values())if(amigoJ(p)&&pertoNJ(p)&&abs(navJ(p)[4])<3)ad(S.eu.x,S.eu.z,5,'Subir no navio de '+p.nome,.4,()=>sobeCJ(p),true,undefined,p.e.b?-2.4:-1.1)}
const nadoNJ=()=>{const A=[];if(!CAJ)for(const p of JPS.values())if(amigoJ(p)&&pertoNJ(p,2.5)&&abs(navJ(p)[4])<3)A.push({d:.6,t:'Subir no navio de '+p.nome,s:.5,pode:true,f:()=>sobeCJ(p)});return A};
// a cada quadro
function mesmoT(){if(CAJ){const p=CAJ.p,n=navJ(p);if(!S.bordo)saiCJ();else if(JPS.get(p.id)!==p)caiCJ('O navio de '+p.nome+' sumiu. Ele saiu do jogo.');else if(!n||n[0]!==CAJ.k)caiCJ('O navio de '+p.nome+' não está mais aqui.')}
 const A=nauA();if(!A)return;let v=true;if(!CAJ&&!S.bordo)for(const p of JPS.values()){const n=navJ(p);if(n&&p.e.b&&hypot(n[1]-S.nav.x,n[2]-S.nav.z)<C.oz+CLS[n[0]].oz*.6)v=false}if(nv.visible!==v)nv.visible=v}
// dois navios no mesmo lugar do cais: aparece o de quem está a bordo
const escNJ=(p,n)=>!p.e.b&&![...JPS.values()].some(q=>q.e?.c&&q.e.c[0]===p.id)&&!CAJ&&S.fr.at>=0&&hypot(n[1]-S.nav.x,n[2]-S.nav.z)<C.oz+CLS[n[0]].oz*.6;
// ---------- navio inimigo de um amigo: aparece para todos e a bala de qualquer um vale
function espelhaI(dt){let s=null;if(CAJ)s=CAJ.p;else if(JIN||!INI.st){let m=250;for(const p of JPS.values())if(p.e?.I){const d=hypot(p.e.I[1]-S.eu.x,p.e.I[2]-S.eu.z);if(d<m){m=d;s=p}}}
 const q=s?.e?.I;if(!q){if(JIN){JIN=null;someI()}return!!CAJ}
 const I=INI;if(JIN!==s||I.k!==q[0]||!I.F){JIN=s;Object.assign(I,{k:q[0],x:q[1],z:q[2],r:q[3],F:{},fu:[],fv:[],w:0,ag:0,eu:0,dec:0,ep:0,rc:9,carga:{}});for(const k in CLE)CLE[k].g.visible=k===q[0];for(const m of CLE[q[0]].VELA)m.visible=true;poeBand(bandE,CLE[q[0]])}
 const c=CLE[I.k],k=min(1,dt*7),lg=hypot(q[1]-I.x,q[2]-I.z)>30;I.x+=(q[1]-I.x)*(lg?1:k);I.z+=(q[2]-I.z)*(lg?1:k);I.r=wr(I.r+wr(q[3]-I.r)*(lg?1:k));I.v=q[4];I.c=q[5];I.vl=q[6];I.m=Array.from({length:c.mast},(_,i)=>q[9]?.[i]??100);I.st=q[7]?'caca':'longe';if(CAJ&&S.bordo){if(q[10]&&!avT_){avT_=.01;sfx('aviso');navigator.vibrate&&navigator.vibrate(40)}else if(!q[10]&&avT_)avT_=0}I.t=0;const D=hypot(I.x-S.eu.x,I.z-S.eu.z);nE.visible=D<260;flutua(I.F,c,I.x,I.z,I.r,.4,0,{q:-sin(VTO.a-I.r)*VTO.f*(c.oz>5?.08:.12),p:-I.v*.0015},dt);nE.position.set(I.x,AG+I.F.y-(q[8]||0),I.z);nE.rotation.set(I.F.p,I.r,I.F.q);nE.updateMatrixWorld(true);if(D<260)aparencia(c,I,nE,I.F,dt,I.c,I.vl,I.m,0,D<90,1);c.VELA.forEach(m=>m.scale.set(1,lerp(.62,1,I.vl/100),q[7]?.9:.35));if(c.buja)c.buja.visible=(I.m[1]??0)>0;bandE.visible=!q[7];return true}
const danoIJ=(t,onde,i,X,Y,Z,b)=>{certo(JIN,{k:'E',o:onde,n:i,t:t.tp,x:f2J(X),y:f2J(Y),z:f2J(Z),b:b?1:0});flut(t.tp==='p'?'balap':'balai','acertou')};
function levaIJ(o){if(INI.st!=='caca'||JIN||!['casco','vela','mastro'].includes(o.o))return;const i=cl(nuJ(o.n)|0,0,INI.m.length-1);danoB({tp:o.t==='i'?'i':'p',de:0},INI,o.o,i,nuJ(o.x),nuJ(o.y),nuJ(o.z),!!o.b)}
const meuI=()=>!JIN&&!CAJ&&INI.st&&nE.visible?[INI.k,f2J(INI.x),f2J(INI.z),f2J(INI.r),f2J(INI.v),f2J(INI.c),f2J(INI.vl),INI.st==='caca'?1:0,f2J(AG+(INI.F?.y||0)-nE.position.y),INI.m.map(f2J),avT_>0?1:0]:null;
// recado de quem está a bordo do meu navio: tapou um furo, mexeu na âncora, gritou Segura!
function tripR(p,o){const A=meuN();if(!A||!amigoJ(p)||p.e?.c?.[0]!==JJ.id)return;if(o.k==='f'){const f=(A.fu||[]).find(f=>!f[4]&&f[0]===o.l&&abs(f[1]-o.y)<.03&&abs(f[2]-o.z)<.03);if(f)f[4]=1}else if(o.k==='h')poeAn(A,o.v?1:0);else if(sgT<=0&&S.bordo){aviso(p.nome+' mandou segurar!',1.6);firme()}}
// ---------- desenha uma vez, atrás da tela da sala, o que só apareceria no meio do jogo: evita a travada
let aqJ=0;function aqueceJ(){if(aqJ||!rodando||window.__para)return;aqJ=1;const G=new THREE.Group(),p={};try{for(const k of ['nau','bote'])navioJ(p,k);for(const k in p.cs)p.cs[k].g.visible=true;const c=cavaloJ();scene.remove(c.g);G.add(p.nv,c.g)}catch(e){}scene.add(G);G.scale.setScalar(.002);const d=new V3();cam.getWorldDirection(d);G.position.copy(cam.position).addScaledVector(d,1.5);let n=0;const f=()=>{if(++n<4)requestAnimationFrame(f);else scene.remove(G)};requestAnimationFrame(f)}
