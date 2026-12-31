// ===================== MEXE: pular, esquivar, defender, subir escada e mastro, balançar na corda, subir em beirada, cair vencido =====================
// PU = o que o corpo está fazendo fora do andar comum. ya = altura já decidida (senão vale a do chão); y = soma em cima do chão
var PU=null,CHAO_=null,CXA=false;const ESC=[],CORDAS=[];
const paradoP=()=>{vel=0;vou=null;segura=auto=false},yChao=(x,z)=>S.bordo?null:chaoP(x,z,PEITO);
// ---- escadas: x,z = pé da escada; r = para onde se olha subindo; y0,y1 = alturas; topo = meio e meia largura do piso de cima
{const [x,z]=TOR,r=.5,L=(a,b)=>[x+cos(r)*a+sin(r)*b,z-sin(r)*a+cos(r)*b],y=alt(x,z),P=[];for(const a of [-.62,.02])P.push([box(.08,5,.08),0x7d4522,[a,2.5,1.24]]);for(let i=0;i<13;i++)P.push([box(.62,.07,.09),0xb97a42,[-.3,.32+i*.36,1.24]]);const m=peca(P);m.position.set(x,y,z);m.rotation.y=r;const p=L(-.3,1.62);ESC.push({n:'torre',x:p[0],z:p[1],r:wr(r+PI),y0:y,y1:y+4.07,cx:x,cz:z,cr:r,w:.72,p:.72})}
const escPerto=()=>{const P=S.eu;return ESC.find(e=>hypot(e.x-P.x,e.z-P.z)<1.7)};
// ---- cordas de balançar: poste com braço, na ponta do cais e na beira do rio
function fincaCorda(x,z,r,y){const g=new THREE.Group(),P=[[box(.24,5.6,.24),PAU2,[0,2.8,-.9]],[box(.18,.18,2.5),PAU,[0,5.4,.2]],[box(.13,1.5,.13),PAU2,[0,4.85,-.4],[.78,0,0]],[cil(.3,.36,.3,7),PAU2,[0,.12,-.9]],[cil(.13,.13,.14,8),0xd8b06c,[0,5.3,1.3]]];peca(P,g);const c=cordaM();c.position.set(0,5.28,1.3);g.add(c);g.position.set(x,y,z);g.rotation.y=r;scene.add(g);CORDAS.push({c,g,L:3.7,x:x+sin(r)*1.3,z:z+cos(r)*1.3,y:y+5.28,r});OBS.push({x:x-sin(r)*.9,z:z-cos(r)*.9,r:.25})}
function cordaM(L=3.9){const c=new THREE.Group();c.rotation.order='YXZ';peca([[cil(.035,.035,L,5),0xc9a469,[0,-L/2,0]],[esf(.09),0xb08a50,[0,-L+.35,0]],[esf(.12),0xb08a50,[0,-L+.02,0]],[con(.09,.3,5),0xd8bb86,[0,-L-.12,0]]],c);return c}
fincaCorda(18.6,264,PI/2,CAIS.y);
{const z=BPT[1]+13,X=rioX(z);let a=null;for(const s of [1,-1]){for(let d=3;d<26&&!a;d+=.4)if(alt(X+s*d,z)>AG+.5)a=[X+s*(d+.2),s];if(a)break}if(a)fincaCorda(a[0],z,a[1]>0?-PI/2:PI/2,alt(a[0],z)-.05)}
// no navio: cordas presas na verga, uma de cada lado, e a gávea no mastro grande
for(const k of ['caravela','medio','nau','explora','combate','corvo','carrasco']){const c=CLS[k];if(!c.MT||!c.MT[0])continue;const G=c.MT[0],H=G.h-G.yb,yn=H*.62,r=.16;const n=new THREE.Group();G.add(n);const P=[[cil(.72,.55,.12,8),0x8a5a2e,[0,yn,0]]];for(let i=0;i<8;i++){const a=i*PI/4;P.push([box(.07,.75,.07),0x7d4522,[sin(a)*.68,yn+.4,cos(a)*.68]],[box(.56,.08,.06),0xa8713c,[sin(a+PI/8)*.64,yn+.76,cos(a+PI/8)*.64],[0,a+PI/8,0]])}for(let y=.9;y<yn-.3;y+=.42)P.push([box(.5,.06,.07),0xb97a42,[0,y,-.3]]);peca(P,n);{const Q=[],y0=c.hN(0,G.z-.62);for(let y=y0+.45;y<G.yb+.75;y+=.42)Q.push([box(.56,.06,.09),0xb97a42,[0,y,G.z-.42]]);peca(Q,c.g)}c.gav={y:G.yb+yn+.07,z:G.z};
 // a corda de balançar é filha do mastro: ele cai, ela vai junto. Pende dos cabos da mastreação e a ponta fica na mão de quem está no convés
 // ga = quanto a pessoa sobe pela corda ao agarrar, para os pés passarem por cima da borda; L e o ritmo saem da altura
 const zc=G.z+2.1,xc=c.ox-.55,dc=c.hN(xc,zc),bo=max(dc+.9,bdN(c,zc)[2]),py=bo+5.6,L=py-bo-2.08,cb=py-L-dc-1.15,yt=G.children[0]?Math.min(H*.86,py-G.yb+5.5):H;
 const fio=(a,b)=>caboNv(G,a,b);
 c.crd=[1,-1].map(s=>{const o=cordaM(L+cb);o.position.set(s*xc,py-G.yb,2.1);G.add(o);fio([s*xc,py-G.yb,2.1],[0,yt,.12]);fio([s*xc,py-G.yb,2.1],[s*xc*1.35,H*.6,.3]);peca([[esf(.13),0x5a3a22,[s*xc,py-G.yb+.04,2.1]]],G);return{c:o,L,ga:bo+.12-dc,k:(L+.3)/(L+cb),s,lx:s*xc,ly:py,lz:zc}})}
const v4A=new V3(),cordaPt=q=>q.s?nv.localToWorld(v4A.set(q.lx,q.ly,q.lz)).clone():v4A.set(q.x,q.y,q.z).clone();
// ---------- ações de cada lugar
function acoesPU(A){const P=S.eu;if(PU){if(PU.k==='alto')return[{d:0,t:PU.m?'Descer do mastro':'Descer a escada',s:.1,pode:true,f:desceE}];return[]}if(S.mont||nadando||SL||DEN)return A;
 if(S.bordo){const B=S.bordo;if(!B.l&&C.gav){if(!(nauA()?.m?.[0]<=0)&&hypot(B.x,B.z-C.gav.z)<1.75)A.push({d:.3,t:'Subir no mastro',s:.15,pode:true,f:()=>sobeE(null)});for(const q of C.crd||[])if(!(nauA()?.m?.[0]<=0)&&hypot(B.x-q.lx,B.z-q.lz)<1.3&&NAU.v<4)A.push({d:.1,t:'Balançar na corda',s:.15,pode:true,f:()=>pegaCorda(q)})}return A.sort((a,b)=>a.d-b.d)}
 const ec=deck(P.x,P.z)!=null&&!MI.on?escCais(1.5):null;if(ec)A.push({d:.6,t:'Descer a escada para a água',s:.25,pode:true,f:()=>desceC(ec)});const e=escPerto();if(e&&!BN.some(n=>n.fixo&&!n.morto&&hypot(n.x-e.cx,n.z-e.cz)<3))A.push({d:-.6,t:'Subir a escada',s:.15,pode:true,f:()=>sobeE(e)});for(const q of CORDAS)if(hypot(P.x-q.x+sin(q.r)*.9,P.z-q.z+cos(q.r)*.9)<1.7)A.push({d:-.5,t:'Balançar na corda',s:.15,pode:true,f:()=>pegaCorda(q)});return A.sort((a,b)=>a.d-b.d)}
function sobeE(e){if(MI.on)guarda();paradoP();if(e){Object.assign(S.eu,{x:e.x,z:e.z,r:e.r});PU={k:'escada',e,d:1,ya:e.y0,t:0}}else{const g=C.gav;Object.assign(S.bordo,{x:0,z:g.z-.62,r:0});PU={k:'escada',m:1,d:1,ya:hN(0,g.z-.62),y0:hN(0,g.z-.62),y1:g.y,t:0}}SOM.madeira()}
function desceE(){const u=PU;if(MI.on)guarda();paradoP();if(u.m){Object.assign(S.bordo,{x:0,z:C.gav.z-.62,r:0});PU={...u,k:'escada',d:-1,ya:u.y1,t:0}}else{const e=u.e;Object.assign(S.eu,{x:e.x,z:e.z,r:e.r});PU={k:'escada',e,d:-1,ya:e.y1,t:0}}}
function pegaCorda(q){if(MI.on)guarda();paradoP();PU={k:'corda',q,t:0,a:0};sfx('corda')}
// ---------- botão: pula; armado e andando, esquiva; armado e parado, defende
function podePu(){return rodando&&!painel&&!constr&&!TRO&&!DEN&&!S.mont&&!nadando&&!SBI&&!(S.bordo&&S.bordo.l)}
function botaoP(){if(PU&&PU.k==='corda'){PU.solta=1;return}if(CHAO_){CHAO_=null;return}if(!podePu()||RO.on)return;if(PU&&PU.k==='cima')return pulaCima();if(PU&&PU.k!=='alto')return;
 const ix=J.x||((K.KeyD||K.ArrowRight?1:0)-(K.KeyA||K.ArrowLeft?1:0)),iy=J.y||((K.KeyW||K.ArrowUp?1:0)-(K.KeyS||K.ArrowDown?1:0)),l=hypot(ix,iy);
 if(PU){if(PU.m){const u=PU,b=lugarP();if(!b)return;paradoP();const y=eu.position.y;pula();const dx=b[0]-S.nav.x,dz=b[1]-S.nav.z,D=hypot(dx,dz)||1;nadando=false;ndQ=0;const p=nvM(0,u.m?C.gav.z:0);S.eu.x=p[0];S.eu.z=p[1];PU={k:'queda',ya:y,vy:3.2,vx:dx/D*(C.ox+3.4)/1.7,vz:dz/D*(C.ox+3.4)/1.7,t:0};return}
  PU={k:'queda',ya:eu.position.y,vy:3.6,vx:sin(S.eu.r)*2.6,vz:cos(S.eu.r)*2.6,t:0};return}
 if(MI.on&&!MI.L){if(l<.3&&Arm().br){PU={k:'defende',t:0,d:.95};sfx('saca');return}
  const fx=sin(CAM.yaw),fz=cos(CAM.yaw),y=l<.3?-1:iy,x=l<.3?0:ix,id=abs(x)>abs(y)*1.15?x>0?'dodge-right':'dodge-left':y<0?'dodge-back':'roll',L=hypot(x,y)||1;S.ene=max(2,S.ene-.6);PU={k:'esquiva',id,t:0,d:id==='roll'?.86:.52,vx:(fx*y-fz*x)/L*(id==='roll'?4.6:5),vz:(fz*y+fx*x)/L*(id==='roll'?4.6:5)};MI.gs=0;sfxJ('rola');return}
 if(MI.L)return;if(!S.bordo&&tentaSubir())return;PU={k:'pulo',t:0,y:0,d:.62};S.ene=max(2,S.ene-.25);sfx('pulo')}
const protegeP=()=>!PU?1:PU.k==='esquiva'&&PU.t<PU.d*.8?0:PU.k==='defende'&&PU.t<PU.d?.2:1;
// ---------- a cada quadro. Devolve true quando o andar comum não deve rodar
function mexeP(dt){caiMast();const u=PU,P=S.eu;if(!u)return false;u.t+=dt;if(S.mont||painel==='x'){PU=null;return false}
 if(u.k==='pulo'){const p=cl(u.t/u.d);u.y=u.t<.07?0:3.4*(p*(1-p));if(dt>0&&beiraM(u,dt))return true;if(u.t>=u.d){if(!S.bordo&&chE(P.x,P.z)<P.y0-.5&&funda(P.x,P.z)<.3)som(110,.14,'square',.08,60);PU=null;sfx('pouso')}return false}
 if(u.k==='esquiva'){const f=1-cl(u.t/u.d)**2;if(S.bordo){const B=S.bordo,r=S.nav.r,lx=u.vx*cos(r)-u.vz*sin(r),lz=u.vx*sin(r)+u.vz*cos(r);const k=hN(B.x+lx*f*dt,B.z+lz*f*dt);if(k!=null&&abs(B.x+lx*f*dt)<C.ox-.6){B.x+=lx*f*dt;B.z+=lz*f*dt}}else{P.x+=u.vx*f*dt;P.z+=u.vz*f*dt;bate(P,.35)}vel=0;mvx=mvz=0;if(u.t>=u.d+.1)PU=null;return true}
 if(u.k==='defende'){vel=0;mvx=mvz=0;P.r=wr(CAM.yaw);if(u.t>u.d)PU=null;return true}
 if(u.k==='escada'){vel=0;const y0=u.m?u.y0:u.e.y0,y1=u.m?u.y1:u.e.y1;u.ya+=u.d*dt*1.25;if(floor(u.t*2.1)!==u.n){u.n=floor(u.t*2.1);sfx('escada')}
  if(u.d>0&&u.ya>=y1){if(u.e&&u.e.fim){PU=null;u.e.fim()}else if(u.m){S.bordo.x=0;S.bordo.z=C.gav.z+.36;PU={...u,k:'alto',ya:y1};if(!S.fez.gav){S.fez.gav=1;aviso('Da gávea se vê longe. O botão de pular leva direto para o mar.',5)}CAM.d=max(CAM.d,13);olheiro()}else{P.x=u.e.cx;P.z=u.e.cz;PU={k:'alto',e:u.e,ya:y1}}}
  if(u.d<0&&u.ya<=y0)PU=null;return true}
 if(u.k==='alto'){if(u.m){vel=0;const B=S.bordo;if(!B){PU=null;return false}B.r=wr(CAM.yaw-S.nav.r);return true}return false}
 if(u.k==='corda'){vel=0;const q=u.q,w=q.s?2*Math.sqrt(3.4/q.L):2.0,A=.82;if(q.s&&nauA()?.m?.[0]<=0)u.solta=1;u.a=u.t<.7?-A*sm(0,.7,u.t):-A*cos((u.t-.7)*w)*(1+min(.12,u.t*.02));const va=u.t<.7?0:A*w*sin((u.t-.7)*w)*q.L,ok=u.t>.9&&va>3&&u.a>.28;
  if(ok&&(u.solta||u.t>4.2)||q.s&&nauA()?.m?.[0]<=0){const p=cordaPt(q),r=cordaR(q),y=p.y-cos(u.a)*q.L-1.9*cos(u.a),h=sin(u.a)*q.L;if(q.s){S.bordo=null;modoB();perdeCh();camOk=true;TP.k=null}P.x=p.x+sin(r)*h;P.z=p.z+cos(r)*h;P.r=r;PU={k:'queda',ya:y,vx:sin(r)*va*cos(u.a)*.85,vz:cos(r)*va*cos(u.a)*.85,vy:va*sin(u.a)+1.6,t:0,co:1};q.sv=1;sfx('solta')}
  return true}
 if(u.k==='queda'){u.vy-=10.5*dt;u.ya+=u.vy*dt;P.x=cl(P.x+u.vx*dt,-190,190);P.z=cl(P.z+u.vz*dt,-168,432);P.r=wr(P.r);bate(P,.35);if(pousaX(u,dt))return true;if(quedaM(u,dt))return true;const cy=chE(P.x,P.z),ag=fundaE(P.x,P.z)>PEITO&&deck(P.x,P.z)==null&&!naPt(P.x,P.z);if(u.vy<0&&u.ya<=(ag?supA(P.x,P.z)-.9:cy)){PU=null;vel=0;if(ag){esguicho(P.x,P.z,18,1.4);nadando=true;ndQ=.6;document.body.classList.add('nada');perdeCh();ndY=null}else{som(110,.16,'square',.1,55);for(let i=0;i<6;i++)pof(P.x+(random()-.5),cy+.1,P.z+(random()-.5),(random()-.5)*1.5,.7,(random()-.5)*1.5,.6,.18,0xd6b083);bate(P,.35);if(u.vy<-11){S.vida=max(5,S.vida-(-u.vy-11)*5);gesto('hit-knockback',1.1)}else gesto('jump-2',1.3,.62,1)}salvar()}return true}
 if(u.k==='mergulho')return mergulhaT(u,dt);
 if(u.k==='sobe'){vel=0;if(u.t>=u.d){PU=null;u.f()}return true}
 if(u.k==='cai'){vel=0;return true}
 return mexeX(u,dt)}
const cordaR=q=>q.s?S.nav.r+q.s*PI/2:q.r;
// põe o corpo na altura certa depois que a pose comum foi escolhida
function puloY(){const u=PU,P=S.eu;P.y0=eu.position.y;if(!u)return;
 if(u.k==='pulo'){if(u.g0!==undefined&&!S.bordo&&eu.position.y<u.g0-1&&hypot(P.x-u.px,P.z-u.pz)<1.2)eu.position.y=u.g0;eu.position.y+=u.y}
 else if(u.k==='escada'||u.k==='alto'){if(S.bordo){const B=S.bordo;nv.localToWorld(eu.position.set(B.x,u.ya,B.z))}else{if(u.k==='alto'){const e=u.e,a=P.x-e.cx,b=P.z-e.cz,c=cos(e.cr),s=sin(e.cr),X=cl(a*c-b*s,-e.w,e.w),Z=cl(a*s+b*c,-e.p,e.p);P.x=e.cx+c*X+s*Z;P.z=e.cz-s*X+c*Z}eu.position.set(P.x,u.ya,P.z);eu.rotation.set(0,P.r,0)}}
 else if(u.k==='corda'){const q=u.q,p=cordaPt(q),r=cordaR(q),e=eu.scale.y;eu.rotation.set(-u.a,r,0,'YXZ');iA.set(0,1.88*e,.13).applyQuaternion(iQ.setFromEuler(eu.rotation));eu.position.set(p.x+sin(r)*sin(u.a)*q.L,p.y-cos(u.a)*q.L-(q.ga||0)*(1-sm(0,.45,u.t)),p.z+cos(r)*sin(u.a)*q.L).sub(iA);if(!q.s){P.x=eu.position.x;P.z=eu.position.z;P.r=r}}
 else if(u.k==='queda'||u.k==='mergulho'){eu.position.set(P.x,u.ya,P.z);eu.rotation.set(0,P.r,0)}
 else if(u.k==='sobe'){eu.position.set(u.x,u.ya,u.z);eu.rotation.set(0,u.r,0)}else puloX(u)}
// o mastro caiu com gente nele: a pessoa cai no mar
function caiMast(){if(PU&&PU.m&&S.bordo&&nauA()?.m?.[0]<=0){PU.k='alto';botaoP();if(PU&&PU.m){const y=eu.position.y,s=random()<.5?-1:1,p=nvM(0,C.gav.z);pula();nadando=false;ndQ=0;S.bordo=null;S.eu.x=p[0];S.eu.z=p[1];const w=S.nav.r+s*PI/2;PU={k:'queda',ya:y,vy:2,vx:sin(w)*(C.ox+3.4)/1.7,vz:cos(w)*(C.ox+3.4)/1.7,t:0}}}}
function cordasT(){const t=performance.now()/1000;for(const q of CORDAS){const s=PU&&PU.k==='corda'&&PU.q===q;q.c.rotation.set(s?-PU.a:sin(t*1.1+q.x)*.05,0,0)}if(nv.visible&&C.crd)for(const q of C.crd){const s=PU&&PU.k==='corda'&&PU.q===q;q.c.rotation.set(s?-PU.a:sin(t*1.1+q.s)*.05,q.s*PI/2,0);q.c.scale.y=s?q.k:1}if(BAQ){BAQ.t-=0}}
// ---------- qual movimento gravado combina
function quemPU(a,dt){const u=PU,M=id=>MOVI[id].d;
 if(u.k==='pulo')return{id:'jump-2',t:M('jump-2')*lerp(.06,.6,cl(u.t/u.d)),solto:1,k:14,dy:-.16*sin(cl(u.t/u.d)*PI)};
 if(u.k==='esquiva')return{id:u.id,t:M(u.id)*lerp(u.id==='roll'?.04:.06,u.id==='roll'?.66:.62,cl(u.t/u.d)),k:16,fim:Arm().br?poeBranca:poeArma};
 if(u.k==='defende')return{id:'sword-block',t:M('sword-block')*lerp(.15,.75,cl(u.t/u.d)),k:14,fim:poeBranca};
 if(u.k==='salta')return{id:'jump-2',t:M('jump-2')*lerp(.06,.6,cl(u.t/u.d)),solto:1,k:14};if(u.k==='escN')return{id:'climb-ladder',t:((u.y+3)/1.5%1)*M('climb-ladder'),solto:1,k:7};
 if(u.k==='escada'){const id=u.m?'climb-pipe':'climb-ladder',L=u.m?1.05:1.5;return{id,t:(u.ya/L%1+1)%1*M(id),solto:1,k:7}}
 if(u.k==='corda')return{id:'rope-swing',t:u.t*1.0,solto:1,k:8};
 if(u.k==='mergulho'||u.k==='queda'&&u.mc)return poseM(u);
 if(u.k==='queda')return{id:'jump-2',t:M('jump-2')*.3,solto:1,k:7};
 if(u.k==='sobe')return{id:'climbup-1m-rm',t:M('climbup-1m-rm')*cl(u.t/u.d),solto:1,k:14};
 if(u.k==='cai')return{id:'death-a',t:min(4.5,u.t*2.4),k:10};return null}
// subir em beirada: encosta no lugar, sobe um metro e segue
function sobeEm(x,z,r,yT,f,d=.75){paradoP();if(!movOk)return f();PU={k:'sobe',t:0,d,x,z,r,ya:yT-.95*eu.scale.y,f};S.eu.r=r;SOM.madeira()}
// ---------- cair vencido: aparece o tombo antes de tudo escurecer
function tomba(f){if(!movOk||S.mont||S.bordo||nadando||DEN||PU&&PU.k==='cai'||window.__para)return f();if(MI.on)guarda();paradoP();PU={k:'cai',t:0};setTimeout(()=>{PU=null;f()},1300)}
function olheiro(){const o=NFG&&NFG.on?NFG:null;if(o&&hypot(o.x-S.nav.x,o.z-S.nav.z)<190){const a=wr(atan2(o.x-S.nav.x,o.z-S.nav.z)-S.nav.r);aviso('Alguém na água, '+(abs(a)<.6?'logo à frente':abs(a)>2.5?'lá atrás':a>0?'à esquerda':'à direita')+' do navio!',4.5)}}
// botão na tela
const btP=document.createElement('button');btP.id='pulo';btP.className='hud r';btP.innerHTML='<span style="display:contents"></span><kbd>Espaço</kbd>';btP.addEventListener('pointerdown',e=>{e.preventDefault();botaoP()});$('tela').appendChild(btP);let btH='';
Object.assign(IC,{pular:'M256 40a44 44 0 1 1 0 88 44 44 0 0 1 0-88zM150 96l26-22 58 74h44l58-74 26 22-56 92v66l66 58-34 92-34-12 18-60-66-36-66 36 18 60-34 12-34-92 66-58v-66zM120 430h272v34H120z',esquivar:'M330 60a42 42 0 1 1 0 84 42 42 0 0 1 0-84zM210 150l100 14 34 84-30 14-24-54-34-4-20 84 76 60-24 96-36-8 14-70-88-58-40 78-34-16 60-126 18-62-40 30-30-26zM40 120h110v28H40zM20 190h96v28H20zM40 260h70v28H40z',defender:'M256 40c60 34 120 46 176 48 4 170-40 300-176 384C120 388 76 258 80 88c56-2 116-14 176-48zM256 92v322c90-66 124-160 126-282-44-6-88-18-126-40z'});
function hudP(){lunT();const on=podePu()||PU&&PU.k==='corda'||PU&&PU.k==='alto'&&rodando&&!painel,l=hypot(J.x,J.y)>.3||K.KeyW||K.KeyA||K.KeyS||K.KeyD,i=MI.on&&!(PU&&PU.k==='alto')?!l&&Arm().br?'defender':'esquivar':'pular',h=on?i:'';if(h===btH)return;btH=h;btP.hidden=!on;if(on){btP.querySelector('span').innerHTML=ic(i);btP.setAttribute('aria-label',{pular:'Pular',esquivar:'Esquivar',defender:'Defender'}[i])}}
