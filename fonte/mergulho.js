// ===================== MERGULHO DE CABEÇA (31/12/2026, pedido do dono) =====================
// Queda de ALTM metros ou mais que vai dar em água funda: o corpo vira e entra de cabeça, passa por baixo e sobe. Mais baixo que isso, cai em pé como sempre.
// O movimento é montado aqui (não vem do arquivo) e mora em MOVI: por isso o outro jogador vê igual, sem recado novo. 0 a 1 = no ar, 1 a 2 = debaixo da água.
const CABM='mergulho-cab',ALTM=5.5,FUNM=2.3;
function fazCab(){const J=EU.av.M.J,nb=NOA*4+3,I=IXA,G=Q_(NOA),L0=Q_(NOA),q=Q_(1),v=[0,0,0],
 // aponta o osso b para a direção d (o filho f diz para onde ele aponta hoje)
 mira=(b,f,d)=>{const i=I[b],j=I[f],l=hypot(...d);giraV(G,i*4,J[j*3]-J[i*3],J[j*3+1]-J[i*3+1],J[j*3+2]-J[i*3+2],v);iA.set(v[0],v[1],v[2]).normalize();iB.set(d[0]/l,d[1]/l,d[2]/l);iQ.setFromUnitVectors(iA,iB);q[0]=iQ.x;q[1]=iQ.y;q[2]=iQ.z;q[3]=iQ.w;const e=Q_(1);mulQ(e,0,q,0,G,i*4);G.set(e,i*4);for(let k=i+1;k<NOA;k++)if(desce(k,i))mulQ(G,k*4,G,PAA[k]*4,L0,k*4)},
 desce=(k,i)=>{for(let p=PAA[k];p>=0;p=PAA[p])if(p===i)return true;return false},
 pose=(m,t,o)=>{leMov(MOVI[m],t,L0);L0[0]=L0[1]=L0[2]=0;L0[3]=1;for(let i=0;i<NOA;i++)if(PAA[i]<0)G.set(L0.subarray(i*4,i*4+4),i*4);else mulQ(G,i*4,G,PAA[i]*4,L0,i*4);
  if(o)for(const [s,x] of [['L',1],['R',-1]]){const w=sign_(J[I['upper_arm.'+s]*3])*1,u=d=>[d[0]*w,d[1],d[2]];if(o.b){mira('upper_arm.'+s,'forearm.'+s,u(o.b));mira('forearm.'+s,'hand.'+s,u(o.a));mira('hand.'+s,'dedos.'+s,u(o.m||o.a))}if(o.c){mira('thigh.'+s,'shin.'+s,u(o.c));mira('shin.'+s,'foot.'+s,u(o.p));mira('foot.'+s,'toe.'+s,u(o.t))}}
  const r=Q_(NOA);for(let i=0;i<NOA;i++)if(PAA[i]<0)r.set(G.subarray(i*4,i*4+4),i*4);else invMul(r,i*4,G,PAA[i]*4,G,i*4);return r},sign_=x=>x<0?-1:1,
 reto={b:[.2,1,.1],a:[-.2,1,.06],m:[-.08,1,0],c:[.02,-1,.02],p:[0,-1,-.05],t:[0,-1,.35]},
 A=pose('jump-2',MOVI['jump-2'].d*.3),B=pose('idle-a',0,{b:[.4,.25,.9],a:[.05,.65,.8],c:[.07,-.85,.5],p:[.04,-1,-.05],t:[0,-.8,.6]}),C_=pose('idle-a',0,reto),
 D=pose('idle-a',0,{b:[.8,-.15,.5],a:[.45,-.2,.9],c:[.14,-.95,.25],p:[.08,-1,-.3],t:[0,-.8,.5]}),
 // [instante, pose, quanto o corpo virou]
 K_=[[0,A,0],[.3,B,.5],[.62,C_,1.7],[1,C_,2.72],[1.25,C_,2.4],[1.55,C_,1.5],[1.8,D,.75],[2,D,.25]],n=61,V=new Float32Array(n*nb);
 for(let f=0;f<n;f++){const t=f/(n-1)*2;let k=0;while(k<K_.length-2&&K_[k+1][0]<=t)k++;const a=K_[k],b=K_[k+1],w=cl((t-a[0])/(b[0]-a[0])),s=w*w*(3-2*w),
   // o giro passa liso pelos pontos (sem parar em cada um)
   m0=k?(b[2]-K_[k-1][2])/(b[0]-K_[k-1][0]):0,m1=k<K_.length-2?(K_[k+2][2]-a[2])/(K_[k+2][0]-a[0]):0,h=b[0]-a[0],w2=w*w,w3=w2*w,g=(2*w3-3*w2+1)*a[2]+(w3-2*w2+w)*h*m0+(3*w2-2*w3)*b[2]+(w3-w2)*h*m1;
  const r=Q_(NOA);for(let i=0;i<NOA;i++)nlQ(r,i*4,a[1],i*4,b[1],i*4,s);r[0]=sin(g/2);r[1]=r[2]=0;r[3]=cos(g/2);
  for(let i=0;i<NOA;i++){let c=1;if(f){let d=0;for(let e=0;e<4;e++)d+=r[i*4+e]*V[(f-1)*nb+i*4+e];if(d<0)c=-1}for(let e=0;e<4;e++)V[f*nb+i*4+e]=r[i*4+e]*c}V[f*nb+nb-2]=1e4}
 MOVI[CABM]={id:CABM,n:'Mergulho de cabeça',d:2,q:n,c:0,v:V}}
function cabT(){if(movOk&&!MOVI[CABM]&&EU.av&&EU.av.M)fazCab()}
// para onde vai esta queda? devolve o tempo até a água e a altura, ou null se não é caso de ir de cabeça
function preveM(u,P){let x=P.x,z=P.z,y=u.ya,vy=u.vy,top=y;for(let t=0;t<4;t+=.04){vy-=10.5*.04;y+=vy*.04;x+=u.vx*.04;z+=u.vz*.04;top=max(top,y);if(vy>0)continue;const s=supA(x,z);if(y>s+6&&!(topoR(x,z)?.y>y))continue;if(abs(x)>189||z>431||dentroE(x,z,0))return null;const seco=deck(x,z)!=null||naPt(x,z);if(!seco&&fundaE(x,z)>FUNM){if(y+.93<=s+1.15)return{t:t+.04,h:top-s}}else if(y<=chE(x,z)-(t<.3?.35:0)||y<=s)return null}return null}
// a cada quadro da queda. Devolve true quando já entrou na água
function quedaM(u,dt){const P=S.eu;if(!MOVI[CABM])return false;if(u.mp===undefined||(u.mp-=dt)<0&&(u.mc||u.t<.45)){u.mp=.12;const p=preveM(u,P);if(u.mc){if(!p&&u.cq<.75)u.mc=null;else if(p)u.mc.r=p.t}else if(p&&(u.h0=p.h)>=ALTM){u.mc={r:p.t};u.cq=0;u.r1=hypot(u.vx,u.vz)>.4?atan2(u.vx,u.vz):P.r}}
 if(!u.mc)return false;u.mc.r=max(.001,u.mc.r-dt);u.cq=min(1,u.cq+(1-u.cq)*min(1,dt/(u.mc.r+dt)));P.r=wr(P.r+wr(u.r1-P.r)*min(1,dt*7));
 const s=supA(P.x,P.z);if(u.vy<0&&u.ya+.93<=s+1.15&&fundaE(P.x,P.z)>FUNM-.2&&deck(P.x,P.z)==null){const v=hypot(u.vx,u.vz),fu=cl(1.5+u.h0*.09,1.8,min(3.2,fundaE(P.x,P.z)-.75)),y0=u.ya,y1=s-fu-.93,vy=max(4,-u.vy);PU={k:'mergulho',t:0,y0,y1,ya:y0,a:cl(2*(y0-y1)/vy,.3,.95),b:.95,v:cl(v,1.6,3.6),h:u.h0,r:P.r};esguicho(P.x+sin(P.r)*.4,P.z+cos(P.r)*.4,24,1.6);perdeCh();vel=0;ndY=null;return true}
 return false}
// debaixo da água: desce freando, faz a curva e sobe nadando
function mergulhaT(u,dt){const P=S.eu,s=supA(P.x,P.z),T=u.a+u.b,v=lerp(u.v,1.3,cl(u.t/T));vel=0;P.x=cl(P.x+sin(P.r)*v*dt,-190,190);P.z=cl(P.z+cos(P.r)*v*dt,-168,432);bate(P,.35);const pe=s-1.33,chM=alt(P.x,P.z)-.3;
 if(u.t<u.a){const w=1-u.t/u.a;u.ya=u.y0+(u.y1-u.y0)*(1-w*w)}else{const w=cl((u.t-u.a)/u.b);u.ya=lerp(u.y1,pe,w*w*(3-2*w))}u.ya=max(u.ya,min(chM,pe));
 if((u.bo=(u.bo||0)-dt)<0){u.bo=.09;pof(P.x+(random()-.5)*.6,s+.05,P.z+(random()-.5)*.6,0,.35,0,.6,.09,0xe6fbf8)}
 if(u.t>=T){PU=null;nadando=true;ndQ=.6;vel=1.3;ndY=null;document.body.classList.add('nada');esguicho(P.x,P.z,7,.7);salvar()}return true}
const poseM=u=>({id:CABM,t:u.k==='mergulho'?u.t<u.a?1+.5*u.t/u.a:1.5+.5*cl((u.t-u.a)/u.b):u.cq,solto:1,k:9});
// pulou andando e o chão sumiu (beira de pedra alta, barranco, cais): vira queda de verdade, em vez de grudar no chão de baixo
function beiraM(u,dt){const P=S.eu;if(S.bordo||S.mont||SL||DEN)return false;const c=chE(P.x,P.z);if(u.g0===undefined||hypot(P.x-u.px,P.z-u.pz)>1.2){u.g0=c;u.px=P.x;u.pz=P.z;return false}const vx=(P.x-u.px)/dt,vz=(P.z-u.pz)/dt;u.px=P.x;u.pz=P.z;if(c>u.g0-1){if(c>u.g0)u.g0=c;return false}const p=cl(u.t/u.d);PU={k:'queda',ya:u.g0+u.y,vy:3.4*(1-2*p)/u.d,vx:cl(vx,-5.5,5.5),vz:cl(vz,-5.5,5.5),t:0};return true}
