// ===================== ARROMBAR À VISTA (31/12/2026, pedido do dono): enquanto alguém mexe em porta, baú ou cofre, quem está perto vê a pessoa ajoelhada na fechadura =====================
// Cada um manda na própria tranca. Vai no recado de posição, campo z (só enquanto a tela da gazua ou da senha está aberta): [ferramenta, avanço, altura da gazua, tensão, giro, chave presa, lance, altura da fechadura, distância]
// lance: 0 nada, 1 a gazua quebrou, 2 abriu. Quem entra no meio já recebe assim.
let CHZ=null;
// onde fica a fechadura: x, z, altura no mundo e a que distância a pessoa se ajoelha
function lugZ(){const id=painel==='gaz'?GZN?.id:SENS?(SENS.id):null;if(!id)return null;let m;
 if(id==='igr'){const [x,z]=locI(...COF);return{x,z,Y:yIG+.72,d:1.22}}
 if(id==='bco'){const [x,z]=locS(BCO,0,1.9);return{x,z,Y:alt(...BCP)+.84,d:1.5}}
 if(id==='ilh'||id==='band'){const [x,z]=id==='ilh'?BAU:[CB.bx,CB.bz];return{x,z,Y:alt(x,z)+.62,d:1.24}}
 if(m=/^(b?)(c\d+)$/.exec(id)){const s=CASC.find(q=>q.id===m[2]);if(!s)return null;if(m[1]){const b=s.mv.find(q=>q[0]==='bau'),[x,z]=locS(s,b[1],b[2]);return{x,z,Y:s.y+.42,d:.95}}const [x,z]=locS(s,0,s.p-.35);return{x,z,Y:s.y+.76,d:1.07}}
 return null}
// chega perto da fechadura e vira para ela; a parede e os móveis continuam barrando
function chegaZ(dt){if(painel!=='gaz'&&painel!=='senha'||DEN||S.bordo||S.mont||nadando||painel==='gaz'&&!GZN){CHZ=null;return}
 const P=S.eu,c=CHZ||={t:0,l:lugZ(),at:random()*2,g:0},l=c.l;c.t+=dt;c.at+=dt;let D=.72;
 if(l){const dx=l.x-P.x,dz=l.z-P.z,d=hypot(dx,dz)||1;P.r=wr(P.r+wr(atan2(dx,dz)-P.r)*min(1,dt*9));if(c.t<1.3&&abs(d-l.d)>.03){const x=P.x,z=P.z,q=cl(d-l.d,-1.8*dt,1.8*dt);P.x+=dx/d*q;P.z+=dz/d*q;bate(P,.3);if(!SL&&alt(P.x,P.z)<AG-.3&&alt(P.x,P.z)<alt(x,z)){P.x=x;P.z=z}}D=.72+max(0,d-l.d)}
 const raso=!SL&&chaoP(P.x,P.z)<AG-.25;c.id=raso?'idle-a':'fixing-kneeling';
 const y=l?cl(l.Y-eu.position.y,.35,1.2):/^b/.test(GZN?.id||SENS?.id)?.45:.9,g=painel==='gaz'?GZN:null;
 if(g)c.z=[1,cl((g.px-84)/(TZ.x1-60)),cl(g.h/60,-.5,1.4),cl(g.ten),min(g.gl,g.gr),g.te?1:0,g.cai?1:g.abre?2:0,y,D];
 else{const n=SENN.join();if(n!==c.n){if(c.n!=null)c.g+=.5;c.n=n}c.z=[0,.5,0,0,c.g,1,0,y,D]}}
const limpaZ=z=>Array.isArray(z)&&z.length>8?[z[0]?1:0,...[[0,1],[-.5,1.4],[0,1],[0,999],[0,1],[0,2],[.35,1.2],[.4,1.6]].map(([a,b],i)=>cl(nuJ(z[i+1]),a,b))]:null;
// a pose, igual para mim e para quem me vê
function trancaM(a,z,id,t){return{id,t,k:5,solto:id==='fixing-kneeling'?1:0,pos:a=>maosZ(a,z,t)}}
const gzMao=o=>o.tz||=(()=>{const g=new THREE.Group(),p=new THREE.Group(),c=new THREE.Group();peca([[box(.022,.022,.09),0x8a4a22,[0,0,-.03]],[box(.011,.011,.17),0xc9d2dc,[0,0,.09]],[box(.011,.03,.011),0xc9d2dc,[0,.012,.172]]],p);peca([[box(.012,.012,.13),0x6d7884,[0,0,.05]],[box(.012,.07,.012),0x6d7884,[0,-.03,-.015]]],c);g.add(p,c);g.p=p;g.c=c;o.g.add(g);return g})();
const soZ=o=>{if(o.tz)o.tz.visible=false};
function maosZ(a,z,t){const [gz,px,h,ten,gi,te,lan,y,D]=z,P=a.P,G=a.G,I=IXA,J=a.M.J,n=performance.now()/1000;a.zk=n-(a.zn||0)>.7?0:min(1,(a.zk||0)+min(.3,n-a.zn)*3.5);a.zn=n;const k=a.zk*a.zk*(3-2*a.zk);
 // tronco mais em pé quando a fechadura é alta, e o rosto nela
 {const u=k*cl((y-.4)/.6)*.62;for(const [b,f] of [['spine',.3],['spine-1',.35],['chest',.35],['head',.35]])if(I[b]!=null){eixQ(gXA,0,1,0,0,-u*f);mulQ(UQ,0,a.L,I[b]*4,gXA,0);a.L.set(UQ.subarray(0,4),I[b]*4)}doLocal(a);cadeia(a)}
 const al=max(P[I['upper_arm.L']*3+2],P[I['upper_arm.R']*3+2]),fz=min(D-.17,al+.44),tr=lan===1?0:sin(n*38)*ten*.007,gg=gz?gi:sin(gi*2.6)*.6,sL=Math.sign(J[I['hand.L']*3])||1;
 const alvo={L:[sL*(.075+(gz?0:.03)),y-.045-gg*.05,fz-.015],R:[-sL*(.045+(lan===1?.07:0)),y+.005+(gz?h*.05-gg*.04:gg*.03)+tr+(gz?0:sin(n*5)*.004),fz-.05+px*.06-(lan===1?.13:0)+(lan===2?.05:0)]};
 for(const s of ['L','R']){const i=I['upper_arm.'+s],j=I['forearm.'+s],f=I['hand.'+s],e=I['dedos.'+s],q=s==='L'?sL:-sL,T=alvo[s].map((v,m)=>lerp(P[f*3+m],v,k));
  dobra2(a,i,j,f,a.M.la,a.M.lb,T,[P[i*3]+q*.32,P[i*3+1]-.42,P[i*3+2]-.05]);
  // mão apontada para a fechadura, dedos fechados na ferramenta
  giraV(G,f*4,J[e*3]-J[f*3],J[e*3+1]-J[f*3+1],J[e*3+2]-J[f*3+2],v1A);let l=hypot(v1A[0],v1A[1],v1A[2])||1;for(let m=0;m<3;m++)v1A[m]/=l;const w=[-q*.45,s==='L'?.1:-.08,1];l=hypot(...w);for(let m=0;m<3;m++)v2A[m]=lerp(v1A[m],w[m]/l,k);l=hypot(v2A[0],v2A[1],v2A[2])||1;for(let m=0;m<3;m++)v2A[m]/=l;arco(UQ,v1A,v2A);mulQ(TQ2,0,UQ,0,G,f*4);for(let m=0;m<4;m++)G[f*4+m]=TQ2[m];dedosA(a,s,.62*k+.2);dedoP(a,s)}
 if(gz&&k>.6){const g=gzMao(a.o),R=I['dedos.R']*3,L=I['dedos.L']*3;g.visible=true;g.p.visible=lan!==1;g.p.position.set(P[R],P[R+1]+.012,P[R+2]+.02);g.p.rotation.set(cl((P[R+1]-y)*2+ten*.25,-.5,.5),cl(-P[R]*3.2,-.6,.6),0);g.c.visible=!!te;g.c.position.set(P[L],P[L+1]+.012,P[L+2]+.02);g.c.rotation.set(-.12,cl(-P[L]*3.2,-.6,.6),gi*1.1)}}
