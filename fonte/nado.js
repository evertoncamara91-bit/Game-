const TAU=PI*2;
// ===================== NADO: quem sabe nada, quem não sabe não entra =====================
// supA = altura da água ali (onda e maré). chaoP = chão para quem afunda no máximo m metros
const supA=(x,z)=>AG+onda(x,z,aguaU.t.value),chaoP=(x,z,m)=>naPt(x,z)||deck(x,z)!=null?chao(x,z):max(alt(x,z),supA(x,z)-m),PEITO=1.1,TREG=1.25;
let ndF=0,ndA=0,nadando=false,ndQ=0,ndY=null,ndP=0,ndO=0;
// corpo de quem nada: q = quanto a pose vale, k = 0 parado de pé na água, 1 crawl. Devolve a inclinação do corpo
function poseN(o,f,k,q){const L=(m,x,y,z,j)=>{m.rotation.x=lerp(m.rotation.x,x,q);m.rotation.y=lerp(m.rotation.y,y,q);m.rotation.z=lerp(m.rotation.z,z,q);m.j.rotation.x=lerp(m.j.rotation.x,j,q)},t=performance.now()/1000+o.p*3,s=sin(t*2.6),c=cos(t*2.6);
 o.q.rotation.y=lerp(o.q.rotation.y,sin(f)*.12*k,q);
 // pernas: bicicleta quando parado, batida curta quando nada
 for(const [m,d] of [[o.pE,0],[o.pD,PI]]){const p=t*3+d,b=f*3.2+d;L(m,lerp(-.55+sin(p)*.4,sin(b)*.3+.06,k),0,(d?-1:1)*lerp(.16,.03,k),lerp(.95+cos(p)*.45,.18+max(0,cos(b))*.3,k))}
 // braços: remam para os lados quando parado; no crawl um puxa por baixo enquanto o outro volta por cima
 for(const [m,d,l] of [[o.bE,0,1],[o.bD,PI,-1]]){const a=((f+d)%TAU+TAU)%TAU-PI,alto=max(0,sin(a));L(m,lerp(-.75+c*.12,a,k),0,l*lerp(.75+s*.32,.12+alto*.28,k),lerp(-.6-s*.15,-.2-alto*1.15-max(0,-sin(a))*.35,k))}
 o.b.rotation.x=lerp(o.b.rotation.x,.04,q);o.b.rotation.y=lerp(o.b.rotation.y,-sin(f)*.34*k,q);o.c.rotation.x=lerp(o.c.rotation.x,lerp(-.12,-.72,k),q);o.c.rotation.y=lerp(o.c.rotation.y,sin(f)*.3*k,q);
 return lerp(.2,1.36,k)}
// põe quem nada na linha da água: ombros na superfície, corpo centrado no ponto em que ele está
function poeN(g,x,z,r,a,e,q,y0){const s=supA(x,z)+sin(performance.now()/520+x)*.035,y=s+lerp(-.02,.06,cl(a))-1.36*e*cos(a);g.position.set(x-sin(r)*sin(a)*.85*q,lerp(y0,y,q),z-cos(r)*sin(a)*.85*q);g.rotation.set(a*q,r,0,'YXZ')}
function esguicho(x,z,n=10,v=1){const y=supA(x,z)+.1;for(let i=0;i<n;i++){const a=random()*TAU;pof(x+cos(a)*.3,y,z+sin(a)*.3,cos(a)*1.5*v,1.4+random()*2.2*v,sin(a)*1.5*v,.7,.1+random()*.1,0xe6fbf8)}poca(x,z,0,0,1.5,1);som(420,.22,'sine',.09,90);setTimeout(()=>som(260,.3,'triangle',.05,60),60)}
const funda=(x,z)=>supA(x,z)-alt(x,z);
const perdeCh=()=>{if(!S.chp&&EU.per.ch)tiraCh(EU,true)};
function nado(dt){if(!DEN)chapeus(dt);const P=S.eu,f=funda(P.x,P.z),era=nadando;if(S.bordo||S.mont||DEN)nadando=false;else if(nadando)nadando=f>PEITO-.16;else nadando=f>PEITO&&!naPt(P.x,P.z)&&deck(P.x,P.z)==null;
 if(nadando!==era){document.body.classList.toggle('nada',nadando);if(nadando){if(MI.on)guarda();if(RO.on)fechaR();esguicho(P.x,P.z,vel>3?14:7,vel>3?1.2:.7);perdeCh()}}
 ndQ+=((nadando?1:0)-ndQ)*min(1,dt*7);if(ndQ<.004)ndQ=0;if(!nadando)return;
 ndP+=dt*(1.2+vel*2.1)*cl(vel*2);if(rodando&&!painel){const v_=cl(vel/2.7);if(vel>.4){S.ene=max(0,S.ene-dt*(.7+1.5*v_*v_));if(S.ene<=4&&(ndF-=dt)<0){ndF=1.1;MI.sd=0;S.vida=max(0,S.vida-2.5);som(190,.2,'sine',.06,110);if(!ndA){ndA=1;aviso('Sem fôlego! Pare e boie, ou procure uma escada.',4)}if(S.vida<=0){S.vida=1;cai({x:P.x,z:P.z+1})}}}else if(S.ene<30)S.ene=min(30,S.ene+dt*1.6);if(S.ene>14)ndA=0;const [cx,cz]=corre(P.x,P.z);P.x+=cx*dt*.3;P.z+=cz*dt*.3;
  // o casco do navio parado não deixa passar por dentro
  if(nv.visible&&nauA()){const [a,b]=nvL(P.x,P.z);if(b>C.pp-.3&&b<C.pr+.3){const w=larg(C,b,.1)+.45;if(abs(a)<w)[P.x,P.z]=nvM((a<0?-1:1)*w,b)}}bate(P,.35)}
 if((ndO-=dt*(.5+vel))<0){ndO=vel>.8?1.9:1;poca(P.x,P.z,-sin(P.r)*vel*.3,-cos(P.r)*vel*.3,.55,random()<.5?1:-1);const y=supA(P.x,P.z)+.06;if(vel>.8){for(let i=0;i<3;i++)pof(P.x-sin(P.r)*(1+random()*.3),y,P.z-cos(P.r)*(1+random()*.3),(random()-.5)*.8,.9+random()*.8,(random()-.5)*.8,.5,.1,0xf2fffb);if(random()<.6)som(300+random()*120,.13,'sine',.03,120)}}}
function poeEu(y0,dt){const P=S.eu,e=eu.scale.y;let y=nadando?eu.position.y:chaoP(P.x,P.z,PEITO)+y0;
 // subir no cais ou cair dele não é um pulo seco
 if(ndY!=null){ndY=lerp(ndY,y,min(1,dt*9));if(abs(ndY-y)<.03)ndY=null;else y=ndY}
 if(ndQ>0){const a=poseN(EU,ndP,cl(vel/1.5),ndQ);poeN(eu,P.x,P.z,P.r,a,e,ndQ,y)}else{eu.position.set(P.x,y,P.z);eu.rotation.set(0,P.r,0)}}
// na água só cabem duas ações: subir no navio ou no cais
function beiraC(){const P=S.eu;let b=null,m=2.3;for(const R_ of CAIS.R){const x=cl(P.x,R_[0]+.6,R_[1]-.6),z=cl(P.z,R_[2]+.6,R_[3]-.6),d=hypot(x-P.x,z-P.z);if(d<m){m=d;b=[x,z]}}return b}
function acoesN(){const A=acoes().filter(a=>a.t==='Subir a bordo'),ec=escCais(),b=ec?null:beiraC();if(ec&&anim_())A.push({d:1,t:'Subir a escada',s:.3,pode:true,f:()=>sobeC(ec)});else if(ec){const p=pePE(ec);A.push({d:1,t:'Subir no cais',s:.5,pode:true,f:()=>{nadando=false;document.body.classList.remove('nada');vel=0;p.fim()}})}if(b)A.push({d:1,t:'Subir no cais',s:.5,pode:true,f:()=>{ndY=eu.position.y;esguicho(S.eu.x,S.eu.z,6,.6);S.eu.x=b[0];S.eu.z=b[1];vel=0;nadando=false;document.body.classList.remove('nada');SOM.madeira()}});return acaoCh(A).sort((a,b)=>a.d-b.d)}
// pular do barco
function lugarP(){const B=S.bordo,s0=B.x<0?-1:1;for(const s of [s0,-s0])for(const z of [B.z,0]){const w=larg(C,z,.1)+1.1,[x,y]=nvM(s*w,z);if(abs(x)<188&&y<430&&deck(x,y)==null&&!naPt(x,y)&&funda(x,y)>PEITO+.1)return[x,y]}return null}
function pula(){const b=lugarP();if(!b)return false;S.bordo=null;S.eu.x=b[0];S.eu.z=b[1];perdeCh();vel=0;CAM.d=min(CAM.d,15);TP.k=null;nadando=true;ndQ=.35;document.body.classList.add('nada');modoB();esguicho(b[0],b[1],16,1.3);salvar();return true}
// ---- bichos: pas = passa a pata em água rasa (gado e cavalo); os outros nem no riacho entram
const molha=(x,z,pas)=>!naPt(x,z)&&deck(x,z)==null&&(alt(x,z)<supA(x,z)-(pas?.35:-.04)||!pas&&riaD(x,z)<1.9);
function seco(b,x0,z0,o,dt,pas){if(!molha(b.x,b.z,pas))return;
 if(!molha(x0,z0,pas)){const q=hypot(b.x-x0,b.z-z0);for(const s of [.6,-.6,1.2,-1.2,1.8,-1.8]){const x=x0+sin(b.r+s)*q,z=z0+cos(b.r+s)*q;if(!molha(x,z,pas)){b.x=x;b.z=z;b.r=wr(b.r+s*min(1,dt*5));return}}b.x=x0;b.z=z0;o.v=0;o.al=null;b.r=wr(b.r+dt*2.5);return}
 // já estava molhado: sai pelo lado mais perto do seco
 let m=null;for(let r=1;r<14&&!m;r+=1)for(let i=0;i<12;i++){const a=i*TAU/12,x=x0+cos(a)*r,z=z0+sin(a)*r;if(!molha(x,z,pas)){m=[x,z];break}}if(m){const a=atan2(m[0]-x0,m[1]-z0);b.r=wr(b.r+wr(a-b.r)*min(1,dt*6));b.x=x0+sin(a)*2*dt;b.z=z0+cos(a)*2*dt;o.al=null}}
// cavalo solto nada, mas não vai para o mar aberto
function cavaloA(b,x0,z0,o){if(alt(b.x,b.z)<-4.4&&alt(b.x,b.z)<alt(x0,z0)&&deck(b.x,b.z)==null){b.x=x0;b.z=z0;o.v=0;o.al=null;b.r=wr(b.r+.1)}}
function espumaB(x,z,v){if(v>.4&&random()<.16)pof(x+(random()-.5),supA(x,z)+.05,z+(random()-.5),(random()-.5)*.7,.8,(random()-.5)*.7,.5,.13,0xf2fffb)}
// ---- chapéu: cai ao entrar na água, boia, vai com a correnteza e dá para pegar de volta
const CHF=[],tmpC=new V3();let chSem=false;
function soltaCh(p,x,y,z,r,meu){const g=gp([CHAP[p.ch]],palF(p));g.computeBoundingBox();const m=new THREE.Group(),h=new THREE.Mesh(g,MAT);h.position.y=-g.boundingBox.min.y+.04;h.castShadow=h.receiveShadow=true;m.add(h);m.position.set(x,y,z);m.scale.setScalar(p.al||1);scene.add(m);const c={m,p,x,y,z,r,vy:y>supA(x,z)+.2?1.2:0,t:0,meu,mx:-sin(r)*.5+(random()-.5)*.5,mz:-cos(r)*.5+(random()-.5)*.5};CHF.push(c);return c}
function tiraCh(o,meu){o.c.updateWorldMatrix(true,false);o.c.getWorldPosition(tmpC);tmpC.y+=.24;if(meu){tmpC.x=S.eu.x;tmpC.z=S.eu.z;tmpC.y=min(tmpC.y,supA(tmpC.x,tmpC.z)+3.5)}const c=soltaCh(o.per,tmpC.x,tmpC.y,tmpC.z,random()*6,meu);if(meu)S.chp={x:c.x,z:c.z};else veste(o,{...o.per,ch:0},o.ex)}
function chapeus(dt){const p=FICHA(S.per||{bb:5,cc:0x2b1c14});if(S.chp&&!CHF.some(c=>c.meu))soltaCh(p,S.chp.x,supA(S.chp.x,S.chp.z),S.chp.z,1,true);
 if(!!S.chp!==chSem){chSem=!!S.chp;veste(EU,chSem?{...p,ch:0}:p)}
 for(let i=CHF.length-1;i>=0;i--){const c=CHF[i];c.t+=dt;if(c.meu&&!S.chp||!c.meu&&c.t>240){scene.remove(c.m);CHF.splice(i,1);continue}
  const s=supA(c.x,c.z),h=naPt(c.x,c.z)||deck(c.x,c.z)!=null?alt(c.x,c.z):alt(c.x,c.z),bo=h<s-.02,y=max(h,s);if(c.y>y+.02&&c.t<4){c.vy-=5*dt;c.y=max(y,c.y+c.vy*dt)}else c.y=y;
  if(bo){const [vx,vz]=corre(c.x,c.z),k=.45;c.mx*=1-dt*.5;c.mz*=1-dt*.5;const nx=cl(c.x+(vx*k+c.mx)*dt,-185,185),nz=min(415,c.z+(vz*k+c.mz)*dt);c.x=nx;c.z=nz;c.r+=dt*.25}
  if(c.meu){S.chp.x=c.x;S.chp.z=c.z}const T=performance.now()/1000;c.m.position.set(c.x,c.y,c.z);c.m.rotation.set(bo?sin(T*1.5+i)*.1:0,c.r,bo?cos(T*1.2)*.1:0)}}
// chapéu de bandido: serve em você; o que estava na cabeça fica no lugar
function usaCh(c){const p=FICHA(S.per||{bb:5,cc:0x2b1c14}),P=S.eu;CHF.splice(CHF.indexOf(c),1);scene.remove(c.m);if(EU.per.ch){soltaCh(p,P.x+cos(P.r)*.7,eu.position.y+1.2,P.z-sin(P.r)*.7,random()*6)}S.per={...p,ch:c.p.ch,c5:c.p.c5};S.chp=null;chSem=false;veste(EU,S.per);som(520,.08,'triangle',.08,700);salvar()}
function acaoCh(A){if(!S.mont)for(const c of CHF){if(c.meu||c.t<1.5)continue;const d=hypot(c.x-S.eu.x,c.z-S.eu.z);if(d<2.2)A.push({d:d-1,t:'Usar este chapéu',s:.45,pode:true,f:()=>usaCh(c)})}if(S.chp&&!S.mont){const d=hypot(S.chp.x-S.eu.x,S.chp.z-S.eu.z);if(d<2.4&&CHF.some(c=>c.meu&&c.t>1.5))A.push({d:d-1,t:'Pegar o chapéu',s:.35,pode:true,f:()=>{S.chp=null;som(520,.08,'triangle',.08,700);salvar()}})}return A}
