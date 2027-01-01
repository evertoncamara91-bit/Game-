// Peças do soldado da Marinha (01/01/2027, ESPERANDO O SIM DO DONO). Só a Marinha usa. Vem depois de lenda_pecas.js.
(function(G){const LR=G.LR,{H,PI,mi,cr,dt,nz,so}=LR.u,{sin,cos,abs}=Math,P=LR.PECAS,h=LR.h,{cano,aro}=h;
// placa de latão no peito, em meia-lua, com âncora
P.gorjal=(C,o={})=>{const k=C.k,g=.046,q=(u,j)=>C.sT(u,((j%20)+20)%20,g*k),n=j=>C.nT(6.4,((Math.round(j)%20)+20)%20),w=C.wU(6.4,0),S=[[7.35,-2.3,.012],[6.85,-1.9,.03],[6.45,-1.1,.046],[6.3,0,.056],[6.45,1.1,.046],[6.85,1.9,.03],[7.35,2.3,.012]];
 C.fita(S.map(([u,j,l])=>[q(u,j),n(j),l*k,w]),'metal',.007*k);
 const c=so(q(6.3,0),[0,0,1],.013*k),z=[0,0,1],p=(x,y)=>so(c,[x*k,y*k,0]);cano(C,[p(0,.018),p(0,-.017)],.0038*k,'base',w,5);cano(C,[p(-.01,.01),p(.01,.01)],.0028*k,'base',w,5);cano(C,[p(-.015,-.006),p(-.009,-.016),p(0,-.019),p(.009,-.016),p(.015,-.006)],.003*k,'base',w,5)};
// gravata preta curta, só na frente, por dentro da gola
P.gravataN=(C,o={})=>{const k=C.k,q=(u,j,g)=>C.sT(u,((j%20)+20)%20,g*k),w=C.wU(7.4,0);C.fita([-2.6,-1.3,0,1.3,2.6].map(j=>[q(7.75,j,.02),C.nT(7.4,((Math.round(j)%20)+20)%20),.034*k,w]),'base',.01*k);const p=q(7.5,0,.036);C.bola(p,[0,0,1],.022*k,w,'base',.8,7);for(const s of[1,-1])C.fita([p,so(p,[s*.014*k,-.03*k,.006*k]),so(p,[s*.022*k,-.064*k,.006*k])].map((c,i)=>[c,[s*.2,0,1],[.014,.026,.032][i]*k,w]),'base',.005*k)};
// roseta no chapéu
P.roseta=(C,o={})=>{const k=C.k,y=C.tes+.045*k,e=C.ext(C.tes,[C.CA]),[x,z]=C.oval(e,.95,.07*k),p=[x,y,z],n=nz([x,.02,z]),w=[['head',1,1]];C.bola(p,n,.034*k,w,'base',.35,10);C.bola(so(p,n,.007*k),n,.022*k,w,'det',.35,10);C.bola(so(p,n,.013*k),n,.01*k,w,'metal',.6,8)};
// grilhão: duas argolas de ferro e corrente. Na cintura, ou na mão esquerda quando vai prender
function grilhao(C,c,d,n,w,lado){const k=C.k;d=nz(d);n=nz(so(n,d,-dt(n,d)));const u=cr(n,d),R=.04*k,arg=(c,n,a0,a1)=>{const x=nz(cr([.3,1,.2],n)),y=cr(n,x);cano(C,Array.from({length:13},(_,i)=>{const a=a0+(a1-a0)*i/12;return so(so(c,x,cos(a)*R),y,sin(a)*R*1.12)}),.0085*k,'aco',w,6);C.caixa(so(c,x,R),n,y,.024*k,.028*k,.022*k,w,'aco2')};
 arg(c,n,0,2*PI);let p=so(c,d,R*1.1);for(let i=0;i<5;i++){p=so(p,d,.021*k);const m=i%2?n:u;cano(C,[[-1,0],[-.6,.8],[.6,.8],[1,0],[.6,-.8],[-.6,-.8],[-1,0]].map(([a,b])=>so(so(p,d,a*.016*k),m,b*.008*k)),.0035*k,'aco2',w,5)}
 const c2=so(so(p,d,R*1.2),u,(lado||0)*.02*k);arg(c2,nz(so(n,u,.5)),.0,2*PI)}
P.grilhao=(C,o={})=>{const k=C.k,A=LR.arma||{};if(A.naMao){const h0=C.J('hand.L'),d=nz(so(h0,C.J('forearm.L'),-1)),dd=C.M.ossos.find(b=>b.n==='dedos.L'),c=so(h0,d,dd?H(...so(dd.a,h0,-1))*.95:.075*k),F=nz(so([0,0,1],d,-d[2])),pf=nz(cr(F,d)),pa=pf[1]>0?-1:1,b=A.baixo||[0,-1,0];grilhao(C,so(so(c,pf,pa*.03*k),b,.03*k),b,F,[['hand.L',1,1]],1);return}
 const a=-.98,y=C.linhas[2]-.02*k,p=C.emVolta(y,a,.062*k);grilhao(C,p,[sin(a)*.3,-1,cos(a)*.3],[sin(a),0,cos(a)],C.wT(y-.06*k),1)};
// molho de chaves do outro lado do cinto
P.chaves=(C,o={})=>{const k=C.k,a=.66,y=C.linhas[2]-.005*k,p=C.emVolta(y,a,.05*k),n=[sin(a),0,cos(a)],w=C.wT(y),x=[cos(a),0,-sin(a)];cano(C,Array.from({length:9},(_,i)=>{const t=i/8*2*PI;return so(so(p,x,cos(t)*.022*k),[0,1,0],sin(t)*.022*k-.02*k)}),.0035*k,'metal',w,5);
 for(const[s,l]of[[-.3,.07],[.02,.085],[.32,.065]]){const d=nz(so(so([0,-1,0],x,s),n,.25)),q=so(so(p,[0,-.04*k,0]),n,abs(s)*.01*k),f=so(q,d,l*k);cano(C,[q,f],.0038*k,'metal2',w,5);C.caixa(so(so(f,d,-.008*k),x,.009*k),n,d,.016*k,.014*k,.004*k,w,'metal2')}};
// ---------- oficial de bordo
// chapéu de três bicos com plumas brancas deitadas por dentro da aba
P.tricOf=(C,o={})=>{const k=C.k,z=P.tricornio(C,o),e=z.aba(1)[4].p;h.pena(C,so(e,[-.004*k,-.05*k,-.02*k]),[[0,.01,0],[.006,.05,-.045],[.006,.072,-.105],[-.002,.078,-.175],[-.018,.066,-.245],[-.038,.035,-.305]],'pena','pena2')};
// dragonas de ouro: placa no ombro e franja de cordão
P.dragonas=(C,o={})=>{const k=C.k,T=[];for(const q of C.F)if(/^(casac|sobretudo|jaqueta)/.test(q.g)&&q.v.reduce((m,v)=>m+v.p[0],0)>0)for(let i=1;i<q.v.length-1;i++)T.push([q.v[0].p,q.v[i].p,q.v[i+1].p]);
 const S=C.J('upper_arm.L'),z0=S[2],topo=x=>{let y=-9;for(const[a,b,c]of T){const d=(b[2]-c[2])*(a[0]-c[0])+(c[0]-b[0])*(a[2]-c[2]);if(abs(d)<1e-9)continue;const u=((b[2]-c[2])*(x-c[0])+(c[0]-b[0])*(z0-c[2]))/d,w=((c[2]-a[2])*(x-c[0])+(a[0]-c[0])*(z0-c[2]))/d;if(u>=0&&w>=0&&u+w<=1)y=Math.max(y,u*a[1]+w*b[1]+(1-u-w)*c[1])}return y};
 const X=[-.05,-.015,.02,.055,.08].map(d=>S[0]+d*k).map(x=>[x,topo(x),z0]).filter(q=>q[1]>C.quei-.4*k),N=X.map((p,i)=>{const d=so(X[Math.min(X.length-1,i+1)],X[Math.max(0,i-1)],-1);return nz([-d[1],d[0],0])}),w=i=>i<2?C.wU(7.6,4):C.wB(.03+.02*i),n=X.length-1;
 C.par(()=>{C.fita(X.map((p,i)=>[so(p,N[i],.007*k),N[i],[.05,.058,.068,.08,.086][i]*k,w(i)]),'base',.014*k);const u=N[n],e=so(X[n],u,.008*k),d=nz([u[1],-u[0],0]),la=[0,0,1];C.bola(so(e,u,.004*k),u,.044*k,w(n),'det',.45,9);
 for(let i=0;i<9;i++){const t=(i-4)/4,p=so(so(e,la,t*.046*k),d,(.03-.014*t*t)*k),f=so(so(p,d,.032*k),[0,-1,0],.014*k),m=so(mi(p,f,.5),u,.006*k);cano(C,[p,m,f],.0068*k,i%2?'base':'det',w(n),5)}})};
// luneta de latão e couro: na mão esquerda com a arma puxada, ou enfiada na faixa
P.luneta=(C,o={})=>{const k=C.k,A=LR.arma||{};const tubo=(c,d,w)=>{d=nz(d);const q=t=>so(c,d,t*k);for(const[a,b,r,co]of[[-.13,-.03,.014,'metal'],[-.045,.05,.0185,'metal2'],[.035,.17,.0235,'base']])cano(C,[q(a),q((a+b)/2),q(b)],r*k,co,w,8);for(const[t,r]of[[-.132,.018],[-.04,.0215],[.04,.027],[.166,.028]])aro(C,q(t),d,r*k,.005*k,w,'metal',8);C.bola(q(.168),d,.021*k,w,'vidro',.2,8)};
 if(A.naMao){const h0=C.J('hand.L'),d=nz(so(h0,C.J('forearm.L'),-1)),dd=C.M.ossos.find(b=>b.n==='dedos.L'),c=so(h0,d,dd?H(...so(dd.a,h0,-1))*.92:.075*k),F=nz(so([0,0,1],d,-d[2])),pf=nz(cr(F,d)),pa=pf[1]>0?-1:1;tubo(so(so(c,pf,pa*.024*k),F,.03*k),F,[['hand.L',1,1]]);return}
 const a=-.6,y=C.linhas[2]-.01*k,p=C.emVolta(y,a,.05*k);tubo(p,[.45,-1,.1],C.wT(y))};
const OR=LR.ORDEM;const i=OR.indexOf('pavios');OR.splice(i,0,'gravataN','gorjal','dragonas','luneta','tricOf','roseta','grilhao','chaves')})(typeof self!=='undefined'?self:globalThis);
