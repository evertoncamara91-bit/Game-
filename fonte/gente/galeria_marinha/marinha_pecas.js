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
const OR=LR.ORDEM;const i=OR.indexOf('pavios');OR.splice(i,0,'gravataN','gorjal','roseta','grilhao','chaves')})(typeof self!=='undefined'?self:globalThis);
