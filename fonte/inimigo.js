
// ===================== NAVIO INIMIGO: persegue, atira de lado, afunda ou se rende =====================
const MATE=MAT.clone(),MAT2E=MAT2.clone();MATE.onBeforeCompile=MAT.onBeforeCompile;MAT2E.onBeforeCompile=MAT2.onBeforeCompile;MATE.color.set(0x8d8590);MAT2E.color.set(0x4b454f);
const nE=new THREE.Group();nE.rotation.order='YXZ';nE.visible=false;scene.add(nE);const CLE={};
for(const k of ['barco','caravela','medio','combate']){const c={...CLS[k],VELA:[],CANH:[],buja:null,LATS:null,MT:null,FU:null,fh:'',vh:'',pr_:null,tp:null};c.g=new THREE.Group();nE.add(c.g);CLS[k].faz.call(c,c.g);porao(c);if(k==='barco')c.CANH.push(...canhN(c.g,[[1,.78,.42,-.75]],.8));c.g.traverse(m=>{if(m.isMesh){if(m.material===MAT)m.material=MATE;else if(m.material===MAT2)m.material=MAT2E;else if(m.material.userData.pano)m.material.color.set(0x4b454f)}});CLE[k]=c}
const pano_=()=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(2.6,1.6,4,1).translate(1.3,0,0),new THREE.MeshLambertMaterial({color:0xfffdf4,side:THREE.DoubleSide,emissive:0x55524a}));m.visible=false;const h=new THREE.Mesh(new THREE.CylinderGeometry(.06,.08,3.6,6).translate(0,-.9,0),new THREE.MeshLambertMaterial({color:0x6b4524}));m.add(h);return m},bandE=pano_(),bandN=pano_();nE.add(bandE);nv.add(bandN);
// st: '' (não há) | caca | rende | lado | afunda | foge
const INI={st:'',x:0,z:0,r:0,v:0,w:0,c:100,vl:100,m:[100],rc:0,t:0,esp:30,k:'medio',carga:{}},CXS=[];
const noMarI=()=>INI.st&&INI.st!=='afunda',livreI=(x,z,r)=>!preN(x,z,r,CLE[INI.k]),zonaP=(x,z)=>z<292&&abs(x)<78||z<236;
const poeBand=(m,c)=>{m.position.set(c.ox*.5,c.oz>5?(CSC[c.k].yq??3.35)+3.6:c.oz>3?3:2.2,-c.oz*(c.k==='medio'?.86:1));m.scale.setScalar(c.oz>5?1.25:.6)};
function criaI(k){const P=S.nav;for(let i=0;i<40;i++){const a=random()*6.283,d=95+random()*45,x=P.x+cos(a)*d,z=P.z+sin(a)*d;INI.k=k;const r=atan2(P.x-x,P.z-z);if(z<285||abs(x)>175||z>420||zonaP(x,z)||!livreI(x,z,r)||!livreI(x+sin(r)*20,z+cos(r)*20,r))continue;Object.assign(INI,{st:'caca',eu:0,dec:0,ep:0,x,z,r,v:0,w:0,c:100,vl:100,m:Array(CLS[k].mast).fill(100),fu:[],fv:[],F:{},rc:S.pir&&nauA()?.bh===1?16:7,t:0,sk:0,re:0,carga:{acucar:6+floor(random()*(CLS[k].oz>5?16:7)),rum:4+floor(random()*(CLS[k].oz>5?16:6)),tecido:floor(random()*(CLS[k].oz>5?13:5)),especiaria:floor(random()*(CLS[k].oz>5?9:3))}});for(const q in CLE)CLE[q].g.visible=q===k;for(const G of CLE[k].MT||[]){G.q=0;G.v0=undefined;G.visible=true}bandE.visible=false;const c=CLE[k];poeBand(bandE,c);for(const m of c.VELA)m.visible=true;if(c.buja)c.buja.visible=true;aviso('Vela negra no horizonte! Ele vem na sua direção.',4.5);sfx('velanegra');return true}return false}
function someI(){INI.st='';nE.visible=false;INI.esp=45+random()*40;bandE.visible=false}
function inimigo(dt){const A=nauA(),B=S.bordo;for(let i=CXS.length-1;i>=0;i--){const o=CXS[i],T=aguaU.t.value;o.t+=dt;o.m.position.set(o.x,AG+onda(o.x,o.z,T)-.1,o.z);o.m.rotation.set(sin(T+i)*.2,i+T*.1,sin(T*1.2+i)*.2);if(B&&A&&hypot(o.x-S.nav.x,o.z-S.nav.z)<C.oz*.6+5){carga(o.k,o.n);scene.remove(o.m);CXS.splice(i,1)}else if(o.t>240){scene.remove(o.m);CXS.splice(i,1)}}
  const I=INI;setaI();bandN.visible=!!(I.eu&&I.st==='lado'&&B);
  if(!I.st){if(B&&A&&rodando&&!painel&&S.dia-(S.ini??-9)>=1&&CANH.some(c=>c.visible)&&!zonaP(S.nav.x,S.nav.z)&&A.c>30){I.esp-=dt;if(I.esp<0&&!criaI({bote:'barco',barco:'barco',caravela:'caravela',combate:'combate',carrasco:'combate',corvo:'combate'}[A.k]||(S.pir&&S.fama<=-6&&random()<.4?'combate':'medio')))I.esp=5}return}
  const c=CLE[I.k],N=S.nav,dx=N.x-I.x,dz=N.z-I.z,D=hypot(dx,dz);nE.visible=D<260;if((!B||!A)&&I.st!=='afunda'){someI();return}if(painel!=='rend'&&!mareP())return;
  const T=aguaU.t.value;let alvoV=0,alvoR=I.r;
  if(I.st==='caca'){if(D>235||zonaP(N.x,N.z)&&(I.t+=dt)>12){if(D<235)aviso('O navio inimigo desistiu perto do porto.',3);someI();return}
    const ef=(I.vl>60?1:I.vl>30?.75:I.vl>0?.5:.12)*max(.05,c.mw.reduce((q,w,i)=>q+(I.m[i]>0?w:0),0)),ang=atan2(dx,dz);alvoV=C.vm*.92*max(.1,ef);
    if(D>52)alvoR=ang+cl(NAU.v/60,0,.2)*Math.sign(sin(N.r-ang));else{const e=wr(N.r-I.r),p=abs(wr(ang+PI/2-I.r))<abs(wr(ang-PI/2-I.r))?ang+PI/2:ang-PI/2;alvoR=p+(D<24?.45:-.25)*Math.sign(wr(p-ang));alvoV*=.8}
    I.rc-=dt;const l=sin(ang-I.r);if(I.rc<0&&D<72&&abs(l)>.93){I.rc=c.oz>5?7.2:7;const s=Math.sign(l),tp=random()<.35?'i':'p';c.CANH.filter(q=>q.s===s).forEach((q,i)=>setTimeout(()=>{if(INI.st!=='caca')return;const p=nE.localToWorld(new V3(s*(q.x0+1.15*q.e),q.position.y+.7*q.e,q.position.z));miraN(p,N,NAU.v,C,tp,D<40?D*.026:1.04+(D-40)*.035,1)},i*170));for(const q of c.CANH)if(q.s===s)q.rec=1}
    if(D<c.oz*.55+C.oz*.55){const k=dt*3/(D||1);I.x-=dx*k;I.z-=dz*k;NAU.v*=1-dt}}
  if(I.st==='lado'){const s=I.ls,off=C.ox+c.ox+1.2,x=N.x+cos(N.r)*off*s,z=N.z-sin(N.r)*off*s,k=min(1,dt*1.4);NAU.v*=1-min(1,dt*2);I.x+=(x-I.x)*k;I.z+=(z-I.z)*k;I.r=wr(I.r+wr(N.r-I.r)*k);I.v=0;I.t+=dt;if(I.t>3.2&&!painel&&!TRO){I.t=2.4;abre('rend')}}
  else if(I.st==='caca'||I.st==='foge'){if(I.st==='foge'){alvoV=c.vm*.8;alvoR=atan2(-dx,-dz);if(D>170){someI();return}}
    // desvia de terra e pedra olhando à frente
    let b=null;for(const q of [0,.35,-.35,.8,-.8,1.4,-1.4,2.2,-2.2]){const a=alvoR+q;if(livreI(I.x+sin(a)*c.oz*1.6,I.z+cos(a)*c.oz*1.6,a)&&livreI(I.x+sin(a)*c.oz*3,I.z+cos(a)*c.oz*3,a)){b=a;break}}if(b!==null)alvoR=b;else alvoV*=.3;
    I.v+=cl(alvoV-I.v,-dt*2,dt*2);if(I.re>0){I.re-=dt;I.v=-2.6}I.w+=(cl(wr(alvoR-I.r)*1.4,-1,1)*c.gi*.95*(.35+.65*cl(I.v/5))-I.w)*min(1,dt*1.8);const r=wr(I.r+I.w*dt),x=I.x+sin(r)*I.v*dt,z=I.z+cos(r)*I.v*dt;if(livreI(x,z,r)){I.x=x;I.z=z;I.r=r;I.sk=max(0,I.sk-dt*2)}else{I.re=I.re>0?0:2.4;   // encostou: dá ré e tenta por outro lado
      I.v*=1-min(1,dt*3);if(livreI(I.x,I.z,r))I.r=r;I.sk+=dt;if(I.sk>12){if(D<200)aviso('O navio inimigo encalhou e largou a luta.',3.5);someI();return}}}
  const F=I.F||={},af=I.st==='afunda';if(af){I.t+=dt;if(random()<dt*14)pof(I.x+(random()-.5)*c.ox*2,AG+.2,I.z+(random()-.5)*c.oz*1.4,(random()-.5)*2,1.5+random()*3,(random()-.5)*2,1.6,.2+random()*.3,0xf4fffb);if(I.t>9){someI();return}}
  I.ag=af?min(100,(I.ag||0)+dt*26):I.c<60?min(45,(I.ag||0)+dt*(60-I.c)*.012):0;flutua(F,c,I.x,I.z,I.r,.4,I.ag,{q:-sin(VTO.a-I.r)*VTO.f*(c.oz>5?.08:.12)+I.w*I.v*.03+(af?min(.4,I.t*.09):0),p:af?min(.42,I.t*.08):-I.v*.0015},dt);
  nE.position.set(I.x,AG+F.y-(af?max(0,I.t-3.4)**2*.32*(c.oz>5?1.6:1):0),I.z);nE.rotation.set(F.p,I.r,F.q);nE.updateMatrixWorld(true);if(D<260)aparencia(c,I,nE,F,dt,I.c,I.vl,I.m,I.ag,D<90&&!af,sin(VTO.a-I.r)>0?1:-1);
  for(const q of c.CANH){q.rec=max(0,q.rec-dt*1.6);q.position.x=q.s*(q.x0-.55*q.e*q.rec)}
  const ch=(I.st==='rende'||I.st==='lado'?.35:.95)*(.75+.25*sin(T*2));c.VELA.forEach((m,i)=>{m.scale.set(1,lerp(.62,1,I.vl/100),ch)});if(c.buja)c.buja.visible=(I.m[1]??0)>0;for(const L of c.LATS||[])L.rotation.y=PI/2+.5;if(c.flam)c.flam.rotation.y=wr(VTO.a-I.r+PI);
  for(const q of [bandE,bandN])if(q.visible){q.rotation.y=wr(VTO.a-(q===bandE?I.r:N.r)-PI/2)+sin(T*3)*.2}
  if(I.v>2&&D<120){I.ep=(I.ep||0)-dt*I.v;if(I.ep<0){I.ep=2.4;pof(I.x-sin(I.r)*c.oz,AG+.1,I.z-cos(I.r)*c.oz,(random()-.5)*.6,.25,(random()-.5)*.6,2.2,.4,0xe6fbf6)}}}
// tiro certeiro com erro: calcula a subida para cair na distância do alvo
function miraN(p,N,v,c,tp,erro,de){const V=tp==='p'?72:46,h=AG+(tp==='p'?c.oz>5?1.3:.6:c.oz>5?c.H+2.9:2.8);let x=N.x,z=N.z,t=.5;for(let i=0;i<3;i++){t=hypot(x-p.x,z-p.z)/V;x=N.x+sin(N.r)*v*t;z=N.z+cos(N.r)*v*t}x+=(random()-.5)*2*erro;z+=(random()-.5)*2*erro;const D=hypot(x-p.x,z-p.z)||1;t=D/V;tiroN(p,(x-p.x)/D,(z-p.z)/D,tp,{x:0,z:0,vy:(h-p.y)/t+4.9*t+(random()-.5)*erro*.9},de)}
// ajuda do canhão: gira um pouco e acerta a altura se o inimigo estiver daquele lado
// certeira até 40 m; dali em diante a bala se espalha
const erroC=D=>D<40?D*.022:.9+(D-40)*.07;
function alvoC(p,dx,dz,tp){if(INI.st!=='caca')return false;const x=INI.x-p.x,z=INI.z-p.z,D=hypot(x,z),al=tp==='p'?140:95;if(D>al||(x*dx+z*dz)/D<.34)return false;miraN(p,INI,INI.v,CLE[INI.k],tp,erroC(D),0);return true}
// onde a bala pegou: casco, vela ou mastro
const A_=()=>nauA();
function acertoN(t,p){const I=INI;if(t.de===0?!(I.st==='caca'):!S.bordo||I.st!=='caca')return 0;const N=t.de?S.nav:I,c=t.de?C:CLE[I.k];for(const q of [0,.5]){const X=p.x-t.vx/30*q,Z=p.z-t.vz/30*q,a=X-N.x,b=Z-N.z,co=cos(N.r),si=sin(N.r),x=a*co-b*si,z=a*si+b*co,y=p.y-AG,H=c.H,TO=c.TO;if(abs(z)>c.oz+1.5||y>TO)continue;
    if(y<H){if(abs(x)<c.ox+.35){danoB(t,N,'casco',0,X,p.y,Z);return 2}continue}
    if(c.remos)continue;const mz=c.mz,ms_=t.de?A_().m:I.m,k=mz.findIndex(m=>abs(z-m)<(t.tp==='i'?1.1:.5));if(k>=0&&ms_[k]>0&&abs(x)<(t.tp==='i'?1:.45)){danoB(t,N,'mastro',k,X,p.y,Z,y<H+3);return 2}
    if(mz.some((m,i)=>ms_[i]>0&&abs(z-m-.3)<1.4)&&abs(x)<(c.oz>5?c.ox*1.25:2.2)&&!t.vl){t.vl=1;danoB(t,N,'vela',0,X,p.y,Z)}}return 0}
function danoB(t,N,onde,i,X,Y,Z,base){const I=INI,A=nauA(),pn=t.tp==='p',hp=t.de?C.hp:CLS[I.k].hp,o=t.de?A:I;for(let k=0;k<9;k++)pof(X,Y,Z,(random()-.5)*6,1+random()*4,(random()-.5)*6,1,.08+random()*.13,onde==='vela'?0xf1e2c0:k%3?0x9a6234:0x5e3524);estouro(t.de?.4:.25,.25,1.3);
  if(onde==='casco'){const d=(pn?12:5)/hp*100,G=t.de?nv:nE,q=G.worldToLocal(new V3(X,Y,Z)),on=[q.x<0?-1:1,cl(q.y,-.3*(t.de?C:CLE[I.k]).cl,(t.de?C:CLE[I.k]).H*.8),q.z];if(!t.de)novoFuro(I.fu,...on,(CLE[I.k].oz>5?.95:.42)*(pn?1:.7));if(t.de){danoN(d,t.tp,on);NAU.roll+=(random()<.5?-1:1)*.05;navigator.vibrate&&navigator.vibrate(60)}else{I.c=max(0,I.c-d);flut(pn?'balap':'balai','−'+Math.round(d)+'%')}}
  if(onde==='vela'||onde==='mastro'){furaVela(t.de?C:CLE[I.k],t.de?(A.fv||=[]):I.fv,X,Y,Z,(pn?.3:.75)*(hp<100?.55:1));const v=(pn?3:12)*fvmN(hp);if(t.de)A.v=max(0,A.v-v);else I.vl=max(0,I.vl-v)}
  if(onde==='mastro'){const d=(pn?3:20)*(base?2:1)*fvmN(hp);if(t.de){if(A.m[i]>0){A.m[i]=max(0,A.m[i]-d);if(!A.m[i])quebraM(A,i)}}else if(I.m[i]>0){I.m[i]=max(0,I.m[i]-d);if(!I.m[i]){aviso('O mastro dele caiu!',3);sfx('mastro')}}}
  if(!t.de){if(I.c<=0)afundaI();else if(I.c<=limR()&&!I.dec){I.dec=1;if(random()<.8)rendeI()}else if(I.c<=10&&I.m.every(m=>m<=0))rendeI()}hudT_=0}
function afundaI(){const I=INI;if(I.st==='afunda')return;I.st='afunda';I.t=0;S.ini=S.dia;aviso('Você afundou o navio inimigo! Recolha o que boiar.',5);SOM.meta();S.fez.afundou=(S.fez.afundou||0)+1;let i=0;for(const k in I.carga){const n=ceil(I.carga[k]*.6);if(!n)continue;const a=i++*1.6+random(),m=mod(i%2?'barril':'tralha');m.scale.setScalar(i%2?1.4:.8);CXS.push({x:I.x+cos(a)*(5+random()*5),z:I.z+sin(a)*(5+random()*5),k,n,m,t:0})}salvar()}
function rendeI(){const I=INI;I.st='lado';I.t=0;bandE.visible=true;I.ls=sin(atan2(I.x-S.nav.x,I.z-S.nav.z)-S.nav.r)>0?1:-1;S.ini=S.dia;aviso('Bandeira branca! Ele se rendeu.',4);SOM.meta()}
// o jogador se rende
function rendeN(){const I=INI;I.st='lado';I.t=0;I.eu=1;poeBand(bandN,C);I.ls=sin(atan2(I.x-S.nav.x,I.z-S.nav.z)-S.nav.r)>0?1:-1;S.ini=S.dia;aviso('Bandeira branca içada. Ele está encostando.',4)}
const podeRender=()=>INI.st==='caca'&&nauA()&&(nauA().c<=10||nauA().a>=80);
function painelR(){const I=INI,A=nauA(),val=o=>Object.entries(o).reduce((a,[k,n])=>a+(VENDE[k]||0)*n,0),gr=o=>`<div class="gr po">${Object.entries(o).filter(([,n])=>n>0).map(([k,n])=>tl(k,NOME[k],n,'')).join('')||'<span>Vazio</span>'}</div>`;
  if(I.eu){const v=val(A.p);return`<div class="sep">${ic('barril')}Sua carga</div>${gr(A.p)}<div class="gr acn">${bt('rend:metade','moeda','Oferecer metade da carga','',v<60)}${bt('rend:tudo','caveira','Entregar tudo','')}${!S.pir&&!S.expi?bt('rend:junta','caveira','Pedir para entrar no bando',''):''}</div>${v<60?'<span>Tem pouca carga para ele aceitar um acordo.</span>':''}`}
  return`<div class="sep">${ic('barril')}Carga dele · seu porão ${soma(A.p)} de ${C.porao}</div>${gr(I.carga)}<div class="gr acn">${bt('rend:saque','saco','Saquear tudo','afunda o navio')}${bt('rend:acordo','certo','Levar metade','ganha fama')}</div>`}
function acRend(v){const I=INI,A=nauA();const leva=f=>{for(const k in I.carga){const n=ceil(I.carga[k]*f),q=cabeP(A,k,n);A.p[k]=(A.p[k]||0)+q}};
  if(v==='saque'){leva(nauA()?.bh===3?1.5:1);S.fama=(S.fama||0)-1;fecha();bandE.visible=false;I.carga={};I.eu=0;I.st='afunda';I.t=0;aviso('Carga no porão. O navio dele foi a pique.',4.5);SOM.meta()}
  if(v==='acordo'){leva(.5);S.fama=(S.fama||0)+2;fecha();I.st='foge';I.t=0;aviso('Acordo feito. Sua fama subiu.',4);SOM.meta()}
  if(v==='metade'){for(const k in A.p)A.p[k]=floor(A.p[k]/2);A.c=max(A.c,8);A.a=min(A.a,60);fecha();I.eu=0;I.st='foge';aviso('Ele levou metade e foi embora.',4.5)}
  if(v==='junta'){for(const k in A.p)A.p[k]=0;A.c=max(A.c,8);A.a=min(A.a,60);S.cvt=1;fecha();I.eu=0;I.st='foge';aviso('Ele levou a carga e poupou você: Na ilha, procure a Beata do Casco.',7)}
  if(v==='tudo'){for(const k in A.p)A.p[k]=0;fecha();I.eu=0;I.st='foge';A.sg=0;afundaN(A)}
  hudT_=0;salvar()}
$('bus').insertAdjacentHTML('beforeend','<g id="vi" style="display:none"><path d="M100 -13l12 22-12-6-12 6z" fill="#d8321e" stroke="#fff1cf" stroke-width="3" stroke-linejoin="round"/></g>');
let viH='';function setaI(){const on=INI.st==='caca'&&!!S.bordo,h=on?Math.round((S.nav.r-atan2(INI.x-S.nav.x,INI.z-S.nav.z))*57.2958):'';if(h===viH)return;viH=h;$('vi').style.display=on?'':'none';if(on)$('vi').setAttribute('transform',`rotate(${h} 100 100)`)}
