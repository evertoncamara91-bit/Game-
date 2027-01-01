// ===================== EMPUNHO (31/12/2026, aprovado pelo dono no "Campo de tiro"): corpo armado =====================
// A arma tem o lugar dela em cada situação (baixa ao correr, mirando, em guarda, no golpe, guardada) e as MÃOS vão até ela.
// Mirando ou em guarda, as pernas são feitas na hora: o pé apoiado anda junto com o chão, para qualquer lado (nunca patina).
// Contas no espaço do corpo: frente = +z, esquerda dele = +x. Arma de fogo: cano = +z. Lâmina: ponta = +y, fio = +z.
const ARN=(()=>{const {qm,qv,ql}=LP,I=IXA,su=t=>t*t*(3-2*t),so=(a,b,k=1)=>[a[0]+b[0]*k,a[1]+b[1]*k,a[2]+b[2]*k],pt=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cr=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],nz=a=>{const l=hypot(...a)||1;return[a[0]/l,a[1]/l,a[2]/l]},ml=(a,b,t)=>[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t],iv=q=>[-q[0],-q[1],-q[2],q[3]],ex=(x,y,z,g)=>{const s=sin(g/2);return[x*s,y*s,z*s,cos(g/2)]},Ry=g=>ex(0,1,0,g),Rx=g=>ex(1,0,0,g),Rz=g=>ex(0,0,1,g);
function base(x,y,z){const a=x[0],b=x[1],c=x[2],d=y[0],e=y[1],f=y[2],g=z[0],h=z[1],i=z[2],t=a+e+i;let s;if(t>0){s=.5/Math.sqrt(t+1);return[(f-h)*s,(g-c)*s,(b-d)*s,.25/s]}if(a>e&&a>i){s=2*Math.sqrt(1+a-e-i);return[.25*s,(d+b)/s,(g+c)/s,(f-h)/s]}if(e>i){s=2*Math.sqrt(1+e-a-i);return[(d+b)/s,.25*s,(h+f)/s,(g-c)/s]}s=2*Math.sqrt(1+i-a-e);return[(g+c)/s,(h+f)/s,.25*s,(b-d)/s]}
const olha=(d,u=[0,1,0])=>{const z=nz(d),x=nz(cr(u,z));return base(x,cr(z,x),z)},par=(a,b)=>{const x=nz(a),z=nz(cr(x,b));return base(x,cr(z,x),z)},leva=(a,b,A,B)=>qm(par(A,B),iv(par(a,b))),lam=(b,e)=>leva([0,1,0],[0,0,1],b,e);
// armas de fogo: cano, onde a esquerda segura, altura do olho acima do punho, tipo de ferrolho
const FG={revolver:{c:1,rec:.42,olho:-.118},carabina:{fr:.36,ba:.006,rec:.15,olho:-.142},espingarda:{fr:.235,ba:.002,rec:.20,olho:-.165},precisao:{fr:.38,ba:.006,rec:.16,olho:-.152}};
const MD={c:{g:[0,-.062,-.028],f:nz([.06,-.30,.95]),p:[1,0,0]},l:{g:[0,-.04,-.10],f:nz([.18,-.52,.84]),p:nz([1,.12,0])}},ME={c:{g:[.012,-.085,.012],f:nz([-.42,-.28,.86]),p:nz([-.9,.28,-.3])},l:{f:nz([-.62,.12,.77]),p:nz([-.12,1,0])}};
const punho=(f,p,g)=>so(so(g,f,-.088),p,-.032),RF={R:nz([-1,-1,0]),L:nz([1,-1,0])},RP={R:nz([1,-1,0]),L:nz([-1,-1,0])},ESQ=[-1.85,.15,.5,.62];
// golpes: lugar do punho (a partir do meio do peito), ponta, fio, giro do tronco, inclinação, passo à frente
const L_=(p,b,e,tw,inc,lu)=>({p,q:lam(nz(b),nz(e)),tw,inc,lu});
const G1=L_([-.25,-.13,.33],[.10,.80,.58],[.1,-.55,.82],-.30,.05,.15),G2=L_([.0,-.20,.29],[-.42,.80,.36],[.1,-.35,.9],-.30,.05,.15);
const CORTE=[// 0: da direita alta para a esquerda baixa
 [L_([-.38,.33,-.02],[-.30,.55,-.78],[-.15,.80,.52],-.75,-.06,-.15),L_([-.06,.08,.49],[.25,.22,.93],[.75,-.6,-.05],.30,.16,1),L_([.22,-.14,.33],[.88,-.40,.22],[.2,-.5,-.85],.62,.20,.9)],
 // 1: volta, da esquerda para a direita
 [L_([.14,.14,.22],[.72,.58,-.38],[.35,.1,.93],.60,-.02,.35),L_([-.05,.06,.49],[-.15,.20,.96],[-.9,-.3,-.1],-.15,.14,1),L_([-.43,-.05,.24],[-.93,-.25,.08],[0,-.35,-.9],-.62,.12,.8)],
 // 2: estocada
 [L_([-.34,.00,.02],[.12,.10,.98],[0,-.98,.12],-.65,.0,-.2),L_([-.07,.08,.57],[.03,.02,1],[0,-1,.02],.55,.16,1.25),L_([-.07,.07,.55],[.03,.02,1],[0,-1,.02],.55,.16,1.2)],
 // 3: duas mãos, de cima para baixo
 [L_([-.06,.40,.02],[-.18,.42,-.89],[0,.9,.42],-.28,-.20,-.1),L_([-.02,.02,.45],[0,.30,.95],[0,-.95,.30],.12,.34,1),L_([.02,-.34,.36],[.06,-.50,.86],[0,-.86,-.50],.16,.52,1.05)],
 // 4: duas mãos, de lado
 [L_([-.30,.12,.06],[-.62,.48,-.62],[-.5,.3,.8],-.80,-.05,-.1),L_([-.02,-.02,.42],[0,.10,.99],[.97,-.2,0],.25,.16,1),L_([.24,-.10,.28],[.90,-.10,.30],[.3,-.2,-.93],.75,.18,.9)]];
const misL=(a,b,t)=>({p:ml(a.p,b.p,t),q:ql(a.q,b.q,t),tw:lerp(a.tw,b.tw,t),inc:lerp(a.inc,b.inc,t),lu:lerp(a.lu,b.lu,t)});
// s de 0 a 1; a lâmina passa pelo meio em .46, que é quando o jogo conta o golpe
const golpeL=(n,s,g)=>{const K=CORTE[n];return s<.28?misL(g,K[0],su(s/.28)):s<.46?misL(K[0],K[1],((s-.28)/.18)**1.7):s<.62?misL(K[1],K[2],1-(1-(s-.46)/.16)**1.6):misL(K[2],g,su((s-.62)/.38))};
function braco(a,q,p,s,T,qh,K,w,fe){if(w<=.001)return;const {la,lb,J}=a.M,A=I['upper_arm.'+s],b=I['forearm.'+s],h=I['hand.'+s],j=i=>[J[i*3],J[i*3+1],J[i*3+2]],o=p[A],v=so(T,o,-1),D=cl(hypot(...v),abs(la-lb)+.03,(la+lb)*.995),d=nz(v),k=nz(so(K,d,-pt(K,d))),c=cl((la*la+D*D-lb*lb)/(2*la*D),-1,1),e=so(so(o,d,la*c),k,la*Math.sqrt(1-c*c)),f=so(o,d,D),r1=nz(so(j(b),j(A),-1)),r2=nz(so(j(h),j(b),-1)),tz=[0,0,-1],qa=leva(r1,tz,so(e,o,-1),k);let qb=leva(r2,tz,so(f,e,-1),k);
 const rl=qm(iv(qb),qh),x=pt(rl,r2),l=hypot(x,rl[3])||1;qb=qm(qb,ql([0,0,0,1],[r2[0]*x/l,r2[1]*x/l,r2[2]*x/l,rl[3]/l],.5));q[A]=ql(q[A],qa,w);q[b]=ql(q[b],qb,w);q[h]=ql(q[h],qh,w);
 const n=s==='L'?-1:1,D1=I['dedos.'+s],D2=I['dedos2.'+s],PO=I['polegar.'+s];q[D1]=ql(q[D1],qm(q[h],Rz(n*fe*1.45)),w);q[D2]=ql(q[D2],qm(q[D1],Rz(n*fe*1.7)),w);q[PO]=ql(q[PO],qm(q[h],ex(0,-S2*n,-S2,n*fe*.6)),w);for(const i of[b,h,D1,D2,PO]){const m=PAA[i];p[i]=so(p[m],qv(q[m],so(j(i),j(m),-1)))}}
function perna(a,q,p,n,t,w){const J=a.M.J,j=i=>[J[i*3],J[i*3+1],J[i*3+2]],A=I['thigh.'+n],b=I['shin.'+n],h=I['foot.'+n],e_=I['toe.'+n],r1=so(j(b),j(A),-1),r2=so(j(h),j(b),-1),la=hypot(...r1),lb=hypot(...r2),o=p[A]=so(p[0],qv(q[0],so(j(A),j(0),-1))),v=so(t.T,o,-1),D=cl(hypot(...v),.2,(la+lb)*.997),d=nz(v),k=nz(so(t.k,d,-pt(t.k,d))),c=cl((la*la+D*D-lb*lb)/(2*la*D),-1,1),e=so(so(o,d,la*c),k,la*Math.sqrt(1-c*c)),f=so(o,d,D);
 q[A]=ql(q[A],leva(r1,[0,0,1],so(e,o,-1),k),w);q[b]=ql(q[b],leva(r2,[0,0,1],so(f,e,-1),k),w);q[h]=ql(q[h],t.q,w);q[e_]=ql(q[e_],t.q,w);for(const i of[b,h,e_]){const m=PAA[i];p[i]=so(p[m],qv(q[m],so(j(i),j(m),-1)))}}
// e: {k arma, mira 0..1, yaw/pit (a partir do corpo), v, dir (a partir do corpo), cor corrida 0..1, rec 0..1 ou -1, lev, gt, gs, alvo ponto ou null, so: só as pernas}
function poe(a,e,dt){const M=a.M,J=M.J,R=a.ar||={g:0,f:0,w:0,co:0,vc:0,gd:1,k:'',pe:null},rot=a.o.g.rotation.y,fg=FG[e.k],br=!fg&&!e.so,du=br&&ARMA[e.k]?.duas,cu=fg?.c,k_=(J[I['upper_arm.L']*3+1]||1.32)/1.32,am=su(e.mira),v=e.v,dm=e.dir,yaw=e.yaw,pit=e.pit;
 const q=[],p=[],j=i=>[J[i*3],J[i*3+1],J[i*3+2]];for(let i=0;i<NOA;i++){q.push([a.G[i*4],a.G[i*4+1],a.G[i*4+2],a.G[i*4+3]]);p.push([a.P[i*3],a.P[i*3+1],a.P[i*3+2]])}const q0=q.map(x=>x);
 if(R.k!==e.k){R.k=e.k;R.gd=1}R.w=min(1,R.w+dt*6);R.gd=max(0,R.gd-dt/.28);R.t=(R.t||0)+dt;
 // ---- pernas
 const r=wr(dm-yaw),ab=abs(r),livre=e.mira<=.3,anda=v>.12;let H=0;
 if(e.agacha>.4)H=0;else if(anda){if(!livre){R.tr=R.tr?ab>1.75:ab>2.05;const kk=cu||br&&!du||e.so?.5:r>0?.34:.62;H=R.tr?yaw-(PI-ab)*(r>0?1:-1)*.5:ab<.6?dm:yaw+r*lerp(1,kk,cl((ab-.6)/.7))}else{R.tr=false;H=0}R.vi=false}
 else{const pe=wr((R.pe??rot)-rot),al=livre?0:yaw+(cu?-.2:br?-.32:-.45),df=wr(al-pe);R.vi=abs(df)>(R.vi?.05:.7);H=R.vi?pe+cl(df,-dt*4.5,dt*4.5):pe}
 {const pe=wr((R.pe??rot+H)-rot);H=wr(pe+cl(wr(H-pe),-dt*7,dt*7));R.pe=wr(H+rot)}
 const faz=e.agacha>.3?0:R.vi||!livre&&(anda||br)?1:0;R.g=cl(R.g+(faz?dt:-dt)*5.5);const gp=su(R.g),APO=lerp(.56,.38,cl((v-1.7)/1.6)),S_=lerp(.60,.74,cl((v-1.7)/2)),cic=R.vi?.62:min(.95,S_/(max(.1,v)*APO));if(gp>.02&&(anda||R.vi))R.f=(R.f+dt/cic)%1;else if(!gp)R.f=((a.fs||0)-(a.cor?.467:a.o.per.sx?.517:0)+2)%1;if(gp>.5&&anda)a.fs=(R.f+(a.o.per.sx?.517:0))%1;
 const F=R.f*2*PI,mv=R.vi?0:v,mc=cl(mv/1.2),bal=anda?sin(F):0,pul=anda?cos(2*F):0,cor=e.cor||0,qH=Ry(H);
 // golpe de lâmina
 let gl=null;if(br){const G0=du?G2:G1;gl=e.gs>0?golpeL(du?e.gt===3?3:4:cl(e.gt,0,2),e.gs,G0):{...G0,p:so(G0.p,[0,sin(R.t*2.1)*.008+pul*.008,0])}}const lu=gl?gl.lu*am:0;
 if(H||gp){const g=(i,x)=>{q[i]=qm(x,q[i])};if(H){for(let i=0;i<NOA;i++)g(i,qH);p[0]=qv(qH,p[0])}}
 const pas={};if(gp>0){const md=[sin(dm),0,cos(dm)],A_=mv*APO*cic/2,rel=wr(dm-H),fr=cos(rel)*mc,pst=br?1-mc:0;for(const n of['L','R']){const s=n==='L'?1:-1,u=(R.f+(s<0?.5:0))%1,ap=u<APO,x=ap?u/APO:(u-APO)/(1-APO),par_=!anda&&!R.vi,lg=ap?lerp(A_,-A_,x):lerp(-A_,A_,su(x)),fy=H+(R.tr?wr(rel+PI):rel)*.28*mc+(s>0?.10:-.10-pst*.55),tr_=.55*max(.35,abs(fr))*mc;let pf=par_?0:ap?(x<.16?-.22*fr*(1-x/.16):x>.62?tr_*su((x-.62)/.38):0):lerp(tr_,-.22*fr,su(x)),sb=par_||ap?0:sin(x*PI)*lerp(.07,.13,cl(mv/2));if(pst&&s<0)pf+=max(0,lu)*.5*pst;
   const cn=so(so(qv(qH,[s*(.115+pst*.025)*k_,0,(s*.03*(1-mc)+s*.14*pst+(s>0?max(0,lu)*.10*pst:0))*k_]),md,lg),[0,0,0]),qf=qm(Ry(fy),Rx(pf)),pv=pf>0?[0,-.107*k_,.188*k_]:[0,-.124*k_,-.055*k_],b=so(cn,qv(Ry(fy),pv));b[1]=J[I['foot.L']*3+1]+pv[1]+sb;pas[n]={T:so(b,qv(qf,pv),-1),q:qf,k:qv(Ry((H+fy)/2),[s*.12,0,1])}}
  const c=so(qv(qH,[(anda?sin(F)*.022:0)*k_,0,(.012+lu*.11)*k_]),[0,M.hip-(.046+pst*.035+max(0,lu)*.055+(APO<.5?.01:0))*k_+cos(2*F)*.012*mc,0]);p[0]=ml(p[0],c,gp);q[0]=ql(q[0],qm(qm(qH,Ry(cos(F)*.09*mc*cos(rel)+(gl?gl.tw*.35*am:0))),qm(Rx(.07),Rz(sin(F)*.045*(anda?1:0)))),gp)}
 const pos=(i0=1)=>{for(let i=i0;i<NOA;i++){const m=PAA[i];p[i]=so(p[m],qv(q[m],so(j(i),j(m),-1)))}};
 // ---- tronco e cabeça
 if(!e.so){for(let n=Math.ceil(min(dt,.12)/.006),h=min(dt,.12)/n;n-->0;)R.co+=(R.vc-=(R.co*420+R.vc*30)*h)*h;/* passos curtos: o mesmo tranco a 30 ou 60 quadros */if(!(abs(R.co)<3))R.co=R.vc=0;const rc=max(0,R.co),bl=gl?gl.tw:cu?-.40:lerp(-.62,-.36,gp*cl(wr(H-yaw)*2)),mi=qm(Ry(yaw+bl),Rx(-pit*(gl?.35:.72)+(gl?gl.inc:cu?.06:.10)-rc*(cu?.10:.16))),leve=cu||br&&!du,bx=qm(Ry(H+(leve?0:-.20)+bal*.07),Rx(lerp(.05,.25,cor)+(e.agacha||0)*.16)),rp=[.22,.5,.8,1],loc={};
  for(let i=1;i<NOA;i++)loc[i]=qm(iv(q[PAA[i]]),q[i]);['spine','spine-1','chest','chest-1'].forEach((n,x)=>{const i=I[n];if(gp)q[i]=qm(q[PAA[i]],ql(loc[i],[0,0,0,1],gp*.5));let g=ql(q[i],bx,(leve?.35:.62)*rp[x]*(1-am));q[i]=ql(g,mi,am*rp[x])});
  const cab=qm(qm(Ry(lerp(H,yaw,am)),Rx(lerp(.05+cor*.03,-pit+(gl?.02:cu?.05:.13),am))),Rz(am*(gl?0:cu?.05:.20)));q[I.head]=ql(q[I.head],cab,lerp(.75,1,am));q[I.neck]=ql(q[I['chest-1']],q[I.head],leve?.5:.4);for(const s of['L','R'])for(const b of['shoulder','upper_arm','forearm','hand','dedos','dedos2','polegar']){const i=I[b+'.'+s];q[i]=qm(q[PAA[i]],loc[i])}
  const om=(s,k)=>{const i=I['shoulder.'+s],d=s==='L'?1:-1;q[i]=qm(q[I['chest-1']],qm(Ry(-d*k),Rz(d*.10*am)))};if(gl){om('R',lerp(0,cl(.05+gl.p[2]*.6,0,.36),am));om('L',lerp(du?.25:0,du?cl(gl.p[2]*.7,0,.36):.05,am))}else{om('R',lerp(cu?0:.10,cu?.34:.16,am));om('L',lerp(cu?0:.30,cu?.38:.42,am))}pos();
  // ---- lugar da arma
  const ch=p[I['chest-1']],oR=p[I['upper_arm.R']],qy=Ry(yaw),X=(b,c)=>qv(b,c.map(x=>x*k_)),alc=M.la+M.lb;let g0,s0,g1,s1;
  if(leve){g0=so(so(oR,qv(qH,nz([-.03,-1,.16+bal*.24])),alc+.067),X(qH,[-.055,0,.02]));s0=br?lam(qv(qH,nz([-.10,-.24+bal*.16,.95])),qv(qH,[0,-1,-.2])):olha(qv(qH,nz([.06,-.86,.50+bal*.22])),qv(qH,[0,.5,.86]))}
  else if(du){g0=so(ch,X(qH,[.02+bal*.008,-.27+pul*.016,.25+cor*.03]));s0=lam(qv(qH,nz([-.80,-.34+bal*.03,.46])),qv(qH,[.1,-.75,.55]))}
  else{g0=so(ch,X(qH,[-.150+bal*.008,-.225+pul*.016,.190+cor*.03]));s0=olha(qv(qH,nz([.70,-.46+bal*.03,.48])),qv(qH,nz([-.15,.8,.55])))}
  if(gl){const qp=qm(qy,Rx(-pit*.6));g1=so(ch,X(qp,gl.p));s1=qm(qp,gl.q)}
  else{const ol=so(p[I.head],X(q[I.head],[-.034,.118,.09])),qa=olha([sin(yaw)*cos(pit),sin(pit),cos(yaw)*cos(pit)]);g1=so(ol,X(qa,cu?[-.022,fg.olho,.40]:[-.018,fg.olho,.215]));s1=e.alvo?olha(so(e.alvo,g1,-1)):qa;g1=so(g1,qv(s1,[0,rc*(cu?.035:.012),-rc*(cu?.075:.06)]));s1=qm(s1,Rx(-rc*fg.rec));if(e.lev>0&&fg.al){const x=sin(e.lev*PI);s1=qm(s1,qm(Rx(-x*.07),Rz(x*.10)))}}
  let G=ml(g0,g1,am),Q=ql(s0,s1,am);G=so(G,qv(qH,[0,0,.10]),sin(am*PI)*(leve?1:.7));
  const re=e.rec>=0&&fg?su(cl(min(e.rec/.14,(1-e.rec)/.14))):0;if(re){const qB=ql(qH,qy,am),g=so(ch,X(qB,cu?[-.05,-.03,.30]:[-.13,-.20,.23])),n=olha(qv(qB,cu?nz([.30,.42,.8]):nz([.74,.10,.66])),qv(qB,cu?[-.6,.8,0]:[-.35,1,0]));G=ml(G,g,re);Q=ql(Q,n,re)}
  // sacar e guardar: vem do coldre, da cintura ou das costas
  const gd=e.guarda??R.gd;if(gd>0&&a.stw){const k=su(gd);G=so(ml(G,a.stw[0],k),qv(qH,[-.24,cu||leve?.04:.16,0]),sin(k*PI));Q=ql(Q,a.stw[1],k)}
  // ---- mãos
  const qm_=ql(qH,qy,am),P=(x,y,z)=>qv(qm_,[x,y,z]),W=l=>so(G,qv(Q,l)),w=su(R.w);let wl=1,gE,qE,fL=.62,fR=.78,TR,qR;
  if(fg){const T=cu?'c':'l',m=MD[T],n=ME[T],ev=e.lev>0&&fg.al?sin(e.lev*PI):0,gd_=ev?so(m.g,fg.al===2?[-.03*ev,.07*ev,-.05*ev+.05*sin(e.lev*2*PI)]:[0,-.055*ev,.055*ev]):m.g,pe=cu?punho(n.f,n.p,n.g):punho(n.f,n.p,[0,fg.ba,lerp(.235,fg.fr,am)]);
   // a esquerda segura sempre no mesmo lugar: se o braço não alcança, é a arma que chega mais perto
   if(!cu&&!re&&!(gd>0)){const v=so(W(pe),p[I['upper_arm.L']],-1),l=hypot(...v),x=alc*.965;if(l>x)G=so(G,v,-(l-x)/l)}
   TR=W(punho(m.f,m.p,gd_));qR=leva(RF.R,RP.R,qv(Q,m.f),qv(Q,m.p));gE=W(pe);qE=leva(RF.L,RP.L,qv(Q,n.f),qv(Q,n.p));if(cu){/* uma mão só: a esquerda fica solta, pronta para a espada (dono, 01/01/2027) */wl=am*.92;gE=so(ch,X(qy,[.27,-.15,.10]));qE=leva(RF.L,RP.L,qv(qy,nz([-.55,.20,.80])),qv(qy,nz([-.75,-.1,-.6])));fL=.5;fR=.8}
   if(re){const n=3,u=(cl((e.rec-.14)/.72)*n)%1,b=.5-.5*cos(u*2*PI),bo=so(p[0],X(q[0],[.17,.10,.13])),bc=W(cu?[.05,.03,.02]:[.06,.05,.06]),h=so(ml(bc,bo,b),P(.05,0,.05),sin(b*PI));gE=ml(gE,so(h,P(.05,-.03,-.05)),re);wl=max(wl,re);qE=ql(qE,leva(RF.L,RP.L,P(-.7,.25-b,.6),P(-.5,-.3,-.7)),re)}}
  else{// punho de martelo: a mão deita no cabo até o ângulo natural do braço
   const mao=(s,y)=>{const o=p[I['upper_arm.'+s]],d=qv(iv(Q),nz(so(W([0,y,0]),o,-1))),t=cl(Math.atan2(d[1],max(.05,d[2])),-.35,du?.45:.8),f=[0,sin(t),cos(t)],pm=[s==='R'?1:-1,0,0];return[W(so(so([0,y,.012],f,-.088),pm,-.030)),leva(RF[s],RP[s],qv(Q,f),qv(Q,pm))]};
   if(du){const v=so(mao('L',-.13)[0],p[I['upper_arm.L']],-1),l=hypot(...v),x=alc*.97;if(l>x)G=so(G,v,-(l-x)/l)}[TR,qR]=mao('R',du?.13:0);
   if(du){[gE,qE]=mao('L',-.13);fL=.8}else{wl=am*.92;const x=gl.tw;gE=so(ch,X(qy,[.27-x*.10,-.14+abs(x)*.05,.20-x*.16]));qE=leva(RF.L,RP.L,qv(qy,nz([-.55,.35,.75])),qv(qy,nz([-.75,-.1,-.6])));fL=.5}}
  braco(a,q,p,'R',TR,qR,nz(ml(P(-.62,-.22+bal*(leve?0:.42),-.75),gl?P(-.8,-.6,-.25):P(cu?-.55:-.85,cu?-.85:-.55,-.1),am)),w,fR);
  if(gd>0)wl*=1-su(cl(gd*2.2));braco(a,q,p,'L',gE,qE,nz(ml(P(.78,-.32-bal*.42,-.42),gl?P(.75,-.75,-.1):P(cu?.7:.35,-.9,0),am)),wl*w,fL);
  a.arG=G;a.arQ=Q}
 else{const loc={};for(let i=1;i<NOA;i++)loc[i]=qm(iv(q0[PAA[i]]),q0[i]);if(gp||H){const c=I.spine;q[c]=q0[c];for(let i=c+1;i<NOA;i++)if(i<I['thigh.L']&&!/thigh|shin|foot|toe/.test(OSA[i]))q[i]=q0[i];for(const s of['R'])for(const b of['shoulder','upper_arm','forearm','hand','dedos','dedos2','polegar']){const i=I[b+'.'+s];q[i]=q0[i]}}pos()}
 if(gp>0)for(const n of['L','R'])perna(a,q,p,n,pas[n],gp);
 for(let i=0;i<NOA;i++){for(let n=0;n<4;n++)a.G[i*4+n]=q[i][n];for(let n=0;n<3;n++)a.P[i*3+n]=p[i][n]}}
return{poe,FG}})();
// a arma aparece onde o empunho pôs
const poeEmp=(a,W)=>{const G=a.arG,Q=a.arQ;if(!G||!W)return;gua(a,W);W.position.set(...G);W.quaternion.set(...Q)};
// ponta do cano desenhada, no mundo (o clarão sai dela)
const canoEmp=(o,c)=>{const a=o.av;if(!a||!a.arG||!(a.ar&&a.ar.vis>avN-6))return null;const d=LP.qv(a.arQ,[0,.06,c]);return o.g.localToWorld(new V3(a.arG[0]+d[0],a.arG[1]+d[1],a.arG[2]+d[2]))};
const coiceEmp=(a,c)=>{if(a&&a.ar)a.ar.vc+=c};
// ---------- o jogador: quando a arma sobe e quando ela desce
// correndo ela baixa. Sobe sozinha ao parar, andar, atirar, ou com bandido perto da mira (amigo por perto não levanta a arma)
function sobeMi(dt){const A=Arm(),k=S.arm.sel,f=MI.cf||0;MI.cor=MI.cor?f>.68:f>.76;if(MI.fogo||MI.rec>0||MI.gs>0||MI.co>.5)MI.sb=1.2;else MI.sb=max(0,(MI.sb||0)-dt);const perto=()=>BN.some(n=>!n.morto&&hypot(n.x-S.eu.x,n.z-S.eu.z)<(A.br?5.5:14)&&abs(wr(atan2(n.x-S.eu.x,n.z-S.eu.z)-CAM.yaw))<.8),q=S.mont||S.bordo||MI.L||!MI.cor||MI.sb>0||MI.alvo&&!MI.alvo.m&&!MI.alvo.rem&&!A.br||perto();MI.mi=cl((MI.mi||0)+(q?dt/.22:-dt/.32))}
const velMi=()=>lerp(4.7,Arm().br?3.4:2.7,MI.mi??1);
function viraMi(dt){const P=S.eu,cor=(MI.mi??1)<.5&&vel>.4,al=cor?atan2(mvx,mvz):CAM.yaw,d=wr(al-P.r);P.r=abs(d)<.02?wr(al):wr(P.r+d*min(1,dt*(cor?10:17)))}
const guardM=k=>COSW[k]||CINT[k]||(k==='revolver'?noCol:null);
// desenha a arma na mão e anota de onde ela sai do corpo
const fimEu=k=>a=>{const W=AW[k],m=guardM(k);if(!W)return;if(m&&(a.ar.gd>0||a.sai>0)){eu.updateWorldMatrix(true,false);m.updateWorldMatrix(true,false);gN.copy(eu.matrixWorld).invert().multiply(m.matrixWorld).decompose(eV,iQ,vA_);a.stw=[eV.toArray(),iQ.toArray()];m.visible=false}else a.stw=null;poeEmp(a,W);W.visible=true};
const vA_=new V3();
function armaEu(a,v,dt){const A=Arm(),k=S.arm.sel,mi=MI.mi??1,lu=MI.lu>0,r0=eu.rotation.y,yaw=wr(CAM.yaw-r0),V=lu?2.5:v,livre=mi<=.3;a.sk=k;a.sai=0;let alvo=null;if(!A.br&&mi>.3&&!(BP&&BP.cam)){const y=CAM.yaw,c=cos(MI.p),D=2.6+(MI.alvo?max(4,hypot(MI.alvo.x-S.eu.x,MI.alvo.z-S.eu.z)):24);alvo=eu.worldToLocal(iC.set(S.eu.x-cos(y)*.68+sin(y)*c*(D-2.6),eu.position.y+1.8+sin(MI.p)*(D-2.1),S.eu.z+sin(y)*.68+cos(y)*c*(D-2.6))).toArray()}
 if(MI.co>.9&&!a.coA&&a.ar)coiceEmp(a,k==='revolver'?26:30);a.coA=MI.co>.6;if(a.coA)a.tir=k;else if(a.tir!==k)a.tir='';const tc=A.cad-MI.cd,L=k==='precisao'?.95:.46;
 const b=v>.1?livre?andaM(EU,a,v,dt):{id:'walk',t:a.fs*MOVI.walk.d}:{id:'idle-a',t:a.at};
 return{...b,k:8,fim:fimEu(k),ar:{k,mira:mi,yaw,pit:MI.p,v:V,dir:lu?yaw:v>.1?wr(atan2(mvx,mvz)-r0):0,cor:livre?cl((v-2)/2):0,rec:MI.rec>0?1-MI.rec/A.rec:-1,lev:!A.br&&MI.cd>0&&tc>.12&&tc<.12+L&&a.tir===k?(tc-.12)/L:0,gt:MI.gt||0,gs:MI.gs||0,alvo}}}
// guardar: a mão leva a arma até o lugar dela antes de soltar
function guardaEu(a,v,dt){if(!a.sk||a.sk==='punho')return null;a.sai+=dt;if(a.sai>=.26||!a.ar){a.sk='';if(a.ar)a.ar.k='';a.sai=0;return null}const k=a.sk;return{...(v>.1?andaM(EU,a,v,dt):{id:'idle-a',t:a.at}),k:8,fim:fimEu(k),ar:{k,mira:0,yaw:0,pit:0,v,dir:0,cor:cl((v-2)/2),rec:-1,lev:0,gt:0,gs:0,alvo:null,guarda:a.sai/.26}}}
// gente do jogo com arma de fogo na mão
function armaN(o,a,v,dt){const e=o.arE||{m:0,pit:0},m=o.luta>0?e.m:0;if(o.co>.7&&!a.coA&&a.ar)coiceEmp(a,o.arma==='revolver'?26:30);a.coA=o.co>.5;const ag=o.mag||0;return{...(v>.08?andaM(o,a,v,dt):{id:ag>.4?'crouch-idle':'idle-a',t:a.at}),k:7,dy:ag>.4?.45*ag:0,h:ag>.01?()=>.45*ag:null,fim:a=>poeEmp(a,o.w),ar:{k:o.arma,mira:cl(m),yaw:0,pit:e.pit||0,v,dir:0,cor:cl((v-2)/2),rec:o.rc>0&&v<1?1-o.rc/(o.rl||3):-1,lev:0,gt:0,gs:0,alvo:null,agacha:ag}}}
// outro jogador da sala
const BASEA=/^(walk|walk-female|run|idle-a|crouch-idle)$/;
function armaJP(o,p,a,dt){const e=p.e,g=e.g,k=e.w,A=ARMA[k],G=p.gg||=[...g],P=o.g.position,s=min(1,dt*12);G[0]=lerp(G[0],g[0],s);G[1]=lerp(G[1],g[1],s);G[2]=wr(G[2]+wr(g[2]-G[2])*s);if(p.gx&&dt>0){const x=P.x-p.gx[0],z=P.z-p.gx[1],d=hypot(x,z);if(d>.002*1&&d<2)p.gd=atan2(x,z)}p.gx=[P.x,P.z];
 if(p.gn!==g[4]){if(p.gn!=null&&A.br)p.gs=.001;p.gn=g[4]}if(p.gs>0&&(p.gs+=dt/A.cad)>=1)p.gs=0;const v=e.v>.12?e.v:0,m=G[0],mv=v>.1;if(mv)a.fs=((a.fs||0)+(m>.3?0:v*dt/(v>2?2.6:1.2)))%1;a.cor=v>2;
 const id=mv?m>.3?'walk':e.a:'idle-a';return{id,t:mv&&m>.3?a.fs*MOVI.walk.d:mv?p.at:a.at,k:8,fim:a=>poeEmp(a,p.W&&p.W[k]),ar:{k,mira:m,yaw:G[2],pit:G[1],v,dir:mv?wr((p.gd??o.g.rotation.y)-o.g.rotation.y):0,cor:m<.3?cl((v-2)/2):0,rec:g[3]>=0?g[3]:-1,lev:0,gt:g[5],gs:p.gs||0,alvo:null}}}
