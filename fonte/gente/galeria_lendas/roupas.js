// Guarda-roupa da época (1680 a 1720), peça por peça, preso aos mesmos ossos do corpo (corpo.js com liso:1).
// Cada ponto = {p:[x,y,z], w:[[osso, quanto segue o osso em vez do pai, parte]]}. Cada peça é feita por cima do que já está vestido.
(function(G){
const H=Math.hypot,PI=Math.PI,{sin,cos,abs,min,max,sqrt,atan2,sign,floor}=Math,lim=(v,a=0,b=1)=>min(b,max(a,v)),mix=(a,b,t)=>a+(b-a)*t,sua=t=>{t=lim(t);return t*t*(3-2*t)};
const so=(a,b,k=1)=>[a[0]+b[0]*k,a[1]+b[1]*k,a[2]+b[2]*k],mi=(a,b,t=.5)=>[0,1,2].map(i=>mix(a[i],b[i],t)),cr=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],dt=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],nz=a=>{const l=H(...a)||1;return a.map(x=>x/l)};
const COL=['hips','spine','spine-1','chest','chest-1','neck','head'];
// tabela por linha: valor contínuo entre linhas dadas
const tab=(T,u)=>{let i=0;while(i<T.length-2&&u>T[i+1][0])i++;const[a,x]=T[i],[b,y]=T[i+1];return mix(x,y,lim((u-a)/(b-a)))};
function abre(M,f,leve){
 const os=Object.fromEntries(M.ossos.map(o=>[o.n,o])),J=n=>os[n].a,F=[],C={M,f,F,leve,peca:'',J,some:[],cobre:[],grosso:0,arma:[],pinta:{},sola:0},k=M.X[M.grade[8][0]][1]/1.432;C.k=k;
 // ---------- costura
 const pt=(p,w)=>({p,w}),face=(c,...v)=>{F.push({c,v,g:C.peca})},esp=v=>v.map(x=>pt([-x.p[0],x.p[1],x.p[2]],x.w.map(([b,w,s])=>[b.replace(/\.[LR]$/,m=>m==='.L'?'.R':'.L'),w,s])));
 const quad=(c,a,b,d,e)=>{const l=(x,y)=>H(...so(x.p,y.p,-1)),z=(x,y)=>l(x,y)<1e-5;if(z(a,b)&&z(d,e)||z(a,e)&&z(b,d))return;if(z(a,b))return face(c,a,d,e);if(z(b,d))return face(c,a,b,e);if(z(d,e))return face(c,a,b,d);if(z(a,e))return face(c,a,b,d);face(c,a,b,d,e)};
 const liga=(A,B,c,o={})=>{const n=A.length;for(let i=0;i<n-(o.aberto?1:0);i++){if(o.pula&&o.pula(i))continue;const j=(i+1)%n;quad(typeof c==='function'?c(i):c,A[i],A[j],B[j],B[i])}},tubo=(R,c,o)=>{for(let i=0;i<R.length-1;i++)liga(R[i],R[i+1],typeof c==='function'?j=>c(i,j):c,o)},tampa=(A,c,dy=0)=>{const m=A.reduce((s,v)=>so(s,v.p,1/A.length),[0,0,0]);m[1]+=dy;const q=pt(m,A[0].w);A.forEach((v,i)=>face(c,v,A[(i+1)%A.length],q))};
 // espelha tudo que foi feito dentro de fn (lado esquerdo) para o direito
 const par=fn=>{const s=F.length;fn();const e=F.length;for(let i=s;i<e;i++)F.push({c:F[i].c,g:F[i].g,v:esp(F[i].v).reverse()})};
 // ---------- medidas do corpo, com o que já foi vestido
 const TR=[],BR=[],PR=[],CA=[],AR=[];for(const q of M.Q){const b=M.ossos[M.W[q.f[0]][0]].n,v=q.f.map(i=>M.X[i]);if(/^(hips|spine|chest|neck|shoulder)/.test(b))TR.push(v);if(/^(upper_arm|forearm)\.L/.test(b))BR.push(...v);if(/^(thigh|shin)/.test(b))PR.push(v);if(b==='head')CA.push(v)}
 const camada=(L,de)=>{for(let i=de;i<F.length;i++)if(!F[i].v.some(x=>/^(upper|fore)/.test(x.w[0][0])))L.push(F[i].v.map(x=>x.p))};
 const corte=(L,y)=>{let X=.02,a=-9,b=9;const u=p=>{X=max(X,abs(p[0]));a=max(a,p[2]);b=min(b,p[2])};for(const v of L)for(let i=0;i<v.length;i++){const p=v[i],q=v[(i+1)%v.length];if((p[1]-y)*(q[1]-y)<=0&&p[1]!==q[1])u(mi(p,q,(y-p[1])/(q[1]-p[1])))}return a<b?null:{X,a,b}};
 const ext=(y,L=[TR,PR])=>{let X=.02,a=-9,b=9;for(const l of L){const c=corte(l,y);if(c){X=max(X,c.X);a=max(a,c.a);b=min(b,c.b)}}return{X,a,b}};
 const oval=(e,an,d=0,n=2.25)=>{const z=(e.a+e.b)/2,R=(e.a-e.b)/2,r=(abs(sin(an)/(e.X+d))**n+abs(cos(an)/(R+d))**n)**(-1/n);return[sin(an)*r,z+cos(an)*r]};
 // até onde vai, de verdade, o que já está vestido naquela direção (o oval sozinho deixava canto de fora)
 const fatia=(L,y,so_)=>{const S=[];for(const l of L)for(const v of l){if(so_&&v.some(p=>p[0]<-.001))continue;const h=[];for(let i=0;i<v.length;i++){const p=v[i],q=v[(i+1)%v.length];if((p[1]-y)*(q[1]-y)<=0&&p[1]!==q[1])h.push(mi(p,q,(y-p[1])/(q[1]-p[1])))}if(h.length>1)S.push([h[0],h[1]])}return S},raio=(S,cx,cz,sx,cz_)=>{let m=0;for(const[a,b]of S){const ax=a[0]-cx,az=a[2]-cz,bx=b[0]-ax-cx,bz=b[2]-az-cz,D=sx*bz-cz_*bx;if(abs(D)<1e-9)continue;const t=(ax*bz-az*bx)/D,u=(ax*cz_-az*sx)/D;if(t>0&&u>=-.02&&u<=1.02)m=max(m,t)}return m};
 // ---------- pesos
 const linhas=M.grade.map(r=>M.X[r[0]][1]*.5+M.X[r[5]][1]*.5),VP=[-.12,0,.45,1.5,2.5,3.55,4,4,4.3,5.25],cad=v=>{const i=lim(Math.ceil(v-1e-6),0,6);return[[COL[i],i?lim(v-i+1):1,1]]};
 const wT=y=>{let i=0;while(i<8&&y>linhas[i+1])i++;return cad(max(0,mix(VP[i],VP[i+1],lim((y-linhas[i])/(linhas[i+1]-linhas[i])))))};
 const yq=J('thigh.L')[1],yj=J('shin.L')[1],yt=J('foot.L')[1];
 // saia: cada lado segue a sua perna, e o meio fica entre as duas
 const wS=(x,y,m=.92)=>{if(y>yq+.1*k)return wT(y);const t=lim((yq+.1*k-y)/(.3*k)),e=sua(.5+x/(.2*k)),r=t*m;return[['thigh.L',r,e],['thigh.R',r,1-e]].filter(q=>q[2]>.001)};
 // aba curta em volta do quadril: solta da cintura mais cedo, junto com a calça
 const wA=(x,y)=>{if(y>yq+.1*k)return wT(y);const r=sua((yq+.12*k-y)/(.24*k))*.95,e=sua(.5+x/(.1*k));return[['thigh.L',r,e],['thigh.R',r,1-e]].filter(q=>q[2]>.001)};
 const wP=y=>{if(y>yj+.05*k)return[['thigh.L',lim(.4+(yq+.05*k-y)/(.12*k)),1]];if(y>yj-.05*k)return[['shin.L',lim((yj+.05*k-y)/(.1*k)),1]];if(y>yt+.03*k)return[['shin.L',1,1]];return[['foot.L',lim(.35+(yt-y)/(.06*k)),1]]};
 // ---------- tronco: 20 colunas em volta (0 frente, 10 costas), linhas do próprio corpo
 const BASE=M.grade.map(r=>{const q=Array.from({length:10},(_,c)=>{const p=M.X[r[c<=5?c:10-c]];return[c<=5?p[0]:-p[0],p[1],p[2]]}),o=[];for(let i=0;i<10;i++){o.push(q[i]);const a=q[(i+9)%10],b=q[(i+1)%10],c=q[(i+2)%10];o.push([0,1,2].map(j=>(-a[j]+9*q[i][j]+9*b[j]-c[j])/16))}return o});
 const J20=[...Array(20).keys()],meio=j=>min(j,20-j);
 const BU=M.busto&&(()=>{const m=r=>r.reduce((s,i)=>so(s,M.X[i],1/r.length),[0,0,0]),b=m(M.busto[2]),a=m(M.busto[0]),R=H(...so(M.X[M.busto[0][7]],M.X[M.busto[0][3]],-1))/2;return{x:b[0],y:b[1],z:b[2],R:R*1.45,h:b[2]-a[2]+.02}})();if(BU)for(const j of[1,2,3,17,18,19])BASE[5][j][2]=BASE[5][j][2]*.4+(BASE[4][j][2]+BASE[6][j][2])*.3;
 const pT0=(u,j,d=0)=>{const i=min(8,max(0,floor(u))),t=u-i,p=mi(BASE[i][j],BASE[i+1][j],t),cz=mix((BASE[i][0][2]+BASE[i][10][2])/2,(BASE[i+1][0][2]+BASE[i+1][10][2])/2,t),n=nz([p[0],max(0,(u-6.2))*.09,p[2]-cz]);return so(p,n,d)},pT=(u,j,d=0)=>{const p=pT0(u,j,d);if(BU&&p[2]>0){const r=H((abs(p[0])-BU.x)/BU.R,(p[1]-BU.y)/BU.R);if(r<1){const q=sqrt(1-r*r),z=BU.z-BU.h+BU.h*lim(q*1.1)+d*.75;p[2]=max(p[2],z)}}return p};
 const wU=(u,j)=>{const i=min(8,max(0,floor(u))),m=meio(j),om=[0,0,0,0,0,.12,.5,.8,.25,0],s=mix(om[i],om[i+1],u-i)*(m>=4&&m<=6?1:m===3||m===7?.55:0);if(s>.02&&u>=5)return[[j<10?'shoulder.L':'shoulder.R',s,1]];return cad(max(0,mix(VP[i],VP[i+1],u-i)))};
 const FURO=[[7,4],[6.5,4],[6,4],[5.5,4],[5,4],[5,5],[5,6],[5.5,6],[6,6],[6.5,6],[7,6],[7,5]];
 // o: de, topo(m) = até onde sobe em cada coluna, d(u,m) = folga, cor(u,j), abre(m,u)=true não faz (abertura)
 function tronco(o){const L=[...new Set([...(o.linhas||[2,2.5,3,3.5,4,4.5]),5,5.5,6,6.5,7,7.35,7.7,8,8.4])].filter(u=>u>=o.de&&(!leve||u===o.de||u%1===0&&u!==3||u>8)).sort((a,b)=>a-b),pas=leve?2:1,tp=o.topo||(()=>8),dd=(u,m)=>typeof o.d==='function'?o.d(u,m):o.d;
  const R=L.map(u=>J20.map(j=>{const m=meio(j),U=min(u,tp(m,j)),e=dd(U,m),q=pT(U,j,e);if(o.dobra)q[2]+=0;return pt(q,wU(U,j))}));
  for(let i=0;i<R.length-1;i++)for(let j=0;j<20;j+=pas){const n=(j+pas)%20,m=min(meio(j),meio(n)),u=L[i],mm=max(meio(j),meio(n));if(m>=4&&mm<=6&&u>=5&&u<7)continue;if(o.abre&&o.abre(m,u,j)||o.oco&&mm>=4&&u>=4.5&&u<7)continue;quad(typeof o.cor==='function'?o.cor(u,j,m):o.cor||'base',R[i][j],R[i][n],R[i+1][n],R[i+1][j])}
  const furo=FURO.map(([u,j])=>pt(pT(u,j,dd(u,j)),wU(u,j)));const gola=J20.map(j=>{const m=meio(j),U=tp(m,j);return pt(pT(U,j,dd(U,m)),wU(U,j))});
  return{R,L,furo,gola,base:R[0],d:dd}}
 // beirada grossa: a borda vira para dentro
 const debrum=(A,c,e=.014,dy=-.01,o)=>{const m=A.reduce((s,v)=>so(s,v.p,1/A.length),[0,0,0]);const B=A.map(v=>{const n=nz([m[0]-v.p[0],0,m[2]-v.p[2]]);return pt(so(so(v.p,n,e),[0,dy,0]),v.w)});liga(A,B,c,o);return B},debruF=(A,c,e=.016)=>{const m=A.reduce((s,v)=>so(s,v.p,1/A.length),[0,0,0]);const B=A.map(v=>pt(so(v.p,nz(so(m,v.p,-1)),e),v.w));liga(A,B,c);return B};
 // anel deitado em volta do corpo na altura y; os ângulos acompanham as 20 colunas
 const AN=J20.map(j=>{const m=meio(j),a=[0,.24,.5,.82,1.2,1.62,2.02,2.34,2.62,2.89,PI][m];return j<=10?a:-a}),abAn=(a,m,ab)=>ab==null||m>4||!m?a:sign(a)*(ab+(abs(a)-.24)*(1.62-ab)/(1.62-.24));
 const anel=(y,d,o={})=>{const e=o.e||ext(y,o.L),FA=o.e?null:fatia([TR,PR,AR],y);return AN.map((a0,j)=>{const m=meio(j),a=abAn(a0,m,o.ab),D=typeof d==='function'?d(m,j):d,[x0,z0]=oval(e,a,0,o.n||2.25),cz=(e.a+e.b)/2,q=H(x0,z0-cz),ux=x0/q,uz=(z0-cz)/q,R=max(q,FA?raio(FA,0,cz,ux,uz):0)+D,x=ux*R,z=cz+uz*R;return pt([x,y+(o.dy?o.dy(m,j):0),z],(o.w||wA)(x,y))})};
 // ---------- pano que nasce da própria malha do corpo: calça sem emenda, com a dobra do joelho e o peso das pernas iguais aos do corpo
 const doCorpo=(serve,d,cor)=>{const N=new Map,S=[],ed=new Map;for(const q of M.Q){const b=M.ossos[M.W[q.f[0]][0]].n,c=q.f.reduce((s,i)=>so(s,M.X[i],1/q.f.length),[0,0,0]);if(!serve(q,c,b))continue;S.push([q,c]);const X=q.f.map(i=>M.X[i]),n=nz(X.length>3?cr(so(X[2],X[0],-1),so(X[3],X[1],-1)):cr(so(X[1],X[0],-1),so(X[2],X[0],-1)));q.f.forEach((i,j)=>{N.set(i,so(N.get(i)||[0,0,0],n));const e=q.f[(j+1)%q.f.length],k=min(i,e)+'_'+max(i,e);ed.has(k)?ed.set(k,null):ed.set(k,[i,e])})}
  const V=new Map;for(const[i,n]of N){const p=M.X[i],m=nz([n[0],n[1]*.35,n[2]]),q=so(p,m,d(p,m)*k);if(abs(p[0])<1e-4)q[0]=0;else if(sign(q[0])!==sign(p[0])||abs(q[0])<.005)q[0]=sign(p[0])*.005;const[b,w]=M.W[i];V.set(i,pt(q,[[M.ossos[b].n,w,1]]))}const s0=F.length;for(const[q,c]of S)face(typeof cor==='function'?cor(q,c):cor,...q.f.map(i=>V.get(i)));for(let i=s0;i<F.length;i++)PR.push(F[i].v.map(v=>v.p));
  // beiradas em volta de cada abertura, na ordem
  const vai=new Map;for(const e of ed.values())if(e)vai.set(e[1],e[0]);const L=[];while(vai.size){const a=[...vai.keys()][0],l=[];let i=a;while(vai.has(i)){l.push(V.get(i));const n=vai.get(i);vai.delete(i);i=n}L.push(l)}return L};
 // ---------- manga: 12 lados. fim 0..1 do ombro ao pulso
 const S=J('upper_arm.L'),E=J('forearm.L'),P=J('hand.L'),l1=H(...so(E,S,-1)),l2=H(...so(P,E,-1)),d1=nz(so(E,S,-1)),d2=nz(so(P,E,-1)),lt=l1+l2;
 const eixo=t=>{const s=t*lt;return s<l1?[so(S,d1,s),d1]:[so(E,d2,s-l1),d2]},rB=t=>{const[c,d]=eixo(t);let r=0;for(const p of BR){const v=so(p,c,-1),h=dt(v,d);if(abs(h)<.035*k)r=max(r,H(...so(v,d,-h)))}return r||.045*k},rL=t=>(rB(max(0,t-.07))+rB(t)*2+rB(min(1,t+.07)))/4,wB=t=>{const s=t*lt,e=(s-l1)/(.09*k)+.5;return e<=0?[['upper_arm.L',lim(.45+s/(.1*k)),1]]:[['forearm.L',lim(e),1]]};
 const aB=(t,r,o={})=>{const[c,d]=eixo(t),D=nz(mi(d1,d2,lim((t*lt-l1)/(.08*k)+.5))),F0=nz(so([0,0,1],D,-D[2])),U=cr(F0,D),w=o.w||wB(t);return Array.from({length:o.n||12},(_,i)=>{const n=o.n||12,a=(i+1)*2*PI/n,R=(typeof r==='function'?r(i):r);return pt(so(so(c,U,cos(a)*R),F0,sin(a)*R),w)})};
 // folga: [[t, folga]]; dobras: tamanho da ruga
 function manga(furo,o){const T=(o.T||[.13,.27,.4,.5,.58,.7,.82,.92]).filter((t,i)=>t<o.fim-.045&&(!leve||i%2)).concat(o.fim),BS=T.map(t=>rL(t)),R=[furo];T.forEach((t,n)=>{const g=tab(o.folga,t);R.push(aB(t,()=>BS[n]+g*k))});tubo(o.oco?R.slice(2):R,o.cor||'base');const u=R[R.length-1];for(const q of R.slice(1))BR.push(...q.map(v=>v.p));if(!o.solta)debruF(u,o.dentro||'sombra',.02*k);return u}
 const punho=(t0,t1,g0,g1,c,o={})=>{const n=o.n||12,a=aB(t0,rB(t0)+g0*k*.4,{n}),b=aB(t0,rB(t0)+g0*k,{n}),e=aB(t1,rB(t1)+g1*k,{n}),i=aB(t1,rB(t1)+g1*k*.35,{n});tubo([a,b,e,i],c);BR.push(...b.map(v=>v.p),...e.map(v=>v.p));return e};
 // ---------- detalhes
 // leve = de longe: sem botão, cordão, laço e pesponto
 const bola=(p,n,r,w,c,h=.5,s=6)=>{if(leve)return;n=nz(n);const a=nz(cr(n,abs(n[1])>.9?[1,0,0]:[0,1,0])),b=cr(n,a),an=(R,l,g=0)=>Array.from({length:s},(_,i)=>{const t=(i+g)*2*PI/s;return pt(so(so(so(p,a,cos(t)*R),b,sin(t)*R),n,l),w)}),A=an(r,-r*.3),B=an(r,r*h*.6),D=an(r*.55,r*h);tubo([A,B,D],c);face(c,...D)};
 const caixa=(p,n,up,la,al,g,w,c,o={})=>{n=nz(n);const U=nz(so(up,n,-dt(up,n))),X=cr(U,n),k2=o.b??1,L=[[-1,1],[1,1],[k2,-1],[-k2,-1]],A=L.map(([x,y])=>pt(so(so(p,X,x*la/2),U,y*al/2),w)),B=A.map(v=>pt(so(v.p,n,g),v.w));face(c,...B);liga(A,B,c)};
 // fita chata: caminho [[p,normal,largura,peso]], com grossura
 const fita=(L,c,g=.006,o={})=>{if(leve&&c!=='base')return[];const n=L.length,sec=L.map(([p,nn,la,w],i)=>{const t=o.t?o.t:nz(so(L[min(n-1,i+1)][0],L[max(0,i-1)][0],-1)),N=nz(so(nn,t,-dt(nn,t))),s=cr(t,N);return[[1,1],[1,0],[-1,0],[-1,1]].map(([x,y])=>pt(so(so(p,s,x*la/2),N,y*g),w))});tubo(sec,c);face(c,...sec[0]);face(c,...sec[n-1]);return sec};
 // ponto da superfície do tronco na coluna j (pode ser quebrada) e linha u
 const sT=(u,j,d)=>{const a=floor(j),t=j-a,A=pT(u,(a+20)%20,d),B=pT(u,(a+21)%20,d);return mi(A,B,t)},nT=(u,j)=>{const a=sT(u,j,0),b=sT(u,j,.05);return nz(so(b,a,-1))};
 // ponto na frente de um anel qualquer (y, ângulo) por cima de tudo que já foi vestido
 const sY=(y,a,d,o={})=>{const[x,z]=oval(o.e||ext(y,o.L),a,0,o.n||2.25);return[x+sin(a)*d,y,z+cos(a)*d]};
 // ponto do tronco (linha u, coluna j) por cima de TUDO que já está vestido: correia nunca entra no casaco
 const fatC=new Map,porCima=(u,j,d)=>{const J=(j+20)%20,p=sT(u,J,0),k0=TR.length+'_'+p[1].toFixed(3);if(u>6.4)return sT(u,J,d+C.grosso+.012*k);let S=fatC.get(k0);if(!S)fatC.set(k0,S=fatia([TR],p[1]));const e=[p[0],p[2]+.02],l=H(...e)||1,x=e[0]/l,z=e[1]/l,r=max(l,raio(S,0,-.02,x,z))+d;return[x*r,p[1],-.02+z*r]};
 // idem em volta do quadril: altura y e ângulo
 const emVolta=(y,a,d)=>{const x=sin(a),z=cos(a),r=raio(fatia([TR,PR],y),0,-.01,x,z)+d;return[x*r,y,-.01+z*r]};
 // ---------- perna: 10 lados
 const Q=J('thigh.L'),jo=J('shin.L'),to=J('foot.L'),cP=y=>y>jo[1]?mi(jo,Q,(y-jo[1])/(Q[1]-jo[1])):mi(to,jo,(y-to[1])/(jo[1]-to[1])),extP=y=>{let a=9,b=-9,c=9,d=-9;const u=p=>{a=min(a,p[0]);b=max(b,p[0]);c=min(c,p[2]);d=max(d,p[2])};for(const v of PR){if(v[0][0]<0&&v[1][0]<=0)continue;for(let i=0;i<v.length;i++){const p=v[i],q=v[(i+1)%v.length];if((p[1]-y)*(q[1]-y)<=0&&p[1]!==q[1])u(mi(p,q,(y-p[1])/(q[1]-p[1])))}}if(b<a){const c0=cP(y);return{x:c0[0],z:c0[2],X:.05*k,Z:.05*k}}return{x:(a+b)/2,z:(c+d)/2,X:(b-a)/2,Z:(d-c)/2}};
 const aP=(y,d,o={})=>{const e=extP(min(y,yq-.03*k)),FA=o.w?null:fatia([PR],min(y,yq-.03*k),1),n=o.n||12,w=o.w||wP(y);return Array.from({length:n},(_,i)=>{const a=i*2*PI/n,D=(typeof d==='function'?d(i):d)*k;const x0=sin(a)*e.X,z0=cos(a)*e.Z,q=H(x0,z0),R=max(q,FA?min(q*1.3,raio(FA,e.x,e.z,x0/q,z0/q)):0)+D;return pt([max(o.meio??.004,e.x+x0/q*R),y+(o.dy?o.dy(i):0),e.z+z0/q*R],w)})};
 // ---------- cabeça
 const cab=(y,d,o={})=>{const e=o.e||ext(y,[CA]),n=o.n||16;return Array.from({length:n},(_,i)=>{const a=i*2*PI/n,D=(typeof d==='function'?d(i,a):d)*k,[x,z]=oval(e,a,0,o.p||2.3);return pt([x+sin(a)*D,y+(o.dy?o.dy(i,a)*k:0),z+cos(a)*D],[['head',1,1]])})};
 let topo=0,quei=9;for(const v of CA)for(const p of v){topo=max(topo,p[1]);quei=min(quei,p[1])}let tes=0;for(const q of M.Q)if(q.r==='testa')for(const i of q.f)tes=max(tes,M.X[i][1]);let sob=9;for(const q of M.Q)if(q.r==='sobrancelha')for(const i of q.f)sob=min(sob,M.X[i][1]);
 return Object.assign(C,{wA,porCima,emVolta,AR,doCorpo,caixa,abAn,BU,pt,face,quad,liga,tubo,tampa,par,esp,camada,TR,PR,BR,CA,ext,oval,wT,wS,wP,tronco,debrum,debruF,anel,manga,punho,aB,rB,wB,eixo,bola,fita,sT,nT,sY,aP,extP,cab,pT,wU,AN,J20,meio,linhas,yq,yj,yt,topo,quei,tes,sob,l1,l2,lt})}
G.LR={abre,PECAS:{},u:{H,PI,lim,mix,sua,so,mi,cr,dt,nz,tab,cad:0}};if(typeof module!=='undefined')module.exports=G.LR})(typeof self!=='undefined'?self:globalThis);
