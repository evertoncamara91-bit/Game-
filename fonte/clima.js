// ===================== CLIMA: quatro estações (sem neve por enquanto), tempo que muda no dia, chuva, neblina e raio =====================
// S.cli = {k: tempo de agora, h: horas até mudar}; S.chuva continua valendo para o resto do jogo (roça, fogueira, sons)
const ESTA=['Primavera','Verão','Outono','Inverno'],DEST=6,estacao=(d=S.dia)=>floor(max(0,d-1)/DEST)%4;
const TEMPO={sol:[6,14],nublado:[3,7],garoa:[2,5],chuva:[2,5],temporal:[1.6,3.4],neblina:[2,4]},PESO_C=[{sol:50,nublado:22,garoa:16,chuva:12},{sol:55,nublado:13,chuva:12,temporal:20},{sol:45,nublado:30,garoa:10,chuva:7,neblina:8},{sol:35,nublado:28,garoa:17,neblina:20}],MOLHA={garoa:.3,chuva:.7,temporal:1};
// cor do chão, do mato e das copas em cada estação
const CORE=[[[1,1.01,.97],[1,1.05,.95]],[[1.16,1.02,.74],[.95,1,.8]],[[1.36,.9,.5],[1.75,.82,.45]],[[.84,.88,.95],[.86,.8,.84]]];
const CLV={n:0,r:0,f:0,rt:4,e:-1,c:[new THREE.Color(1,1,1),new THREE.Color(1,1,1)],pt:0,bolt:null,bt:0,fog:null};
function sorteiaC(){const m=MOLHA[S.cli?.k],W=m?{sol:60,nublado:40}:PESO_C[estacao()];let t=random()*Object.values(W).reduce((a,b)=>a+b),k='sol';for(const q in W)if((t-=W[q])<0){k=q;break}if(k==='neblina'&&S.h>10&&S.h<18)k='nublado';poeC(k)}
function poeC(k,h){const [a,b]=TEMPO[k];S.cli={k,h:h??a+random()*(b-a)};S.chuva=MOLHA[k]?S.cli.h:0}
function climaH(h){if(!S.cli)S.cli=S.chuva>0?{k:'chuva',h:S.chuva}:{k:'sol',h:7};const e=estacao();if(CLV.e>=0&&CLV.e!==e&&rodando)aviso('Chegou '+(e===0?'a ':'o ')+ESTA[e].toLowerCase()+'.',4);CLV.e=e;if((S.cli.h-=h)<=0)sorteiaC()}
function climaT(dt){const c=S.cli?.k||'sol',m=S.chuva>0?MOLHA[c]||.7:0,k=MOLHA[c]&&!m?'nublado':c,k1=min(1,dt*.55);CLV.n+=((m?.55+.45*m:k==='nublado'?.5:k==='neblina'?.4:0)-CLV.n)*k1;CLV.r+=(m-CLV.r)*k1;CLV.f+=((k==='neblina'?1:m*.38)-CLV.f)*k1;{const a=m>0?.62+.38*m:0;CLV.mo=(CLV.mo||0)+cl(a-(CLV.mo||0),-dt/26,dt/20)}CLV.po=cl((CLV.po||0)+(m>0?dt/42*(.35+m):-dt/110),0,1);pingosC(dt,m);if(CLV.r<.01&&!m)CLV.r=0;if(CLV.n<.004)CLV.n=0;
 {const o=DEN?0:Math.round((CLV.r>.75?.26*(CLV.r-.4)/.6:CLV.r*.13)*(1-luz*.5)*50)/50;if(o!==sombN){sombN=o;sombT.style.opacity=o}}
 if(!MI.L&&!LNT.on){CLV.fog||=[scene.fog.near,scene.fog.far];scene.fog.near=lerp(CLV.fog[0],7,CLV.f);scene.fog.far=lerp(CLV.fog[1],82,CLV.f)}
 const e=estacao(),q=CLV.e0===undefined?1:min(1,dt*.4);CLV.e0=e;CORE[e].forEach((v,i)=>{const C_=CLV.c[i];C_.r+=(v[0]-C_.r)*q;C_.g+=(v[1]-C_.g)*q;C_.b+=(v[2]-C_.b)*q});MATC.color.copy(CLV.c[0]);MATG.color.copy(CLV.c[0]);MATF.color.copy(CLV.c[0]);for(const M of [MATV,MATP])M.color.copy(CLV.c[1]);
 if(!rodando||painel)return;
 // folha caindo no outono, pétala na primavera
 if(!DEN&&!dnI&&(e===2||e===0)&&!m&&(CLV.pt-=dt)<0){CLV.pt=e===2?.3:.8;const P=S.eu,a=random()*6.28,d=3+random()*13,x=P.x+cos(a)*d,z=P.z+sin(a)*d;if(alt(x,z)>AG+.3&&abs(x)<195)pof(x,alt(x,z)+3+random()*2.5,z,sin(VTO.a)*(.8+VTO.f)+(random()-.5),-.75,cos(VTO.a)*(.8+VTO.f)+(random()-.5),3.4,e===2?.1:.07,e===2?[0xd9772e,0xc9502a,0xe0a83a][floor(random()*3)]:[0xf3a6c0,0xffe3ec][floor(random()*2)])}
 if(k==='temporal'&&m&&(CLV.rt-=dt)<0){CLV.rt=6+random()*13;raioC()}
 if(CLV.bolt){CLV.bt-=dt;CLV.bolt.visible=CLV.bt>.2||CLV.bt<.13;if(CLV.bt<0){scene.remove(CLV.bolt);CLV.bolt.geometry.dispose();CLV.bolt=null}}}
// ---------- raio: risca o céu, clareia um instante e o trovão chega depois, conforme a distância
const MRAI=new THREE.MeshBasicMaterial({color:0xffffff,vertexColors:true,fog:false}),luzR=document.createElement('div');luzR.id='raio';luzR.style.cssText='position:absolute;inset:0;background:#eef4ff;opacity:0;pointer-events:none';$('noite').after(luzR);const sombT=luzR.cloneNode();sombT.id='tempo';sombT.style.background='#26355f';$('noite').after(sombT);let sombN=0;
function raioC(X,Z){const P=S.eu,a=CAM.yaw+(random()-.5)*1.5,D=X==null?70+random()*110:hypot(X-P.x,Z-P.z),x=X??P.x+sin(a)*D,z=Z??P.z+cos(a)*D,y0=max(alt(cl(x,-199,199),cl(z,-199,439)),AG),L=[],liga=(p,q,w)=>{const d=[q[0]-p[0],q[1]-p[1],q[2]-p[2]],l=hypot(...d),Q=new THREE.Quaternion().setFromUnitVectors(new V3(0,1,0),new V3(...d).divideScalar(l)),E=new THREE.Euler().setFromQuaternion(Q);L.push([box(w,l*1.04,w),0xffc21f,p.map((v,i)=>(v+q[i])/2),[E.x,E.y,E.z]])};
 let p=[x+(random()-.5)*22,y0+74,z+(random()-.5)*22];const n=9,w=.5+D*.0095;for(let i=1;i<=n;i++){const t=i/n,q=[lerp(p[0],x,t*t)+(i<n?(random()-.5)*9:0),lerp(y0+74,y0,t),lerp(p[2],z,t*t)+(i<n?(random()-.5)*9:0)];liga(p,q,w*(1.15-t*.5));if(i>2&&i<8&&random()<.45){const b=[q[0]+(random()-.5)*20,q[1]-8-random()*7,q[2]+(random()-.5)*20];liga(q,b,w*.5)}p=q}
 if(CLV.bolt){scene.remove(CLV.bolt);CLV.bolt.geometry.dispose()}if(!DEN){CLV.bolt=new THREE.Mesh(geo(L),MRAI);CLV.bolt.frustumCulled=false;scene.add(CLV.bolt);CLV.bt=.34}
 const v=cl(1.25-D/210,.25,1);if(!matchMedia('(prefers-reduced-motion:reduce)').matches)luzR.animate([{opacity:0},{opacity:.34*v,offset:.12},{opacity:.12*v,offset:.4},{opacity:0}],{duration:520});
 setTimeout(()=>{estouro(.5*v,.9,1.5);som(62,2.2,'sawtooth',.075*v,28);som(96,1.1,'triangle',.11*v,38)},min(2200,D*11));
 // no alto da serra o raio pega quem está em pé
 if(X==null&&!DEN&&!S.bordo&&alt(P.x,P.z)>9&&random()<.14){raioC(P.x+1.6,P.z+1.2);const d=min(28,S.vida-6);if(d>0)levaTiro(d,{x:P.x+1,z:P.z});aviso('Um raio caiu do seu lado! Desça do alto.',4)}}
// ---------- o pingo que bate no chão: três risquinhos que saltam e somem, em volta de quem olha
const NPG=TOQUE?46:80,pgG=new THREE.BufferGeometry().setAttribute('position',new THREE.BufferAttribute(new Float32Array(NPG*18),3)),pgL=new THREE.LineSegments(pgG,new THREE.LineBasicMaterial({color:0xf4fbff,transparent:true,opacity:.85,depthWrite:false})),PGO=Array.from({length:NPG},()=>({t:9,x:0,y:0,z:0,a:0}));pgL.frustumCulled=false;pgL.visible=false;scene.add(pgL);
function pingosC(dt,m){const v=m>0&&!DEN&&!SL&&!dnI&&rodando&&!painel;pgL.visible=v;if(!v)return;const A=pgG.attributes.position.array,P=S.eu,n=ceil(NPG*min(1,.35+m*.65));for(let i=0;i<NPG;i++){const o=PGO[i];o.t+=dt*4.2;if(o.t>=1){if(i>=n){A.fill(-999,i*18,i*18+18);continue}const d=1.5+random()*random()*17,a=CAM.yaw+(random()-.5)*2.6;o.x=P.x+sin(a)*d;o.z=P.z+cos(a)*d;const h=deck(o.x,o.z)??alt(o.x,o.z);o.y=max(h,AG+.06)+.02;o.t=random()*.4;o.a=random()*6.28}
 const r=.03+o.t*.13,h=.15*4*o.t*(1-o.t);for(let k=0;k<3;k++){const b=o.a+k*2.09,c=cos(b),s=sin(b),j=i*18+k*6;A[j]=o.x+c*r;A[j+1]=o.y+h;A[j+2]=o.z+s*r;A[j+3]=o.x+c*(r+.035);A[j+4]=o.y+h+.05*(1-o.t*1.6);A[j+5]=o.z+s*(r+.035)}}pgG.attributes.position.needsUpdate=true}
// o risco da chuva não ganha contorno: antes parecia vareta preta
chuva.material.depthWrite=false;chuva.material.opacity=.9;
