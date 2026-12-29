
// ===================== MAR VIVO: vento, maré, ondas e correnteza =====================
// tudo sai do relógio do jogo: não precisa salvar nada, e quem dorme acorda com outro vento
const horaM=()=>S.dia*24+S.h,VTO={a:0,f:.6,ok:0},MR={n:0,c:0};
const ventoEm=t=>({a:.9+t*.04+1.1*sin(t*.09)+.25*sin(t*.23+2),f:cl(.62+.25*sin(t*.19+1)+.1*sin(t*.53)+(S.chuva>0?.2:0),.3,1)}); // a = para onde sopra
function mareV(dt){const t=horaM(),w=ventoEm(t),k=VTO.ok?min(1,dt*.5):1;VTO.ok=1;VTO.a=wr(VTO.a+wr(w.a-VTO.a)*k);VTO.f+=(w.f-VTO.f)*k;const q=t*6.2832/12.4;MR.n+=(.3*sin(q)-MR.n)*(k<1?min(1,dt):1);MR.c=cos(q);aguaU.m.value=MR.n;{const T=CLV.r||0;MR.t=(MR.t??T)+(T-(MR.t??T))*(k<1?min(1,dt*.12):1)}aguaU.a.value=(.52+1.2*VTO.f*VTO.f+.18*VTO.f)*(1+.55*MR.t)}
// quanto o vento ajuda conforme o ângulo: 0 = pelas costas, PI = de cara
// popa anda muito; través anda bem; de bochecha já anda (por isso vale ir em zigue-zague); de proa quase nada
const ROSA=[[0,1.1],[.79,1.02],[1.57,.76],[2.1,.6],[2.36,.46],[2.75,.12],[PI,0]],ROSX=1.1;
function rosa(r){const d=abs(wr(VTO.a-r));for(let i=1;i<ROSA.length;i++)if(d<=ROSA[i][0]){const [a,b]=ROSA[i-1],[c,e]=ROSA[i];return lerp(b,e,(d-a)/(c-a))}return 0}
// correnteza: o rio desce para o mar; no mar ela entra na enchente e sai na vazante. Perto da terra quase some
function corre(x,z){const h=abs(x)<198&&z<438?alt(x,z):-6,k=cl((AG-h-1)/3),dx=rioX(z+1)-rioX(z),l=hypot(dx,1),r=sm(236,206,z),s=1-r;return[k*(r*dx/l*1.2+s*.55*sin(z*.012+1)),k*(r/l*1.2-s*.8*MR.c)]}
function deriva(dt,p){const N=S.nav,[a,b]=corre(N.x,N.z),x=N.x+a*p*dt,z=N.z+b*p*dt;if(!preN(x,z,N.r)){N.x=x;N.z=z}}
// ---------- velas: abrem quando você sobe ou suspende, e só recolhem quando atraca ou desce
function velas(dt,f){if(C.remos){NAU.ve=false;return}const L=!!S.bordo;if(NAU.ve===undefined)NAU.ve=L;if(L!==NAU.lb){NAU.lb=L;poeV(L)}if(!L){NAU.vj=0;NAU.at=0;return}if(f>0&&!NAU.ve)poeV(true);if(NAU.v>4)NAU.vj=1;
  if(NAU.vj&&f===0&&NAU.v<.7&&noLeme()){NAU.at=(NAU.at||0)+dt;if(NAU.at>1){NAU.at=.4;if(saida()){NAU.vj=0;NAU.at=0;poeV(false);aviso('Atracado. Velas recolhidas.',2.5)}}}else NAU.at=0}
function poeV(q){if(NAU.ve===q)return;NAU.ve=q;if(rodando){silvo(.5);setTimeout(()=>silvo(.38),260);SOM.madeira()}}
function pano(dt,f,T){NAU.pano+=cl((NAU.ve?1:0)-NAU.pano,-dt*.75,dt*.75);const u=rosa(S.nav.r)/ROSX,g=NAU.ve?(.3+.7*u*VTO.f**.5)*(noLeme()&&f===0?.6:1):0,ba=1-u;NAU.en=(NAU.en??g)+(g-(NAU.en??g))*min(1,dt*1.6);
  VELA.forEach((m,i)=>{const k=sm(i*.13,.6+i*.13,NAU.pano);m.scale.set(1,lerp(.09,1,k),(m.lat?NAU.lj:1)*lerp(.25,.1+1.35*NAU.en+sin(T*(2.1+ba*6)+i*1.7)*(.03+.09*ba),k))});
  const l=sin(VTO.a-S.nav.r),B0=buja;NAU.lj=(NAU.lj??1)+((l>=0?1:-1)-(NAU.lj??1))*min(1,dt*2.4);const e=sm(.3,1,NAU.pano);for(const L of C.LATS||[])L.rotation.y=PI/2+NAU.lj*.5;if(!B0)return;const mf=nauA()?.m[1]>0;buja.visible=e>.05&&mf!==false;buja.scale.set((abs(NAU.lj)<.15?.15*(Math.sign(NAU.lj)||1):NAU.lj)*lerp(.05,.35+.9*NAU.en,e),lerp(.2,1,e),lerp(.2,1,e))}
// ---------- riscos de vento no ar e de espuma na água, só para quem está a bordo
const NRV=TOQUE?12:18,NRC=TOQUE?16:24,rvM=new THREE.InstancedMesh(new THREE.BoxGeometry(.05,.03,1),new THREE.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:.2,depthWrite:false,fog:false}),NRV),rcM=new THREE.InstancedMesh(new THREE.BoxGeometry(.16,.02,1),new THREE.MeshBasicMaterial({color:0xf2fffb,transparent:true,opacity:.3,depthWrite:false}),NRC);
const RV=Array.from({length:NRV},(_,i)=>({t:hash(i,71)})),RC=Array.from({length:NRC},(_,i)=>({t:hash(i,73)}));for(const m of [rvM,rcM]){m.frustumCulled=false;m.visible=false;scene.add(m)}
function riscos(dt){const L=!!S.bordo;rvM.visible=rcM.visible=L;if(!L)return;const N=S.nav,T=aguaU.t.value,w=9+15*VTO.f;
  RV.forEach((p,i)=>{p.t+=dt/(2.1+i%3*.5);if(p.t>=1||p.x===undefined||hypot(p.x-N.x,p.z-N.z)>70){if(p.x!==undefined)p.t=0;const a=random()*6.283,r=6+random()*30;p.x=N.x+cos(a)*r-sin(VTO.a)*18;p.z=N.z+sin(a)*r-cos(VTO.a)*18;p.y=4+random()*12}p.x+=sin(VTO.a)*w*dt;p.z+=cos(VTO.a)*w*dt;const e=sin(cl(p.t)*PI);O3.position.set(p.x,AG+p.y+sin(p.t*5+i)*.4,p.z);O3.rotation.set(0,VTO.a,0);O3.scale.set(e,e,.01+e*(3.2+5*VTO.f));O3.updateMatrix();rvM.setMatrixAt(i,O3.matrix)});rvM.instanceMatrix.needsUpdate=true;
  RC.forEach((p,i)=>{p.t+=dt/(4+i%4);if(p.t>=1||p.x===undefined||hypot(p.x-N.x,p.z-N.z)>75){if(p.x!==undefined)p.t=0;const a=random()*6.283,r=7+random()*45;p.x=N.x+cos(a)*r;p.z=N.z+sin(a)*r}const [a,b]=corre(p.x,p.z),v=hypot(a,b);p.x+=a*dt*1.8;p.z+=b*dt*1.8;const e=v>.08?sin(cl(p.t)*PI):0;O3.position.set(p.x,AG+onda(p.x,p.z,T)+.14,p.z);O3.rotation.set(0,atan2(a,b),0);O3.scale.set(e+.001,1,.001+e*(.6+2.2*v));O3.updateMatrix();rcM.setMatrixAt(i,O3.matrix)});rcM.instanceMatrix.needsUpdate=true}
// ---------- setas do vento no guia: apontam para onde ele sopra; mais setas, mais forte
$('bus').insertAdjacentHTML('afterbegin','<g id="vt" fill="none" stroke-linecap="round" stroke-linejoin="round">'+[0,1,2].map(i=>`<path d="M${-24+i*3} ${-1+i*11}L0 ${-15+i*11}L${24-i*3} ${-1+i*11}" transform="translate(100 12)"/>`).join('')+'</g>');
let vtH='';function vtHud(){if(!noLeme())return;const a=Math.round((S.nav.r-VTO.a)*57.2958),n=VTO.f>.78?3:VTO.f>.5?2:1,h=a+'|'+n;if(h===vtH)return;vtH=h;const g=$('vt');g.setAttribute('transform',`rotate(${a} 100 100)`);[...g.children].forEach((p,i)=>p.style.opacity=i<n?1:0)}
