// ===================== TRIPULAÇÃO E AVARIA (31/12/2026, pedido do dono): água por furo, furo tapado um a um, mastro erguido no mar, âncora, e cada marujo fazendo o seu serviço à vista de todos =====================
Object.assign(NOME,{ancora:'Âncora'});
// ---------- água: cada furo aberto que a linha d'água alcança bebe. 1 furo enche em 6 min, 3 em 2 min, 6 em 1 min
const furosA=A=>(A&&A.fu||[]).filter(f=>!f[4]),bebeF=(f,F,c)=>{const y=f[1]+(F?.y||0)+f[0]*c.ox*(F?.q||0),h=c.oz>5?1.3:.55;return y<=.15?1:y<h?1-.75*(y-.15)/(h-.15):0},vazaA=(A,F,c)=>A.c<=0?5:furosA(A).reduce((s,f)=>s+bebeF(f,F,c),0)*.28;
let bldT=0,fgA=0;const fvmN=hp=>cl(190/hp,.35,1);
function esgota(q){const A=nauA();if(!A||bldT>0||A.a<=0)return false;bldT=1;if(A.c<=0){aviso('O casco se foi. Abandone o navio!',3);return false}A.a=max(0,A.a-q);return true}
// ---------- tapar furo: um por vez, ao lado dele
const semAndar=()=>!!(C.remos||C.senta),custoF=()=>({madeira:S.prof.carp?1:2});
function furoP(){const A=nauA(),B=S.bordo;if(!A||!B||PU)return null;const L=furosA(A);if(!L.length)return null;if(semAndar())return L[0];if(B.l)return null;let m=null,d=2.3;for(const f of L){const e=abs(cl(f[2],C.z0+.4,C.z1-.4)-B.z)+(f[0]*B.x<-.35?9:0);if(e<d){d=e;m=f}}return m}
const ondeF=f=>(f[2]>C.oz*.33?'na proa':f[2]<-C.oz*.33?'na popa':'no meio')+(f[0]>0?', à esquerda':', à direita');
function fimF(f){const A=nauA();if(!A||!A.fu)return;const r=A.fu.find(q=>!q[4]&&q[0]===f[0]&&abs(q[1]-f[1])<.02&&abs(q[2]-f[2])<.02);if(!r)return;if(!temN(custoF()))return aviso('Falta material: '+custoAv(custoF())+'.',3);gastaN(custoF());r[4]=1;if(A.c<80)A.c=min(80,A.c+(S.prof.carp?9:6));SOM.bate();if(CAJ)certo(CAJ.p,{k:'f',l:f[0],y:f[1],z:f[2]});const n=furosA(A).length;aviso(n?`Furo tapado. ${n>1?'Faltam '+n:'Falta 1'}.`:'Todos os furos estão tapados.',2.5);hudT_=0;if(!CAJ)salvar()}
let TPF=null;function comecaF(f){if(TPF||!f)return;if(!temN(custoF()))return aviso('Falta material: '+custoAv(custoF())+'.',3);TPF={f,t:2.4,s:0,x:S.bordo.x,z:S.bordo.z};if(!semAndar()){S.bordo.r=f[0]*PI/2;gesto('fixing-kneeling',1.2,0,.5)}}
function furoT(dt){bldT=max(0,bldT-dt);if(!TPF)return;if(!S.bordo||hypot(S.bordo.x-TPF.x,S.bordo.z-TPF.z)>.7||painel){TPF=null;return}TPF.t-=dt;if((TPF.s-=dt)<0){TPF.s=.55;SOM.bate()}if(TPF.t<=0){const f=TPF.f;TPF=null;fimF(f)}}
// ---------- mastro caído: ergue-se um de emergência, parado e sem inimigo por perto
const CMS={madeira:6,corda:2};
function ergueM(i){const A=nauA();if(!A||A.m[i]>0||!temN(CMS))return;gastaN(CMS);A.m[i]=35;[0,160,320].forEach(t=>setTimeout(SOM.bate,t));aviso('Mastro de emergência de pé. No estaleiro ele fica novo.',4);hudT_=0;if(!CAJ)salvar()}
// ---------- âncora: segura o navio. Solta correndo, ele prende de tranco e gira
let anA=0;function ancora(v){const A=nauA();if(!A||C.remos)return;if(CAJ)return certo(CAJ.p,{k:'h',v});poeAn(A,v)}
function poeAn(A,v){if(!!A.an===!!v)return;A.an=v?1:0;sfx('corda');if(v){const p=nvM(.8,C.pr-1.2);if(NAU.v>5&&S.bordo){NAU.w+=(NAU.w>=0?1:-1)*min(1.3,NAU.v*.11);NAU.roll+=.14;estouro(.4,.3,.7);danoN(4,0);aviso('A âncora prendeu de tranco!',3)}else aviso('Âncora no fundo. O navio fica aqui.',3);for(let i=0;i<14;i++)pof(p[0]+(random()-.5),AG+.2,p[1]+(random()-.5),(random()-.5)*2.4,2+random()*3,(random()-.5)*2.4,1,.14+random()*.16,0xf4fffb);sfx('mergulho',1,p[0],p[1],90)}else aviso('Âncora recolhida.',2.5);hN_='';salvar()}
function ancT(dt,A,f){if(!A.an)return f;if(f>.2&&(anA-=dt)<0){anA=7;aviso('A âncora está no fundo. Recolha para sair.',3)}CRZ=0;NAU.v=max(0,NAU.v-dt*(1.5+NAU.v*1.6));NAU.lat=0;return 0}
const cabAn=new THREE.MeshLambertMaterial({color:0xb79a68});function caboAn(h,c,G,on){let m=h.anM;if(!on||c.oz<3){if(m)m.visible=false;return}if(!m){m=h.anM=new THREE.Mesh(new THREE.CylinderGeometry(.06,.06,1,5),cabAn);G.add(m)}m.visible=true;const a=[c.ox*.34,c.H*.72,c.oz*.86],b=[c.ox*.5,-2.2,c.oz*1.32],d=gV_.set(b[0]-a[0],b[1]-a[1],b[2]-a[2]),l=d.length();m.position.set((a[0]+b[0])/2,(a[1]+b[1])/2,(a[2]+b[2])/2);m.scale.set(1,l,1);m.quaternion.setFromUnitVectors(EIXY,d.normalize())}
const EIXY=new V3(0,1,0);
// ---------- quem faz o quê. b balde, m martelo, c canhão, v vigia, V vigia com luneta, r vela, p à toa, s segura
function tarefas(A){const G=S.trp;if(!G||C.oz<=5)return'';const n=min(4,nTrp()),R=[];const q={p:G.p,c:G.c,a:G.a};for(const k of ['p','c','a','p','c','a','p','c','a','p','c','a'])if(R.length<n&&q[k]>0){q[k]--;R.push(k)}
 if(avT_>0&&sgT<=0||sgT>0)return's'.repeat(n);const luta=INI.st==='caca'||CANH.some(c=>c.rec>0),fu=furosA(A).length,mst=A.m[0]>0;let bal=A.a>1,mar=fu>0||A.m.some(m=>m>0&&m<60),vig=mst&&!luta;
 return R.map(k=>{if(k==='p'){if(bal){bal=false;return'b'}if(mar){mar=false;return'm'}if(A.a>30)return'b';return NAU.v>2?'r':'p'}if(k==='c'){if(luta&&CANH.some(c=>c.visible))return'c';if(A.a>40)return'b';return'p'}if(vig){vig=false;return S.luneta?'V':'v'}return luta?'c':'r'}).join('')}
// o apoio trabalha de verdade: tira água e tapa furo com a madeira do porão
let mjT=0;function apoioT(dt,A){const p=forT('p');if(!p||painel&&!mareP())return;if(A.a>0&&A.c>0)A.a=max(0,A.a-p*.22*dt);const L=furosA(A);if(!L.length){mjT=0;return}mjT+=dt*p;if(mjT<13)return;mjT=0;const f=L.sort((a,b)=>a[1]-b[1])[0];if(!temN({madeira:1})){if(!A.avm){A.avm=1;setTimeout(()=>A.avm=0,40000);aviso('Os marujos pedem madeira para tapar os furos.',3.5)}return}gastaN({madeira:1});f[4]=1;if(A.c<80)A.c=min(80,A.c+4)}
// ---------- os bonecos: iguais no meu navio e no navio do amigo
const FMJ=[{rs:0,pe:0x8a5a3c,cab:3,cc:0x20140e,bb:3,tp:1,c1:0xf2e8d2,c3:0x3f6f8a,ch:0,ln:1,c4:0xc0392b},{rs:2,pe:0xc98d64,cab:0,cc:0x5a3a24,bb:4,tp:3,c1:0xb0503a,c3:0x4a4038,ch:0,ln:0},{rs:1,pe:0x6a4430,cab:4,cc:0x14100e,bb:0,tp:1,c1:0x3f6f5a,c3:0xd9c39a,ch:0,ln:1,c4:0xe0a83a},{rs:1,pe:0xb07a55,cab:2,cc:0x2a1a10,bb:2,tp:1,c1:0x3f5f86,c3:0x5a4636,ch:0,ln:0}];
const LUNP=[[cil(.05,.04,.26,8),0x5b3018,[0,0,.2],[PI/2,0,0]],[cil(.036,.032,.42,8),0xd9a441,[0,0,-.12],[PI/2,0,0]]];
const BALP=[[cil(.17,.13,.27,9),0xa9713d,[0,-.27,0]],[cil(.178,.17,.035,9),0x5a5f66,[0,-.17,0]],[cil(.145,.14,.035,9),0x5a5f66,[0,-.35,0]],[cil(.15,.15,.02,9),0x7fc4d6,[0,-.145,0]],[box(.02,.16,.02),0x3a2f28,[.15,-.07,0],[0,0,.7]],[box(.02,.16,.02),0x3a2f28,[-.15,-.07,0],[0,0,-.7]],[box(.2,.022,.022),0x3a2f28,[0,-.01,0]]],MARP=[[cil(.018,.022,.36,6),0x8a5a2c,[0,.08,0]],[box(.06,.06,.17),0x5a5f66,[0,.25,.01]]];
function novoMj(i,G){const o=corpo(FICHA(FMJ[i]),{},MAT);o.bot=1;o.rem={e:{a:0,s:0},at:random()*2,rt:1};G.add(o.g);AVS.add(o);o.fer={};return o}
const FERR={b:'balde',m:'martelo'};
function ferrMTr(o,k){for(const q in o.fer)o.fer[q].visible=q===k;if(!k||o.fer[k])return;let m;m=peca({V:LUNP,b:BALP,m:MARP}[k],new THREE.Group()).parent;if(k==='V'){m.position.set(.03,-.1,.16);m.rotation.x=PI/2}else if(k==='b')m.position.set(.03,-.08,.05);else{m.position.set(.032,-.078,.1);m.rotation.x=PI/2}o.bD.m.add(m);o.fer[k]=m}
// entre um canhão e outro, nunca em cima dele
const vaoM=(c,s,z)=>{for(let n=0;n<3;n++)for(const q of c.CANH)if(q.visible!==false&&q.s===s&&abs(q.position.z-z)<.8)z=q.position.z+(z>=q.position.z?.82:-.82);return cl(z,c.z0+.4,c.z1-.4)};
function lugarM(c,A,t,i){const w=z=>max(.4,faixaN(c.hw,z)-.62),s=i%2?1:-1;if(t==='v'||t==='V')return c.gav?[0,c.gav.z+.36,c.gav.y,null]:null;
 if(t==='c'){const L=c.CANH.filter(q=>q.visible!==false);const q=L[(i*3+1)%max(1,L.length)];if(q)return[q.position.x-q.s*1.35,q.position.z,null,q.s*PI/2]}
 if(t==='m'){const f=furosA(A)[0],q=f?f[0]:.4,z=f?vaoM(c,q,cl(f[2],c.z0+.6,c.z1-.6)):(c.gav?.z||0)+.9;return[q*w(z),z,null,f?q*PI/2:PI]}
 if(t==='b'){const z=vaoM(c,s,lerp(c.z0,c.z1,[.56,.46,.66,.5][i]));return[s*(w(z)-.5),z,null,s*PI/2]}
 if(t==='r'){const z=vaoM(c,s,(c.gav?.z||0)-.5-i*.3);return[s*w(z)*.8,z,null,s*PI/2]}
 const z=lerp(c.z0,c.z1,[.62,.4,.8,.5][i]);return[s*c.ox*.5,z,null,s*PI/2+.5]}
const ANM={b:'shovel-dig',m:'fixing-kneeling',c:'push',v:'idle-foldarms',V:'pistol-idle-aim',r:'rope-pull',p:'idle-foldarms',s:'crouch-idle'};
function tripD(h,c,G,A,dt,perto){const tr=perto&&c.oz>5&&movOk?A.tr||'':'',L=h.mj||=[];for(let i=0;i<max(L.length,tr.length);i++){let o=L[i];if(i>=tr.length){if(o)o.g.visible=false;continue}if(!o||o.pai!==G){if(o)o.g.removeFromParent();o=L[i]=novoMj(i,G);o.pai=G}if(!o.g.visible||o.cl!==c.k){o.g.visible=true;o.cl=c.k;o.px=undefined}
  let t=tr[i];if(/[vV]/.test(t)&&!(A.m[0]>0))t='p';const D=lugarM(c,A,t,i)||[0,0,null,0],gz=c.gav?.z||0,alto=D[2]!=null;let [tx,tz]=D;
  if(o.px===undefined){o.px=tx;o.pz=tz;o.py=alto?D[2]:c.hN(tx,tz);o.pr=D[3]||0}
  const conv=c.hN(o.px,o.pz),noAlto=o.py>conv+1.2,e=o.rem.e;let a=null,ar=D[3];
  // sobe e desce pelo mastro da gávea
  if(alto!==noAlto||alto&&o.py<D[2]-.02){const bx=0,bz=gz-.62,d=hypot(o.px-bx,o.pz-bz);if(!noAlto&&!o.sb&&d>.3){tx=bx;tz=bz}else{o.sb=1;o.px=bx;o.pz=bz;o.pr=0;const y1=alto?D[2]:c.hN(bx,bz);o.py+=cl(y1-o.py,-dt*1.7,dt*1.7);a='climb-ladder';tx=bx;tz=bz;ar=0;if(abs(o.py-y1)<.02){o.sb=0;if(alto){o.px=D[0];o.pz=D[1]}else o.py=y1}}}else if(alto){tx=o.px;tz=o.pz;ar=sin(performance.now()/3400+i)*2.2}
  const dx=tx-o.px,dz=tz-o.pz,d=hypot(dx,dz);if(!a&&d>.12){const k=min(d,dt*1.7);o.px+=dx/d*k;o.pz+=dz/d*k;ar=atan2(dx,dz);a='walk';o.py=c.hN(o.px,o.pz)}if(!a&&!alto)o.py=c.hN(o.px,o.pz);
  const fer=a?null:t==='b'?'b':t==='m'?'m':t==='V'?'V':null;a||=ANM[t];if(e.a!==a){e.a=a;o.rem.at=0}ferrMTr(o,fer);if(ar!=null)o.pr=wr(o.pr+wr(ar-o.pr)*min(1,dt*6));o.g.position.set(o.px,o.py,o.pz);o.g.rotation.set(0,o.pr,0);
  // o balde vira e a água cai do lado de fora; o martelo bate
  if(a==='shovel-dig'){const f=o.rem.at/MOVI[a].d,j=f>.52&&f<.95;if(j&&!o.jg&&A.a>0){const s=o.px<0?-1:1,p=G.localToWorld(gV_.set(o.px+s*1,o.py+1,o.pz));for(let k=0;k<8;k++)pof(p.x+(random()-.5)*.4,p.y,p.z+(random()-.5)*.4,sin(G.rotation.y+s*PI/2)*(1.4+random()),.6+random(),cos(G.rotation.y+s*PI/2)*(1.4+random()),.9,.09+random()*.08,0xbfe6ee)}o.jg=j}
  if(a==='fixing-kneeling'&&(o.bt=(o.bt||0)-dt)<0){o.bt=.7;const p=o.g.getWorldPosition(gV_);if(hypot(p.x-S.eu.x,p.z-S.eu.z)<14)sfx('bate',.5,p.x,p.z,18)}}}
function tripT(dt){const A=nauA();furoT(dt);if(!A){for(const o of C0MJ.mj||[])o.g.visible=false;return}if(S.bordo&&!CAJ)A.tr=tarefas(A);const on=!!S.bordo&&!NAU.nf;tripD(C0MJ,C,nv,A,dt,on);caboAn(C0MJ,C,nv,!!A.an);if(on&&!CAJ&&A.tr)apoioT(dt,A)}
const C0MJ={mj:[]},MJF=C0MJ.mj;
// ---------- ações a bordo
function acoesTr(A){if(!S.bordo||PU)return A;const a=nauA(),f=furoP();if(!a)return A;if(f)A.unshift({d:-1.6,t:'Tapar o furo',s:2.4,f:()=>fimF(f),pode:temN(custoF())});if(!S.bordo.l&&!noMarI()&&NAU.v<2)a.m.forEach((m,i)=>{if(m<=0&&C.mz[i]!==undefined&&hypot(S.bordo.x,S.bordo.z-C.mz[i])<2)A.unshift({d:-1.4,t:'Erguer o mastro',s:4,f:()=>ergueM(i),pode:temN(CMS)})});
 if(!C.remos&&!S.bordo.l&&S.bordo.z>C.z1-2.2)A.push({d:.8,t:a.an?'Recolher a âncora':'Lançar a âncora',s:1.2,f:()=>ancora(a.an?0:1),pode:true});return A}
// corda de balançar do navio com um amigo pendurado
const crdJ=(c,p,x,y,z)=>{if(!c.crd)return;const on=p.e?.a==='rope-swing';if(p.crq&&!on){p.crq.c.rotation.x=0;p.crq.c.scale.y=1;p.crq=null}if(!on)return;const q=c.crd.reduce((a,b)=>abs(b.lx-x)<abs(a.lx-x)?b:a);p.crq=q;q.c.rotation.set(-atan2((x-q.lx)*q.s,max(.5,q.ly-y-1.88)),q.s*PI/2,0);q.c.scale.y=q.k};
