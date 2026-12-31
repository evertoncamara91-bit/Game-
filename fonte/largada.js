// ===================== LARGAR O CAIS (31/12/2026, pedido do dono) =====================
// Ao pegar o timão encostado no cais, o navio se afasta devagar, de lado. E o casco escorrega na madeira em vez de enganchar.
// A posição do navio já passa pela rede: quem está perto vê igual.
let LAR=null;
// para que lado fica a água: do ponto do cais mais perto do meio do navio para fora
function foraC(x,z,L){let a=0,b=0;const S_=[];for(const D of L){const u=x-cl(x,D[0],D[1]),v=z-cl(z,D[2],D[3]),l=hypot(u,v);if(l<.01)continue;S_.push([u/l,v/l]);a+=u/l;b+=v/l}const l=hypot(a,b);if(l<.05)return null;return{x:a/l,z:b/l,S:S_}}
function largaC(){LAR=null;const N=S.nav,E=[];for(const D of CAIS.R){let d=9;for(const [a,b] of C.PC){const u=N.x+cos(N.r)*a+sin(N.r)*b,v=N.z-sin(N.r)*a+cos(N.r)*b;d=min(d,hypot(u-cl(u,D[0],D[1]),v-cl(v,D[2],D[3])))}if(d<1.7)E.push(D)}if(!E.length)return;const n=foraC(N.x,N.z,E);if(!n)return;LAR={t:0,T:3.6,m:C.oz>5?3.4:C.remos?1.3:2.2,n,p:0};
 som(210,.5,'sawtooth',.03,120);setTimeout(()=>som(150,.6,'sawtooth',.03,90),420);const [x,z]=[N.x-n.x*C.esp,N.z-n.z*C.esp];for(let i=0;i<(C.oz>5?7:3);i++)pof(x+(random()-.5)*C.oz,AG+.1,z+(random()-.5)*C.oz,n.x*-.4,.3,n.z*-.4,1.6,.24,0xe6fbf6)}
// devolve quanto da vela já vale: começa fraco e chega inteiro quando o navio está livre
function largaT(dt){if(LAR==='ja')largaC();const L=LAR;if(!L)return 1;const N=S.nav;L.t+=dt;const k=min(1,L.t/L.T),s=k*k*(3-2*k)*L.m-L.p;L.p+=s;let foi=false;const antes=preN(N.x,N.z,N.r);const a0=atan2(L.n.x,L.n.z);for(const [a,b] of [[L.n.x,L.n.z],...L.n.S,...[.5,-.5,1,-1,1.5,-1.5].map(q=>[sin(a0+q),cos(a0+q)])]){const x=N.x+a*s,z=N.z+b*s,q=preN(x,z,N.r);if(!q||q.cais&&antes&&antes.cais){N.x=x;N.z=z;foi=true;break}}
 if(NAU.F&&NAU.F.vq!==undefined&&C.oz>5)NAU.F.vq+=sin(k*PI)*.012*dt*30*(sin(N.r)*L.n.z-cos(N.r)*L.n.x);if(k>=1||!foi&&!antes||!noLeme())LAR=null;return .15+.85*k*k}
// encostou andando: tira só a parte do movimento que entra na madeira, e a proa vai virando para o lado livre
function deslizaC(q,x,z,r,dt){const N=S.nav,n=foraC(N.x,N.z,q.D);if(!n)return false;let dx=x-N.x,dz=z-N.z;for(const [a,b] of [...n.S,...n.S]){const k=dx*a+dz*b;if(k<0){dx-=a*k;dz-=b*k}}
 const d=wr(r-atan2(n.x,n.z)),v=abs(d)>PI/2-.12?-Math.sign(d)*dt*(.18+.5*max(0,-cos(d))):0,R_=NAU.v>.3?[r+v,N.r+v,r,N.r]:[r,N.r];
 for(const m of [dt*.6,dt*2.4,dt*5])for(const rr of R_){const X=N.x+dx+n.x*m,Z=N.z+dz+n.z*m;if(!preN(X,Z,rr)){N.x=X;N.z=Z;N.r=wr(rr);const t=hypot(dx,dz)/max(dt,.001);NAU.v+=(max(1.1,min(NAU.v,t))-NAU.v)*min(1,dt*2.5);NAU.lat=0;return true}}
 return false}
