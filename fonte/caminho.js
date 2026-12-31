// ===================== CAMINHO (31/12/2026, pedido do dono): cavalo e gente contornam casa, poço, pedra, água funda e uns aos outros =====================
// Serve para qualquer um que ande sozinho. Uso: t=rumoC(o,X,Z,raio) dá o próximo ponto (null = pensando ou sem saída), desviaC(...) desvia de quem está na frente.
// Folga: distância de cada ponto (de meio em meio metro) até o obstáculo mais perto, feita em pedaços de 16 m só quando alguém precisa.
const CLM=1.7;var CGR=new Map();let cgT=0,cgN=0;
function zeraC(){if(CGR)CGR.clear()}
function pedacoC(I,J_){const k=(I+99)*4096+J_+99;let g=CGR.get(k);if(g)return g;cgN+=90;const x0=I*16,z0=J_*16,f=new Float32Array(1024).fill(CLM),w=new Uint8Array(1024),faixa=(a,b,c,d,fn)=>{const i0=max(0,floor((a-x0-CLM)*2)),i1=min(31,floor((b-x0+CLM)*2)),j0=max(0,floor((c-z0-CLM)*2)),j1=min(31,floor((d-z0+CLM)*2));for(let j=j0;j<=j1;j++)for(let i=i0;i<=i1;i++){const q=j*32+i,v=fn(x0+i*.5+.25,z0+j*.5+.25);if(v<f[q])f[q]=v}},fora_=(a,b,c,d)=>a>x0+16+CLM||b<x0-CLM||c>z0+16+CLM||d<z0-CLM;
 for(const o of OBS){const r=o.r;if(!(r>0)||o.sol||fora_(o.x-r,o.x+r,o.z-r,o.z+r))continue;faixa(o.x-r,o.x+r,o.z-r,o.z+r,(x,z)=>hypot(x-o.x,z-o.z)-r)}
 for(const [a,b] of SEG){const X0=min(a[0],b[0]),X1=max(a[0],b[0]),Z0=min(a[1],b[1]),Z1=max(a[1],b[1]);if(fora_(X0,X1,Z0,Z1))continue;const dx=b[0]-a[0],dz=b[1]-a[1],L=dx*dx+dz*dz||1;faixa(X0,X1,Z0,Z1,(x,z)=>{const t=cl(((x-a[0])*dx+(z-a[1])*dz)/L);return hypot(x-a[0]-dx*t,z-a[1]-dz*t)})}
 const V=new Set();for(let a=floor((x0-2)/8);a<=floor((x0+18)/8);a++)for(let b=floor((z0-2)/8);b<=floor((z0+18)/8);b++)for(const q of SOL.get(K8(a+99,b+99))||[])V.add(q);for(const q of V)if(q.R>0&&!fora_(q.x-q.R,q.x+q.R,q.z-q.R,q.z+q.R))faixa(q.x-q.R,q.x+q.R,q.z-q.R,q.z+q.R,(x,z)=>dPol(q,x,z)[0]);
 for(let j=0;j<32;j++)for(let i=0;i<32;i++){const x=x0+i*.5+.25,z=z0+j*.5+.25,q=j*32+i;if(dentroE(x,z,0)||naIg(x,z))f[q]=-1;if(deck(x,z)==null&&!naPt(x,z)){const p=AG-alt(x,z);w[q]=p>.75?2:p>.05?1:0}}
 g={f,w};CGR.set(k,g);return g}
const folgaC=(x,z)=>{const I=floor(x/16),J_=floor(z/16);return pedacoC(I,J_).f[floor((z-J_*16)*2)*32+floor((x-I*16)*2)]},aguaC=(x,z)=>{const I=floor(x/16),J_=floor(z/16);return pedacoC(I,J_).w[floor((z-J_*16)*2)*32+floor((x-I*16)*2)]};
const livreC=(x,z,r)=>abs(x)<191&&z>-169&&z<433&&folgaC(x,z)>=r&&aguaC(x,z)<2;
// dá para ir reto de um ponto ao outro?
function linhaC(x,z,X,Z,r){const D=hypot(X-x,Z-z),n=ceil(D/.35);let h=chao(x,z);for(let i=1;i<=n;i++){const u=lerp(x,X,i/n),v=lerp(z,Z,i/n);if(!livreC(u,v,r))return false;const q=chao(u,v);if(abs(q-h)>D/n*1.15+.05)return false;h=q}return true}
function vagaC(x,z,r,m=4){if(livreC(x,z,r))return[x,z];for(let d=.5;d<=m;d+=.5)for(let k=0;k<16;k++){const u=x+sin(k*PI/8)*d,v=z+cos(k*PI/8)*d;if(livreC(u,v,r))return[u,v]}return null}
// ---------- busca do caminho: fila única, um pouco por quadro, para nunca travar a tela
const FILAC=[],VIZC=[[1,0],[-1,0],[0,1],[0,-1],[1,1],[1,-1],[-1,1],[-1,-1]];
function pedeC(x,z,X,Z,r,g,fim,mx=g>.6?42000:9000){const a=vagaC(x,z,r)||[x,z],b=vagaC(X,Z,r,g>.6?8:4)||[X,Z],q={r,g,fim,mx,n:0,B:b,X,Z,G:new Map(),P:new Map(),F:new Set(),hk:[],hv:[],a,m:null,md:1e9};const i=Math.round(a[0]/g),j=Math.round(a[1]/g);q.G.set(chC(i,j),0);poeH(q,chC(i,j),0);q.i0=chC(i,j);FILAC.push(q);return q}
const chC=(i,j)=>(i+1000)*4096+j+1000,deC=k=>[floor(k/4096)-1000,k%4096-1000];
function poeH(q,k,v){const K_=q.hk,V=q.hv;let i=K_.length;K_.push(k);V.push(v);while(i>0){const p=(i-1)>>1;if(V[p]<=v)break;K_[i]=K_[p];V[i]=V[p];i=p}K_[i]=k;V[i]=v}
function tiraH(q){const K_=q.hk,V=q.hv,k=K_[0],lk=K_.pop(),lv=V.pop(),n=K_.length;if(n){let i=0;for(;;){let c=2*i+1;if(c>=n)break;if(c+1<n&&V[c+1]<V[c])c++;if(V[c]>=lv)break;K_[i]=K_[c];V[i]=V[c];i=c}K_[i]=lk;V[i]=lv}return k}
function passoH(q){const {g,r,G,P,F,B}=q;if(!q.hk.length||q.n>q.mx)return fechaC(q,q.m,true);const k=tiraH(q);if(F.has(k))return false;F.add(k);q.n++;const [i,j]=deC(k),x=i*g,z=j*g,D=hypot(x-B[0],z-B[1]);if(D<q.md){q.md=D;q.m=k}if(D<g*1.05)return fechaC(q,k,false);const c0=G.get(k),h=chao(x,z);
 for(const [a,b] of VIZC){const u=x+a*g,v=z+b*g,n=chC(i+a,j+b);if(F.has(n)||!livreC(u,v,r))continue;const L=a&&b?g*1.414:g;if(a&&b&&!(livreC(u,z,r*.8)&&livreC(x,v,r*.8)))continue;if(g>.6&&!livreC(x+a*g/2,z+b*g/2,r))continue;const s=abs(chao(u,v)-h)/L;if(s>1.1)continue;const c=c0+L*(1+s*.7+(aguaC(u,v)?2:0)+max(0,r+.55-folgaC(u,v))*.9),v0=G.get(n);if(v0!==undefined&&v0<=c)continue;G.set(n,c);P.set(n,k);poeH(q,n,c+hypot(u-B[0],v-B[1])*1.08)}return false}
function fechaC(q,k,parte){const L=[];let u=k;while(u!=null&&u!==q.i0){const [i,j]=deC(u);L.push([i*q.g,j*q.g]);u=q.P.get(u)}L.reverse();if(!parte)L.push(q.B);
 // estica a linha: tira os pontos que não fazem falta
 const R=[];let p=q.a,i=0;while(i<L.length){let m=i;for(let s=min(L.length-1,i+44);s>i;s-=s-i>10?4:1)if(linhaC(p[0],p[1],L[s][0],L[s][1],q.r)){m=s;break}R.push(p=L[m]);i=m+1}
 let c=0;p=q.a;for(const e of R){c+=hypot(e[0]-p[0],e[1]-p[1]);p=e}q.fim(R,parte,c);return true}
function filaC(){let n=0;cgN=0;const t=performance.now();while(FILAC.length&&n+cgN<1500&&(window.__para||n%16||performance.now()-t<2.6)){const q=FILAC[0],c0=cgN;if(q.off||passoH(q))FILAC.shift();n++;if(cgN>c0&&!window.__para&&performance.now()-t>2.6)break}}
// ---------- quem está andando por aí, para uns desviarem dos outros
let AGC=[];
function agentesC(){AGC=[];const P=S.eu,ad=(o,x,z,r,v=0)=>{if(abs(x-P.x)<70&&abs(z-P.z)<70)AGC.push({o,x,z,r,v})};for(const o of AVS){if(o===EU||!o.g.visible||o.g.parent!==scene)continue;ad(o.g,o.g.position.x,o.g.position.z,.3)}if(VELHO.g.visible)ad(VELHO.g,VELHO.x,VELHO.z,.3);if(!S.mont&&!S.bordo&&!DEN&&!SL)ad(P,P.x,P.z,.3,vel);if(cv.visible)ad(cv,S.cav.x,S.cav.z,.75);for(const p of JPS.values())if(p.cv&&p.cv.g.visible)ad(p.cv.g,p.cv.g.position.x,p.cv.g.position.z,.75);for(const o of BOIS)ad(o.g,o.b.x,o.b.z,.7);for(const o of BC)if(o.b)ad(o.g,o.b.x,o.b.z,.35)}
// desvia de quem está na frente: escolhe um lado e, se os dois vierem de frente, cada um vai para a sua direita. Devolve [direção, ritmo]
function desviaC(eu_,x,z,a,r,ate=9){let s=0,k=0,f_=1;const sa=sin(a),ca=cos(a);for(const q of AGC){if(q.o===eu_)continue;const dx=q.x-x,dz=q.z-z,D=hypot(dx,dz),R=r+q.r,m=R+1.5+r;if(D>m||D>ate+.4||D<.01)continue;const f=dx*sa+dz*ca,l=dx*ca-dz*sa;if(f<=0||abs(l)>R+.2)continue;const e=1-cl((D-R)/(m-R));if(e>k){k=e;s=abs(l)<.12?-1:l>0?-1:1}if(D<R+.12)f_=.45}
 if(!k)return[a,1];for(const l of [s,-s]){const b=a+l*(.35+k*.95);if(livreC(x+sin(b)*(r+.45),z+cos(b)*(r+.45),r*.85))return[b,f_]}return[a,.12]}
// ninguém fica dentro de ninguém: quem anda sai de cima
function separaC(o,eu_,r,dt){for(const q of AGC){if(q.o===eu_)continue;const dx=o.x-q.x,dz=o.z-q.z,D=hypot(dx,dz),R=(r+q.r)*.95;if(D>=R||D<.005)continue;const k=min(R-D,dt*2.2)/D,x=o.x+dx*k,z=o.z+dz*k;if(livreC(x,z,r*.7)){o.x=x;o.z=z}}}
// ---------- próximo ponto do caminho de o até (X,Z). tol = quanto o destino pode mudar sem refazer a conta
function rumoC(o,X,Z,r,{tol=.4,g=.5,dt=.03,ch=.4}={}){const c=o.cam_||(o.cam_={t:0,pr:0});c.t+=dt;c.ve=(c.ve||0)-dt;
 if(c.X===undefined||hypot(c.X-X,c.Z-Z)>tol){c.X=X;c.Z=Z;c.novo=1}
 if(c.novo&&!(c.q&&!c.q.ok)&&!(c.esp>c.t)){c.novo=0;if(livreC(X,Z,r)&&livreC(o.x,o.z,r)&&hypot(X-o.x,Z-o.z)<60&&linhaC(o.x,o.z,X,Z,r)){c.P=[[X,Z]];c.sem=c.parte=0}else{const q=c.q=pedeC(o.x,o.z,X,Z,r,g,(L,parte,d)=>{q.ok=1;c.P=L;c.d=d;c.parte=parte;const e=L.length?L[L.length-1]:[o.x,o.z];c.sem=parte?1:0;if(!parte&&hypot(e[0]-X,e[1]-Z)>.15&&hypot(e[0]-X,e[1]-Z)<4)L.push([X,Z,1]);if(!livreC(o.x,o.z,r)){const a=q.a;L.unshift([a[0],a[1],1])}})}}
 const L=c.P;if(!L)return null;
 while(L.length>1&&hypot(L[0][0]-o.x,L[0][1]-o.z)<ch)L.shift();if(L.length>1&&!L[0][2]&&!L[1][2]&&c.ve<0){c.ve=.22;if(linhaC(o.x,o.z,L[1][0],L[1][1],r))L.shift()}
 if(!L.length)return null;
 // empacou: refaz a conta; três vezes seguidas, desiste
 if((c.pr+=dt)>1.3){const d=c.px===undefined?9:hypot(o.x-c.px,o.z-c.pz);c.px=o.x;c.pz=o.z;c.pr=0;if(d<.3&&c.anda){c.tr=(c.tr||0)+1;c.novo=1;c.X=X;c.Z=Z}else c.tr=0}c.anda=0;return L[0]}
const fimC=o=>{if(o.cam_?.q)o.cam_.q.off=1;o.cam_=null};
// ---------- cavalo solto: vem ao apito contornando tudo. Só passa a água onde dá pé, ou pela ponte
const CVC={v:0,x:0,z:0,cand:null,av:0};
function longeC(c){// longe demais: aparece num ponto de onde consegue chegar, fora da vista
 const P=S.eu,k=CVC;if(!k.cand){k.cand=[];for(const d of [38,32,26])for(const a of [0,.5,-.5,1,-1,1.6,-1.6,2.3,-2.3]){const x=P.x+sin(CAM.yaw+PI+a)*d,z=P.z+cos(CAM.yaw+PI+a)*d;k.cand.push([x,z])}k.q=null}
 if(k.q)return;while(k.cand.length){const [x,z]=k.cand.shift(),e=livreC(x,z,.95)?[x,z]:null;if(!e)continue;k.q=pedeC(e[0],e[1],P.x,P.z,.8,1,(L,parte,d)=>{k.q=null;if(parte||d>110)return;k.cand=null;c.x=e[0];c.z=e[1];c.r=atan2(P.x-c.x,P.z-c.z);fimC(k);k.v=6;k.lg=0},9000);return}
 k.cand=null;k.lg=0;chama_=false;aviso('Seu cavalo não consegue chegar aqui.',3.5)}
function cavaloC(dt){const c=S.cav,P=S.eu,k=CVC;let alvo=0,da=0;if(!temCv()){vCav=0;return}
 if(chama_&&!SL&&!DEN){const d=hypot(c.x-P.x,c.z-P.z);k.x=c.x;k.z=c.z;if(d<3){chama_=false;fimC(k)}else if(d>70||k.lg){k.lg=1;longeC(c)}else{const t=rumoC(k,P.x,P.z,.8,{tol:2.5,g:1,dt,ch:1.5}),q=k.cam_;
   if(q.q?.ok&&!q.parte&&q.d>150&&d>45&&!q.vi){q.vi=1;k.lg=1;fimC(k)}
   else if(q.parte&&(!t||hypot(t[0]-c.x,t[1]-c.z)<1.6&&q.P.length<2)){fimC(k);if(d>12)k.lg=1;else{chama_=false;aviso('Seu cavalo está esperando perto de você.',3.5)}}
   else if(q.tr>2){k.lg=1;fimC(k)}
   else if(t){const [a,f]=desviaC(cv,c.x,c.z,atan2(t[0]-c.x,t[1]-c.z),.75,hypot(P.x-c.x,P.z-c.z)-2.6);da=wr(a-c.r);const D=hypot(t[0]-c.x,t[1]-c.z);alvo=min(9,d*1.1,q.P.length>1?2.4+D*1.1:9)*f*cl(1.15-abs(da)*.75,.16,1);q.anda=1}}}
 k.v+=cl(alvo-k.v,-dt*14,dt*7);if(k.v<.05)k.v=0;vCav=k.v;if(!k.v&&!alvo)return;c.r=wr(c.r+cl(da*4.5,-3.6,3.6)*dt);const x0=c.x,z0=c.z;c.x+=sin(c.r)*vCav*dt;c.z+=cos(c.r)*vCav*dt;bate(c,.7);separaC(c,cv,.75,dt);
 // sozinho não entra em água funda
 if(aguaC(c.x,c.z)>1&&(aguaC(x0,z0)<2||alt(c.x,c.z)<=alt(x0,z0))){c.x=x0;c.z=z0;k.v*=.5}}
// ---------- gente: anda até (X,Z) desviando. Devolve true se andou
function andaC(o,X,Z,v,r,dt,op){const t=rumoC(o,X,Z,r,{dt,...op});if(!t)return false;const D=hypot(t[0]-o.x,t[1]-o.z);if(D<.02)return false;const a0=atan2(t[0]-o.x,t[1]-o.z),[a,f]=t[2]?[a0,1]:desviaC(o.g,o.x,o.z,a0,r,hypot(X-o.x,Z-o.z)),p=min(D,v*f*dt),x=o.x,z=o.z;o.x+=sin(a)*p;o.z+=cos(a)*p;if(!t[2]){separaC(o,o.g,r,dt);bate(o,r*.92)}o.cam_.anda=1;o.dirC=a;o.vC=f<.3?0:v*f;return hypot(o.x-x,o.z-z)>p*.2}
// ---------- moradores iguais para todos: o destino sai do relógio da sala, e quem está mais tempo por perto diz onde cada um está
const horaC=()=>(S.dia+DDJ)*24+S.h,vezC=(i,p)=>floor(horaC()/p+i*.37),POVC=()=>[...FIEL,PADRE,FREI,...POBR,...AJUD,VELHO,GUA],pertoIg=(x,z)=>hypot(x-IGR.x,z-IGR.z)<110;
function donoC(){let b=JJ.on&&pertoIg(S.eu.x,S.eu.z)?{d:JJ.t0,id:JJ.id}:null;for(const p of JPS.values())if(p.e&&!p.e.o&&pertoIg(p.x??1e4,p.z??1e4)&&(!b||p.d<b.d||p.d===b.d&&p.id<b.id))b=p;return b}
let ypT=0;function mandaYp(dt){if(!JJ.on||!JPS.size||(ypT-=dt)>0)return;ypT=.9;const b=donoC();if(!b||b.id!==JJ.id)return;mandaJJ({k:'y',y:POVC().map(o=>o.sent||o.foge?0:[f2J(o.x),f2J(o.z)])})}
function recebeYp(p,o){if(!Array.isArray(o.y)||donoC()!==p)return;const t=performance.now();POVC().forEach((q,i)=>{const e=o.y[i];if(Array.isArray(e)&&Number.isFinite(e[0])&&Number.isFinite(e[1])&&pertoIg(e[0],e[1]))q.ypC={x:e[0],z:e[1],t}})}
// ficou longe de onde devia: apressa o passo até lá (ou aparece lá, se ninguém está olhando)
function acertaYp(o){const e=o.ypC;if(!e||o.sent||o.foge)return null;if(performance.now()-e.t>2500){o.ypC=null;return null}const d=hypot(e.x-o.x,e.z-o.z);if(d>14||d>2&&!o.g.visible){o.x=e.x;o.z=e.z;fimC(o);return null}if(d>2.6)o.ypL=1;if(d<.8)o.ypL=0;return o.ypL?e:null}
function caminhoT(dt){if((cgT-=dt)<0){cgT=90;zeraC()}agentesC();filaC();mandaYp(dt)}
