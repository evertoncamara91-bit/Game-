// Boneco armado. A arma tem o lugar dela em cada situação (abaixada, mirando, guardada) e as mãos vão até ela.
// Frente = +z, esquerda dele = +x, em cima = +y. Giros são listas [x,y,z,w].
import {CAT,PELES,CABS} from './catalogo.js';
const {sin,cos,PI,min,max,abs,hypot,sqrt,acos}=Math;
export const cl=(v,a=0,b=1)=>min(b,max(a,v)),lerp=(a,b,t)=>a+(b-a)*t,suave=t=>t*t*(3-2*t),wr=a=>{a%=2*PI;return a>PI?a-2*PI:a<-PI?a+2*PI:a};
const som=(a,b,k=1)=>[a[0]+b[0]*k,a[1]+b[1]*k,a[2]+b[2]*k],pt=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cr=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],nz=a=>{const l=hypot(...a)||1;return[a[0]/l,a[1]/l,a[2]/l]},ml=(a,b,t)=>a.map((v,i)=>lerp(v,b[i],t));
const {qm,qv,ql}=LP,inv=q=>[-q[0],-q[1],-q[2],q[3]],eixo=(x,y,z,g)=>{const s=sin(g/2);return[x*s,y*s,z*s,cos(g/2)]},Ry=g=>eixo(0,1,0,g),Rx=g=>eixo(1,0,0,g),Rz=g=>eixo(0,0,1,g);
export {som,pt,nz,qm,qv,ql,Ry,Rx,Rz,inv};
// giro a partir de três eixos
function base(x,y,z){const m00=x[0],m10=x[1],m20=x[2],m01=y[0],m11=y[1],m21=y[2],m02=z[0],m12=z[1],m22=z[2],t=m00+m11+m22;let s;if(t>0){s=.5/sqrt(t+1);return[(m21-m12)*s,(m02-m20)*s,(m10-m01)*s,.25/s]}if(m00>m11&&m00>m22){s=2*sqrt(1+m00-m11-m22);return[.25*s,(m01+m10)/s,(m02+m20)/s,(m21-m12)/s]}if(m11>m22){s=2*sqrt(1+m11-m00-m22);return[(m01+m10)/s,.25*s,(m12+m21)/s,(m02-m20)/s]}s=2*sqrt(1+m22-m00-m11);return[(m02+m20)/s,(m12+m21)/s,.25*s,(m10-m01)/s]}
export const olha=(d,u=[0,1,0])=>{const z=nz(d),x=nz(cr(u,z));return base(x,cr(z,x),z)};
// dois eixos que mandam: a vai exatamente, b o mais perto possível
const par2=(a,b)=>{const x=nz(a),z=nz(cr(x,b));return base(x,cr(z,x),z)},leva=(a,b,A,B)=>qm(par2(A,B),inv(par2(a,b)));

const PADC={sombra:'#6e5a4a',linho:'#fbf6ea',metal:'#d3a03c',faixa:'#c23a2e',trama:'#cfa24e',sola:'#3a2a20',salto:'#4a3426',laco:'#b2402f',vidro:'#c4d8da',cabo:'#6a3f22',aco:'#5a5f66',fresta:'#1d1614'};
// costura do guarda-roupa: corpo e roupa em uma malha só
export function costura(THREE,o){const M=LP.corpo({sexo:'homem',liso:1,cobre:1,bota:0,manga:'sem',perna:2,cabelo:o.cab,barbaT:o.bar,forte:1,ombro:1,barriga:0,chapeu:'outro'}),C=LR.monta(M,0,Object.keys(o.v)),esc=h=>'#'+new THREE.Color(h).multiplyScalar(.45).getHexString(),cb={pele:PELES[o.pe],cabelo:CABS[o.cc],barba:CABS[o.cc],laco:'#b2402f',sobrancelha:esc(CABS[o.cc]),fresta:'#1d1614'},cor=(g,c)=>{const p=CAT[g][3][o.v[g]]||CAT[g][3][0];return p[c]||PADC[c]||p.base};
 const id=new Map,P=[],W=[],idx=[],K=[],c3=new THREE.Color,ps=(p,w)=>{const k=p.map(x=>x.toFixed(5)).join()+w.map(q=>q[0]+(+q[1]).toFixed(3)+(+(q[2]??1)).toFixed(3)).join();let i=id.get(k);if(i===undefined){i=P.length;id.set(k,i);P.push(p);W.push(w.map(([b,a,s])=>[typeof b==='string'?M.ix[b]:b,a,s??1]))}return i},d=(a,b)=>hypot(a[0]-b[0],a[1]-b[1],a[2]-b[2]),fc=(v,h)=>{c3.set(h);const t=v.length===4&&d(P[v[0]],P[v[2]])>d(P[v[1]],P[v[3]])?[v[0],v[1],v[3],v[1],v[2],v[3]]:v.slice(2).flatMap((_,i)=>[v[0],v[i+1],v[i+2]]);for(const i of t){idx.push(i);K.push(c3.r,c3.g,c3.b)}};
 for(const q of C.pele)fc(q.f.map(i=>ps(M.X[i],[M.W[i]])),C.meia(q)?'#e6dcc6':cb[q.c]||PELES[o.pe]);for(const q of C.F)fc(q.v.map(v=>ps(v.p,v.w)),cor(q.g,q.c));
 // cada par osso+peso vira uma conta só por quadro
 const gr=new Map,GR=[],U=[];P.forEach((p,i)=>{for(const[b,w,q]of W[i]){const k=b+'_'+w;let g=gr.get(k);if(g===undefined){g=GR.length;gr.set(k,g);GR.push([b,w])}U.push(i,g,q)}});
 const g=new THREE.BufferGeometry,buf=new Float32Array(idx.length*3),pa=new THREE.BufferAttribute(buf,3).setUsage(THREE.DynamicDrawUsage);g.setAttribute('position',pa);g.setAttribute('color',new THREE.BufferAttribute(new Float32Array(K),3));
 return{M,arma:C.arma,R:Float32Array.from(P.flat()),U:Float32Array.from(U),GR,mt:new Float32Array(GR.length*12),Y:new Float32Array(P.length*3),idx:Uint16Array.from(idx),buf,pa,g}}
export function veste(z,q,p){const{M,GR,mt,U,R,Y,idx,buf}=z;for(let n=0;n<GR.length;n++){const[b,w]=GR[n],o=M.ossos[b],g=o.p<0||w>=1?q[b]:ql(q[o.p],q[b],w),[x,y,s,r]=g,m=n*12,a=o.a,t=p[b];mt[m]=1-2*(y*y+s*s);mt[m+1]=2*(x*y-s*r);mt[m+2]=2*(x*s+y*r);mt[m+4]=2*(x*y+s*r);mt[m+5]=1-2*(x*x+s*s);mt[m+6]=2*(y*s-x*r);mt[m+8]=2*(x*s-y*r);mt[m+9]=2*(y*s+x*r);mt[m+10]=1-2*(x*x+y*y);for(let i=0;i<3;i++){const c=m+i*4;mt[c+3]=t[i]-mt[c]*a[0]-mt[c+1]*a[1]-mt[c+2]*a[2]}}
 Y.fill(0);for(let k=0;k<U.length;k+=3){const i=U[k]*3,m=U[k+1]*12,s=U[k+2],x=R[i],y=R[i+1],c=R[i+2];Y[i]+=s*(mt[m]*x+mt[m+1]*y+mt[m+2]*c+mt[m+3]);Y[i+1]+=s*(mt[m+4]*x+mt[m+5]*y+mt[m+6]*c+mt[m+7]);Y[i+2]+=s*(mt[m+8]*x+mt[m+9]*y+mt[m+10]*c+mt[m+11])}
 for(let k=0,j=0;k<idx.length;k++,j+=3){const i=idx[k]*3;buf[j]=Y[i];buf[j+1]=Y[i+1];buf[j+2]=Y[i+2]}z.pa.needsUpdate=true}

// ---------- armas: onde cada mão pega (no espaço da arma: cano = +z)
export const ARMAS={
 revolver:{n:'Revólver',cap:6,cad:.36,esp:.010,co:.030,rec:1.7,cano:.35,curta:1},
 espingarda:{n:'Espingarda',cap:2,cad:.55,esp:.050,co:.075,rec:1.7,cano:.80,frente:.33,baixo:-.01,ch:8},
 faca:{n:'Faca',br:1,curta:1,cap:0,esp:0,co:0,cad:.44,alc:1.75,dano:36},
 espada:{n:'Espada',br:1,curta:1,cap:0,esp:0,co:0,cad:.60,alc:2.3,dano:55},
 garrafa:{n:'Molotov',mo:1,curta:1,cap:0,esp:0,co:0,cad:.8}};
// golpes: o caminho da lâmina (ponta = +y, fio = +z) a partir do peito; as mãos e o tronco vão atrás dela
const lam=(b,e)=>leva([0,1,0],[0,0,1],b,e),L_=(p,b,e,tw,inc,lu)=>({p,q:lam(nz(b),nz(e)),tw,inc,lu});
const G1=L_([-.25,-.13,.33],[.10,.80,.58],[.1,-.55,.82],-.30,.05,.15),GM=L_([-.34,.12,.12],[-.10,.95,-.28],[0,.28,.95],-.50,-.03,.05);
const CORTE=[
 [L_([-.38,.33,-.02],[-.30,.55,-.78],[-.15,.80,.52],-.75,-.06,-.15),L_([-.06,.08,.49],[.25,.22,.93],[.75,-.6,-.05],.30,.16,1),L_([.22,-.14,.33],[.88,-.40,.22],[.2,-.5,-.85],.62,.20,.9)],
 [L_([.14,.14,.22],[.72,.58,-.38],[.35,.1,.93],.60,-.02,.35),L_([-.05,.06,.49],[-.15,.20,.96],[-.9,-.3,-.1],-.15,.14,1),L_([-.43,-.05,.24],[-.93,-.25,.08],[0,-.35,-.9],-.62,.12,.8)],
 [L_([-.34,.00,.02],[.12,.10,.98],[0,-.98,.12],-.65,.0,-.2),L_([-.07,.08,.57],[.03,.02,1],[0,-1,.02],.55,.16,1.25),L_([-.07,.07,.55],[.03,.02,1],[0,-1,.02],.55,.16,1.2)],
 // arremesso por cima do ombro
 [L_([-.36,.30,-.16],[-.10,.55,-.83],[0,.83,.55],-.80,-.12,-.2),L_([-.14,.36,.44],[.05,.62,.78],[0,-.78,.62],.25,.16,.9),L_([.16,-.18,.36],[.5,-.5,.7],[0,-.7,-.5],.55,.32,.9)]];
const misL=(a,b,t)=>({p:ml(a.p,b.p,t),q:ql(a.q,b.q,t),tw:lerp(a.tw,b.tw,t),inc:lerp(a.inc,b.inc,t),lu:lerp(a.lu,b.lu,t)});
// s de 0 a 1; a lâmina passa pelo meio em .46, que é a hora em que o golpe conta e a garrafa sai da mão
const golpeL=(n,s,g)=>{const K=CORTE[n];return s<.28?misL(g,K[0],suave(s/.28)):s<.46?misL(K[0],K[1],((s-.28)/.18)**1.7):s<.62?misL(K[1],K[2],1-(1-(s-.46)/.16)**1.6):misL(K[2],g,suave((s-.62)/.38))};
const MD={c:{g:[0,-.062,-.028],f:nz([.06,-.30,.95]),p:[1,0,0]},l:{g:[0,-.04,-.10],f:nz([.18,-.52,.84]),p:nz([1,.12,0])}},ME={c:{g:[.012,-.085,.012],f:nz([-.42,-.28,.86]),p:nz([-.9,.28,-.3])},l:{f:nz([-.62,.12,.77]),p:nz([-.12,1,0])}};
const punho=(m,g)=>som(som(g||m.g,m.f,-.088),m.p,-.032);
const RF={R:nz([-1,-1,0]),L:nz([1,-1,0])},RP={R:nz([1,-1,0]),L:nz([-1,-1,0])};

const I_=(M,n)=>M.ix[n];
export class Boneco{
 constructor(z,mov){this.z=z;this.M=z.M;this.I=z.M.ix;this.mov=mov;this.f=0;this.t=0;this.quad=0;this.mm={};this.id='idle-a';this.a=0;this.co=0;this.vco=0;this.br=[0,0];this.la=this.d('upper_arm.L','forearm.L');this.lb=this.d('forearm.L','hand.L')}
 d(a,b){const o=this.M.ossos,x=o[this.I[a]].a,y=o[this.I[b]].a;return hypot(x[0]-y[0],x[1]-y[1],x[2]-y[2])}
 // e: {dt, v velocidade da esteira, mira 0..1, yaw/pit da mira, alvo ponto, k arma, guarda 0..1, rec 0..1 ou -1, lev alavanca 0..1}
 passo(e){this.sid='';const{M,I}=this,dt=e.dt,A=ARMAS[e.k],T=A.curta?'c':'l',am=suave(e.mira),os=M.ossos;this.t+=dt;const LA=A.br||A.mo;let gl=null;if(LA){const g=A.mo?GM:G1;gl=e.gs>0?golpeL(A.mo?3:e.gt||0,min(1,e.gs),g):{...g,p:som(g.p,[0,sin(this.t*2.1)*.008,0])}}const lu=gl?max(0,gl.lu)*am:0,parado=!(e.v>.12);
  // pernas. Solto: corrida e andar gravados. Mirando: passo feito na hora, com o pé cravado no chão, para qualquer lado
  const v=e.v,dm=e.dir||0,r=wr(dm-e.yaw),ab=abs(r),solto=e.mira<=.3;let id='idle-a',H=dm;
  if(v>.12){id=v>2.2?'run':'walk';if(!solto){this.tras=this.tras?ab>1.75:ab>2.05;const k=A.curta?.5:r>0?.34:.62;H=this.tras?e.yaw-(PI-ab)*(r>0?1:-1)*.5:ab<.6?dm:e.yaw+r*lerp(1,k,cl((ab-.6)/.7))}else this.tras=false;this.vira=false}
  else{const q0=this.pe??0,alvo=solto?dm:e.yaw+(A.curta?-.2:-.45),df=wr(alvo-q0);this.vira=abs(df)>(this.vira?.05:.7);H=this.vira?q0+cl(df,-dt*4.5,dt*4.5):q0}
  this.pe=wr((this.pe??0)+cl(wr(H-(this.pe??0)),-dt*7,dt*7));H=this.pe;
  this.g=cl((this.g||0)+((this.vira||!solto&&(v>.12||gl))?dt:-dt)*5.5);const gp=suave(this.g),APO=.56;
  const L=id==='run'?2.5:1.17,ciclo=this.vira?.62:min(.95,.60/(max(.1,v)*APO));this.f=(this.f+dt*(gp>.5?1/ciclo:v>.12?v/L:0))%1;
  if(!(id in this.mm))this.mm[id]=0;let s=0;for(const k in this.mm){this.mm[k]=cl(this.mm[k]+(k===id?1:-1)*dt*6);s+=this.mm[k]}
  let R=null,w=0;for(const k in this.mm){const m=this.mm[k]/s;if(m<=0)continue;const c=this.mov[k],p=MV.pose(c,k==='idle-a'?this.t:this.f*c.d,M);if(k==='walk')for(const n of['thigh.L','thigh.R']){const a=p[n],x=a[0]*1.2,l=hypot(x,a[1],a[2],a[3]);p[n]=[x/l,a[1]/l,a[2]/l,a[3]/l]}w+=m;R=R?MV.mistura(R,p,m/w):p}
  const cor=(this.mm.run||0)/s,and=1-(this.mm['idle-a']||0)/s,F=this.f*2*PI,bal=sin(F)*and,pul=cos(2*F)*and;
  // giros no mundo
  const q=[],p=[],qH=Ry(H);os.forEach((o,i)=>{q[i]=o.p<0?qm(qH,R[o.n]):qm(q[o.p],R[o.n])});p[0]=som(os[0].a,qv(qH,R.raiz));
  // onde cada pé está no passo: apoiado ele anda junto com o chão, no ar ele passa por cima
  const pas={},md_=[sin(dm),0,cos(dm)],mv_=this.vira?0:v,am_=mv_*APO*ciclo/2;if(gp>0){const f0=this.f-(this.fz??=this.frentePe());for(const n of['L','R']){const u=((f0+(n==='R'?.5:0))%1+1)%1,ap=u<APO,x=ap?u/APO:(u-APO)/(1-APO),lg=ap?lerp(am_,-am_,x):lerp(-am_,am_,suave(x)),rel=wr(dm-H),fr=cos(rel)*cl(mv_/1.2),fy=H+(this.tras?wr(rel+PI):rel)*.28+(n==='L'?.10:-.10-(gl?.55*(1-cl(mv_/1.2)):0)),pf=ap?(x<.16?-.22*fr*(1-x/.16):x>.62?.55*suave((x-.62)/.38)*max(.35,abs(fr))*cl(mv_/1.2):0):lerp(.55*max(.35,abs(fr))*cl(mv_/1.2),-.22*fr,suave(x)),sb=ap||gl&&parado&&!this.vira?0:sin(x*PI)*lerp(.07,.12,cl(mv_)),pst=gl?1-cl(mv_/1.2):0;const lado=qv(qH,[(n==='L'?1:-1)*(.115+pst*.025),0,(n==='L'?1:-1)*(.03*(1-cl(mv_))+.14*pst)+(n==='L'?lu*.10*pst:0)]),qf=qm(Ry(fy),Rx(pf)),c=som(lado,md_,lg),pv=pf>0?[0,-.107,.188]:[0,-.124,-.055],ch0=som(c,qv(Ry(fy),pv));ch0[1]=.124+pv[1]+sb;pas[n]={T:som(ch0,qv(qf,pv),-1),q:qf,k:qv(Ry((H+fy)/2+wr(fy-H)*0),[n==='L'?.12:-.12,0,1])}}
   const u=(f0%1+1)%1*2*PI,c=som(qv(qH,[sin(u)*.022*(gl&&parado&&!this.vira?0:1),0,.012+(gl?gl.lu*am*.11:0)]),[0,.800-(gl?.03*(1-cl(mv_)):0)-lu*.055+cos(2*u)*.012*cl(mv_),0]);p[0]=ml(p[0],c,gp);q[0]=ql(q[0],qm(qm(qH,Ry(cos(u)*.09*cl(mv_)*cos(wr(dm-H)))),qm(Rx(.07),Rz(sin(u)*.045))),gp);for(let i=1;i<os.length;i++)q[i]=qm(q[os[i].p],R[os[i].n])}
  // tronco: abaixado ele acompanha a corrida; mirando ele vira de lado para o alvo
  for(let n=Math.ceil(dt/.006)||1,h=dt/n;n-->0;)this.co+=(this.vco-=(this.co*420+this.vco*30)*h)*h;const rc=max(0,this.co);
  const bl=gl?gl.tw:A.curta?-.22:lerp(-.62,-.36,gp*cl(wr(H-e.yaw)*2)),mi=qm(Ry(e.yaw+bl),Rx(-e.pit*(gl?.35:.72)+(gl?gl.inc:A.curta?.06:.10)-rc*(A.curta?.10:.16))),bx=qm(Ry(H+(A.curta?0:-.20)+bal*.07),Rx(lerp(.05,.25,cor))),rp=[.22,.5,.8,1];
  ['spine','spine-1','chest','chest-1'].forEach((n,j)=>{const i=I[n];let g=ql(q[i],bx,(A.curta?.35:.62)*rp[j]);q[i]=ql(g,mi,am*rp[j])});
  const oy=lerp(H,e.yaw,am),cab=qm(qm(Ry(oy),Rx(lerp(.05+cor*.03,-e.pit+(A.curta?.05:.13),am))),Rz(am*(gl?0:A.curta?.05:.20)));q[I.head]=ql(q[I.head],cab,lerp(.75,1,am));q[I.neck]=ql(q[I['chest-1']],q[I.head],A.curta?.5:.4);
  for(const n of['L','R'])for(const b of['shoulder','upper_arm','forearm','hand','dedos','dedos2','polegar']){const i=I[b+'.'+n];q[i]=qm(q[os[i].p],R[b+'.'+n])}
  const pos=()=>{for(let i=1;i<os.length;i++){const a=os[i].p;p[i]=som(p[a],qv(q[a],som(os[i].a,os[a].a,-1)))}};
  // ombros vão um pouco junto com as mãos
  const om=(s,k)=>{const i=I['shoulder.'+s],d=s==='L'?1:-1;q[i]=qm(q[I['chest-1']],qm(Ry(-d*k),Rz(d*.10*am)))};if(gl){om('R',cl(.05+gl.p[2]*.6,0,.36)*am);om('L',.05*am)}else{om('R',lerp(A.curta?0:.10,A.curta?.34:.16,am));om('L',lerp(A.curta?0:.30,A.curta?.38:.42,am))}pos();
  // ---------- lugar da arma
  const ch=p[I['chest-1']],oR=p[I['upper_arm.R']];let g0,q0;
  if(A.curta){const u=nz([-.03,-1,.16+bal*.24]);const d=qv(qH,nz([.06,-.86,.50+bal*.22]));g0=som(som(oR,qv(qH,u),.555),qv(qH,[-.055,0,.02]));q0=A.br?lam(qv(qH,nz([-.10,-.24+bal*.16,.95])),qv(qH,[0,-1,-.2])):A.mo?lam(qv(qH,nz([-.12,.9,.35+bal*.15])),qv(qH,[0,-.35,.9])):olha(d,qv(qH,[0,.5,.86]));if(A.mo)g0=som(g0,qv(qH,[0,.16,.12]))}
  else{const d=qv(qH,nz([.70,-.46+bal*.03,.48]));g0=som(ch,qv(qH,[-.150+bal*.008,-.225+pul*.016,.190+cor*.03]));q0=olha(d,qv(qH,nz([-.15,.8,.55])))}
  const olho=som(p[I.head],qv(q[I.head],[-.034,.118,.09])),qa=olha([sin(e.yaw)*cos(e.pit),sin(e.pit),cos(e.yaw)*cos(e.pit)]);let g1=som(olho,qv(qa,A.curta?[-.022,-.118,.40]:[-.018,-.142,.215]));const dir=nz(som(e.alvo,g1,-1));let q1=olha(dir);
  if(gl){const qp=qm(Ry(e.yaw),Rx(-e.pit*.6));g1=som(ch,qv(qp,gl.p));q1=qm(qp,gl.q)}else{
  g1=som(g1,qv(q1,[0,rc*(A.curta?.035:.012),-rc*(A.curta?.075:.06)]));q1=qm(q1,Rx(-rc*(A.curta?.42:.13)));if(e.lev>0&&A.alav){q1=qm(q1,qm(Rx(-sin(e.lev*PI)*.07),Rz(sin(e.lev*PI)*.10)))}}
  let G=ml(g0,g1,am),Q=ql(q0,q1,am);G=som(G,qv(qH,[0,0,.10]),sin(am*PI)*(A.curta?1:.7));
  // recarregar: a arma vem para perto do peito
  const re=e.rec>=0?suave(cl(min(e.rec/.14,(1-e.rec)/.14))):0;if(re){const qB=ql(qH,Ry(e.yaw),am),g=som(ch,qv(qB,A.curta?[-.05,-.03,.30]:[-.13,-.20,.23])),n=olha(qv(qB,A.curta?nz([.30,.42,.8]):nz([.74,.10,.66])),qv(qB,A.curta?[-.6,.8,0]:[-.35,1,0]));G=ml(G,g,re);Q=ql(Q,n,re)}
  // guardada: revólver no coldre, arma longa nas costas
  if(e.guarda>0){const[a,b]=this.preso(e.k,q,p),k=suave(e.guarda);G=som(ml(G,a,k),qv(qH,[A.br?.05:-.24,A.curta?.04:.16,A.br?.22:0]),sin(k*PI));Q=ql(Q,b,k)}
  // a mão esquerda segura sempre no mesmo lugar: se o braço não alcança, é a arma que chega mais perto
  const pe_=punho(ME.l,[0,A.baixo??0,lerp(.235,A.frente||0,am)]);if(!A.curta&&!re&&!(e.guarda>0)){const v=som(som(G,qv(Q,pe_)),p[I['upper_arm.L']],-1),l=hypot(...v),m=(this.la+this.lb)*.965;if(l>m)G=som(G,v,-(l-m)/l)}
  // ---------- mãos
  const P=(x,y,z)=>qv(ql(qH,Ry(e.yaw),am),[x,y,z]),W=l=>som(G,qv(Q,l));
  const md=MD[T],ev=e.lev>0&&A.alav?sin(e.lev*PI):0;let gd=md.g;if(ev)gd=som(gd,[0,-.055*ev,.055*ev]);
  let TR=W(punho(md,gd)),qR=leva(RF.R,RP.R,qv(Q,md.f),qv(Q,md.p));
  if(gl){// punho de martelo: a mão deita no cabo até o ângulo natural do braço
   const cb=A.mo?.10:0,d=qv(inv(Q),nz(som(W([0,cb,0]),p[I['upper_arm.R']],-1))),t=cl(Math.atan2(d[1],max(.05,d[2])),-.35,.8),f=[0,sin(t),cos(t)],pm=[1,0,0];TR=W(som(som([0,cb,A.mo?.03:.012],f,-.088),pm,A.mo?-.05:-.030));qR=leva(RF.R,RP.R,qv(Q,f),qv(Q,pm))}
  this.braco('R',TR,qR,nz(ml(P(-.62,-.22+bal*(A.curta?0:.42),-.75),gl?P(-.8,-.6,-.25):P(A.curta?-.55:-.85,A.curta?-.85:-.55,-.1),am)),1,q,p,A.mo?.6:A.curta?.8:.78);
  let wl=A.curta?am:1,me=ME[T],gl_,mL=me.f,mP=me.p;const oL=p[I['upper_arm.L']];
  if(A.curta)gl_=W(punho(me));else gl_=W(pe_);
  let ql_=leva(RF.L,RP.L,qv(Q,mL),qv(Q,mP));
  if(gl){wl=am*.92;const x=gl.tw;gl_=som(ch,qv(Ry(e.yaw),[.27-x*.10,-.14+abs(x)*.05,.20-x*.16]));ql_=leva(RF.L,RP.L,qv(Ry(e.yaw),nz([-.55,.35,.75])),qv(Ry(e.yaw),nz([-.75,-.1,-.6])))}
  if(re){const n=A.curta?3:min(3,A.cap),u=((cl((e.rec-.14)/.72)*n)%1),b=.5-.5*cos(u*2*PI),bolsa=som(p[0],qv(q[0],[.17,.10,.13])),boca=W(som(A.curta?[.05,.03,.02]:[.06,.05,.06],[0,0,0])),h=som(ml(boca,bolsa,b),P(.05,0,.05),sin(b*PI));gl_=ml(gl_,som(h,P(.05,-.03,-.05)),re);wl=max(wl,re);ql_=ql(ql_,leva(RF.L,RP.L,P(-.7,.25-b,.6),P(-.5,-.3,-.7)),re)}
  if(e.guarda>0)wl*=1-suave(cl(e.guarda*2.2));
  this.braco('L',gl_,ql_,nz(ml(P(.78,-.32-bal*.42,-.42),gl?P(.75,-.75,-.1):P(A.curta?.7:.35,-.9,0),am)),wl,q,p,gl?.5:A.curta?.72:.62);
  if(gp>0)for(const n of['L','R'])this.perna(n,pas[n],gp,q,p);
  this.q=q;this.p=p;this.G=G;this.pas=pas;this.Q=Q;this.cor=cor;veste(this.z,q,p)}
 // em que ponto do andar gravado o pé esquerdo está mais à frente
 frentePe(){const{M,I}=this,c=this.mov.walk;let b=-9,f=0;for(let i=0;i<30;i++){const z=LP.posa(M,MV.pose(c,c.d*i/30,M),false).p[I['foot.L']][2];if(z>b){b=z;f=i/30}}return f}
 perna(n,a,w,q,p){const{M,I}=this,os=M.ossos,A=I['thigh.'+n],b=I['shin.'+n],h=I['foot.'+n],t=I['toe.'+n],r1=som(os[b].a,os[A].a,-1),r2=som(os[h].a,os[b].a,-1),la=hypot(...r1),lb=hypot(...r2),o=p[0]?som(p[0],qv(q[0],som(os[A].a,os[0].a,-1))):p[A],v=som(a.T,o,-1),D=cl(hypot(...v),.2,(la+lb)*.997),d=nz(v),k=nz(som(a.k,d,-pt(a.k,d))),c=cl((la*la+D*D-lb*lb)/(2*la*D),-1,1),e=som(som(o,d,la*c),k,la*sqrt(1-c*c)),f=som(o,d,D);this.falta=max(this.falta||0,hypot(...v)-(la+lb));
  q[A]=ql(q[A],leva(r1,[0,0,1],som(e,o,-1),k),w);q[b]=ql(q[b],leva(r2,[0,0,1],som(f,e,-1),k),w);q[h]=ql(q[h],a.q,w);q[t]=ql(q[t],a.q,w);p[A]=o;for(const i of[b,h,t]){const m=os[i].p;p[i]=som(p[m],qv(q[m],som(os[i].a,os[m].a,-1)))}}
 // movimento gravado de corpo inteiro (rolar, cair, comemorar), entrando macio a partir da pose que estava
 solto(id,t,r,dt,inc=0){const{M}=this,os=M.ossos,c=this.mov[id];if(this.sid!==id){this.sid=id;this.sk=0;this.sq=this.q;this.sp=this.p?.[0]}this.sk=min(1,this.sk+dt*7);const R=MV.pose(c,min(t,c.d*.995),M),qH=qm(Ry(r),Rx(inc)),q=[],p=[],k=suave(this.sk);os.forEach((o,i)=>{q[i]=o.p<0?qm(qH,R[o.n]):qm(q[o.p],R[o.n])});{const c=[0,.92,0];p[0]=som(c,qv(qH,som(som(os[0].a,R.raiz),c,-1)))}if(this.sq&&k<1){for(let i=0;i<q.length;i++)q[i]=ql(this.sq[i],q[i],k);p[0]=ml(this.sp,p[0],k)}for(let i=1;i<os.length;i++){const a=os[i].p;p[i]=som(p[a],qv(q[a],som(os[i].a,os[a].a,-1)))}this.q=q;this.p=p;this.pe=r;const h=I_(M,'hand.R');this.G=som(p[h],qv(q[h],[-.05,-.07,.02]));this.Q=qm(q[h],Rx(0));veste(this.z,q,p)}
 // onde a arma fica quando não está na mão
 preso(k,q,p){if(ARMAS[k].br||ARMAS[k].mo){const b=!!ARMAS[k].br;return[som(p[0],qv(q[0],[b?.185:-.18,.03,b?.06:-.06])),qm(q[0],lam(nz([b?.12:-.1,-.86,-.5]),[0,-.5,.86]))]}const{I,M}=this,c=ARMAS[k].curta,a=this.z.arma.find(x=>x.modo===(c?'coldre':'costas')),b=I[a.osso],o=M.ossos[b].a;let n;if(c)n=olha([0,-1,.12],[0,.12,1]);else{const z=nz([abs(a.d[0])*1.12,a.d[1],a.d[2]]);n=olha(z,[z[1],-z[0],0])}const g=c?som(a.p,[0,.075,0]):som([.02,a.p[1]-.07,a.p[2]],nz([abs(a.d[0])*1.12,a.d[1],a.d[2]]),-ARMAS[k].cano*.33);return[som(p[b],qv(q[b],som(g,o,-1))),qm(q[b],n)]}
 // braço de dois ossos: o pulso chega em T, o cotovelo sai para o lado K
 braco(s,T,qh,K,w,q,p,fecha){if(w<=.001)return;const{I,M,la,lb}=this,os=M.ossos,a=I['upper_arm.'+s],b=I['forearm.'+s],h=I['hand.'+s],o=p[a],v=som(T,o,-1),D=cl(hypot(...v),abs(la-lb)+.03,(la+lb)*.995),d=nz(v),k=nz(som(K,d,-pt(K,d))),c=cl((la*la+D*D-lb*lb)/(2*la*D),-1,1),e=som(som(o,d,la*c),k,la*sqrt(1-c*c)),f=som(o,d,D),r1=nz(som(os[b].a,os[a].a,-1)),r2=nz(som(os[h].a,os[b].a,-1)),tz=[0,0,-1];
  const qa=leva(r1,tz,som(e,o,-1),k);let qb=leva(r2,tz,som(f,e,-1),k);const rel=qm(inv(qb),qh),x=pt(rel,r2),l=hypot(x,rel[3])||1;let tw=[r2[0]*x/l,r2[1]*x/l,r2[2]*x/l,rel[3]/l];qb=qm(qb,ql([0,0,0,1],tw,.5));
  q[a]=ql(q[a],qa,w);q[b]=ql(q[b],qb,w);q[h]=ql(q[h],qh,w);const n=s==='L'?-1:1,S=Math.SQRT1_2,D1=I['dedos.'+s],D2=I['dedos2.'+s],PO=I['polegar.'+s];q[D1]=ql(q[D1],qm(q[h],Rz(n*fecha*1.45)),w);q[D2]=ql(q[D2],qm(q[D1],Rz(n*fecha*1.7)),w);q[PO]=ql(q[PO],qm(q[h],eixo(0,-S*n,-S,n*fecha*.6)),w);
  for(const i of[b,h,D1,D2,PO]){const m=os[i].p;p[i]=som(p[m],qv(q[m],som(os[i].a,os[m].a,-1)))}}
}
