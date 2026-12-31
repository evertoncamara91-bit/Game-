// ===================== CHÃO FIRME (31/12/2026, pedido do dono): pedra pelo formato, parede que não se atravessa, alicerce =====================
// Pedra é relevo: anda-se nela conforme a inclinação de cada face. Até uns 50 graus sobe; mais em pé que isso barra e escorrega.
const FIRME=.64,LAD_E=[0,1,2,3,4,5,6,7].map(i=>[cos(i*PI/4),sin(i*PI/4)]);
function trisK(q){const g=q.g,P=g.attributes.position,I=g.index,n=(I?I.count:P.count)/3,T=[],V=[new V3(),new V3(),new V3()],a=new V3(),b=new V3();for(let t=0;t<n;t++){for(let v=0;v<3;v++)V[v].fromBufferAttribute(P,I?I.getX(t*3+v):t*3+v).applyMatrix4(q.M);a.subVectors(V[1],V[0]);b.subVectors(V[2],V[0]);a.cross(b).normalize();if(a.y<.05)continue;const d=(V[1].z-V[2].z)*(V[0].x-V[2].x)+(V[2].x-V[1].x)*(V[0].z-V[2].z);if(abs(d)<1e-7)continue;T.push({p:V.map(v=>[v.x,v.y,v.z]),n:[a.x,a.y,a.z],d})}return q.T=T}
// a face de pedra mais alta neste ponto: altura e para onde ela olha
function topoR(x,z){let m=null,f=null,qm=null;for(const q of ROK){if(q.y0!==undefined&&q.y0>eu.position.y+1.7||abs(q.x-x)>q.R||abs(q.z-z)>q.R||q.fora||q.o&&!(q.o.visible&&(!q.o.parent||q.o.parent.visible)))continue;for(const t of q.T||trisK(q)){const [A,B,C_]=t.p,a=((B[2]-C_[2])*(x-C_[0])+(C_[0]-B[0])*(z-C_[2]))/t.d,b=((C_[2]-A[2])*(x-C_[0])+(A[0]-C_[0])*(z-C_[2]))/t.d,c=1-a-b;if(a<-1e-4||b<-1e-4||c<-1e-4)continue;const y=a*A[1]+b*B[1]+c*C_[1];if(m===null||y>m){m=y;f=t.n;qm=q}}}return m===null?null:{y:m,n:f,q:qm}}
// chão de quem anda a pé: terreno, cais, água ou pedra
const chE=(x,z)=>{const c=chaoP(x,z,PEITO),k=topoR(x,z);return k&&k.y>c?k.y:c},fundaE=(x,z)=>{const f=funda(x,z);if(f<.2)return f;const k=topoR(x,z);return k?min(f,supA(x,z)-k.y):f};
// quanto a pedra passa do que o corpo consegue vencer (acima de 0 = barra)
function sobraE(x,z,pe,r){let m=-1;const c=topoR(x,z);if(c&&c.y>chaoP(x,z,PEITO)+.3)m=max(c.y-pe-.36,c.n[1]<FIRME?c.y-pe-.03:-1);for(const [a,b] of LAD_E){const k=topoR(x+a*r,z+b*r);if(k)m=max(m,k.y-pe-.62)}return m}
// quantos pontos do corpo encostam na pedra: encostado nela dá para sair, nunca para entrar mais
function tocaE(x,z,pe,r){let n=0;for(const [a,b] of LAD_E){const k=topoR(x+a*r,z+b*r);if(k&&k.y-pe>.62)n++}const c=topoR(x,z);return c&&c.y-pe>.36?n+20:n}
var RPE=null;
function pedraE(o,r,pe){const p=RPE;if(!p)return;const dx=o.x-p.x,dz=o.z-p.z,D=hypot(dx,dz);if(D<1e-5||D>2)return;if(!ROK.some(q=>abs(q.x-o.x)<q.R+r&&abs(q.z-o.z)<q.R+r))return;const s0=max(0,sobraE(p.x,p.z,pe,r)),n0=s0>0?tocaE(p.x,p.z,pe,r):0,ok=(x,z)=>{const s=sobraE(x,z,pe,r);return s<=0||s<s0-1e-4||s0>0&&n0<20&&s<s0+.02&&tocaE(x,z,pe,r)<n0||s0>0&&n0>0&&n0<20&&s<s0+.02&&tocaE(x,z,pe,r)===n0&&topoR(x+dx/D*(r+.02),z+dz/D*(r+.02))===null};if(ok(o.x,o.z))return;
 const a0=atan2(dx,dz);for(let i=1;i<7;i++)for(const s of [1,-1]){const a=a0+s*i*.25,d=D*cos(i*.25),x=p.x+sin(a)*d,z=p.z+cos(a)*d;if(ok(x,z)){o.x=x;o.z=z;return}}o.x=p.x;o.z=p.z}
// dentro de uma casa da cidade (medida das paredes)? devolve a saída mais perto
function dentroE(x,z,r=.35){for(const h of PJ){if(!h.seg)continue;const dx=x-h.cx,dz=z-h.cz;if(abs(dx)>9||abs(dz)>9)continue;const c=cos(h.r),s=sin(h.r),a=dx*c-dz*s,b=dx*s+dz*c,u=h.w/2-abs(a),v=h.p/2-abs(b);if(u<.02||v<.02)continue;const A=u<v?(a<0?-1:1)*(h.w/2+r):a,B=u<v?b:(b<0?-1:1)*(h.p/2+r);return[h.cx+c*A+s*B,h.cz-s*A+c*B]}return null}
const cruzaE=(x,z,X,Z)=>SEG.some(q=>{if(!q.m)return false;const [a,b]=q;if(abs(a[0]-x)>14||abs(a[1]-z)>14)return false;const d=(b[0]-a[0])*(Z-z)-(b[1]-a[1])*(X-x);if(abs(d)<1e-9)return false;const t=((x-a[0])*(Z-z)-(z-a[1])*(X-x))/d,u=((x-a[0])*(b[1]-a[1])-(z-a[1])*(b[0]-a[0]))/d;return t>=0&&t<=1&&u>=0&&u<=1});
// tem parede entre os dois pontos? (antes de subir em alguma coisa)
function muroE(x,z,X,Z){if(cruzaE(x,z,X,Z)||dentroE(X,Z))return true;const y=chE(x,z),n=ceil(hypot(X-x,Z-z)/.2);for(let i=1;i<=n;i++){const u=lerp(x,X,i/n),v=lerp(z,Z,i/n);for(const q of SOL.get(K8(floor(u/8)+99,floor(v/8)+99))||[])if(!q.pd&&!(q.y1<y+2.3)&&dPol(q,u,v)[0]<.05)return true}return false}
// a barreira do jogador a pé. Vale também no ar e em cima das coisas: cada barreira só conta na altura dela
function bateEu(o,r){const u=PU;if(u&&/^(alto|salta|escada|sobe|corda)$/.test(u.k))return;const ar=u&&(u.k==='cima'||u.k==='queda'),pu=u&&u.k==='pulo'&&u.y>.45,p=RPE,perto_=p&&hypot(o.x-p.x,o.z-p.z)<2;
 if(perto_&&cruzaE(p.x,p.z,o.x,o.z)){o.x=p.x;o.z=p.z}
 for(const c of OBS){const R0=c.r;if(!R0||c.sol||ar&&!c.a&&!c.h&&R0>.35)continue;const dx=o.x-c.x,dz=o.z-c.z;if(abs(dx)>6||abs(dz)>6)if(R0<5)continue;const d=hypot(dx,dz),m=R0+r;if(d<m&&d>.001){o.x=c.x+dx/d*m;o.z=c.z+dz/d*m}}
 cerca(o,r,ar||pu);empurraS(o,r,ar?u.ya:null,1);const f=dentroE(o.x,o.z,r);if(f)[o.x,o.z]=f;
 const pe=ar?u.ya:chE(perto_?p.x:o.x,perto_?p.z:o.z)+(u&&u.k==='pulo'?min(.4,u.y):0);pedraE(o,r,pe);if(RPE)cerca(o,r,true);
 o.x=cl(o.x,-192,192);o.z=cl(o.z,-170,434);RPE={x:o.x,z:o.z}}
// ---------- a cada quadro: altura do pé, escorregar na face em pé, cair da beirada
let gE=null;const firmaE=()=>{gE=null;RPE={x:S.eu.x,z:S.eu.z}};
function pisaE(dt){const P=S.eu;if(SL||DEN||S.mont||S.bordo){gE=null;return chaoP(P.x,P.z,PEITO)}
 let k=topoR(P.x,P.z),c=chaoP(P.x,P.z,PEITO);if(k&&!PU&&!nadando&&rodando&&k.y>c+.3&&k.n[1]<FIRME){const l=hypot(k.n[0],k.n[2])||1;P.x+=k.n[0]/l*2.8*dt;P.z+=k.n[2]/l*2.8*dt;bate(P,.35);k=topoR(P.x,P.z);c=chaoP(P.x,P.z,PEITO)}
 const na=!!(k&&k.y>c),y=na?k.y:c;if(PU){gE=null;return y}
 if(gE&&hypot(P.x-gE.x,P.z-gE.z)<.8&&dt>0){const d=gE.y-y;if(gE.na&&d>.6&&!nadando){PU={k:'queda',ya:gE.y,vy:-.2,vx:cl((P.x-gE.x)/dt,-4,4),vz:cl((P.z-gE.z)/dt,-4,4),t:0};const q=gE.y;gE=null;return q}if((na||gE.na)&&abs(d)>.2&&ndY==null)ndY=max(eu.position.y,y-.45)}
 gE={x:P.x,z:P.z,y,na};return y}
// ---------- alicerce: fiada de pedra que desce da casa até o chão, só onde sobra vão
function alicerce(m,{sobe=.12,min_=-.02}={}){m.updateMatrixWorld(true);const P=m.geometry.attributes.position,v=new V3();let a0=1e9,a1=-1e9,b0=1e9,b1=-1e9;for(let i=0;i<P.count;i++)if(P.getY(i)<.3){a0=min(a0,P.getX(i));a1=max(a1,P.getX(i));b0=min(b0,P.getZ(i));b1=max(b1,P.getZ(i))}const L_=[],faz=(A,B)=>{const D=hypot(B[0]-A[0],B[1]-A[1]),n=max(1,Math.round(D/.95)),g=atan2(-(B[1]-A[1]),B[0]-A[0]);for(let i=0;i<n;i++){const t=(i+.5)/n,x=lerp(A[0],B[0],t),z=lerp(A[1],B[1],t);let h=1e9;for(const k of [-.5,0,.5]){v.set(x+(B[0]-A[0])/n*k,0,z+(B[1]-A[1])/n*k).applyMatrix4(m.matrixWorld);h=min(h,alt(v.x,v.z)-m.position.y)}if(h>min_)continue;const q=hash(i*3.1+A[0],A[1]*2.3+m.position.x),al=sobe-h+.28;for(let y=h-.28,f=0;y<sobe-.03;f++){const e=min(.42+.08*q,sobe-y);L_.push([box(D/n*(1.02+.05*q),e+.02,.5+.1*q),[0x6e6b6c,0x787476,0x646163][(i+f)%3],[x,y+e/2,z],[0,g+(q-.5)*.07,0]]);y+=e}}};
 faz([a0,b0],[a1,b0]);faz([a1,b0],[a1,b1]);faz([a1,b1],[a0,b1]);faz([a0,b1],[a0,b0]);if(!L_.length)return null;const o=peca(L_);o.position.copy(m.position);o.rotation.copy(m.rotation);o.updateMatrixWorld(true);solido(o.geometry,o.matrixWorld,{y0:.15});return o}
// achado que fica no morro acompanha a ladeira
function deitaE(m){const {x,z}=m.position,r=m.rotation.y,s=sin(r),c=cos(r),f=(alt(x+s*1.2,z+c*1.2)-alt(x-s*1.2,z-c*1.2))/2.4,l=(alt(x+c*1.1,z-s*1.1)-alt(x-c*1.1,z+s*1.1))/2.2;m.rotation.set(-Math.atan(f),r,Math.atan(l),'YXZ');let y=0;for(const a of [-1,1])for(const b of [-1,1])y+=alt(x+c*a+s*b,z-s*a+c*b)/4;m.position.y=y}
var PRONTO_E=true;
