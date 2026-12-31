// ===================== PEGADAS (31/12/2026, pedido do dono): quem corre marca o chão. O dono da pisada manda lugar, lado e rumo; todos desenham a mesma, no mesmo ponto. Quem entra no meio recebe as que ainda estão lá =====================
const PGQ=3,PGN=TOQUE?200:320,PGVD=45,PGL=[],PGF=[];let pgO=0,pgD=0,pgS=0,pgU=0,pgM=null;
{const P=[],f=(a,cz,rx,rz,fz=1)=>{for(let i=0;i<a;i++){const p=j=>{const t=j*TAU/a,s=sin(t),c=cos(t);return[s*rx*(c<0?fz:1),0,cz+c*rz]};P.push(0,0,cz,...p(i),...p(i+1))}};f(9,.052,.047,.085,.72);f(7,-.088,.036,.04);
 const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));const a=new THREE.InstancedBufferAttribute(new Float32Array(PGN),1);a.setUsage(THREE.DynamicDrawUsage);g.setAttribute('ida',a);
 const m=new THREE.MeshBasicMaterial({color:0x2a1c12,transparent:true,opacity:.78,depthWrite:false,side:THREE.DoubleSide,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2});m.onBeforeCompile=s=>{s.vertexShader='attribute float ida;varying float vIda;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvIda=ida;');s.fragmentShader='varying float vIda;\n'+s.fragmentShader.replace('#include <opaque_fragment>','#include <opaque_fragment>\ngl_FragColor.a*=vIda;')};
 pgM=new THREE.InstancedMesh(g,m,PGN);pgM.frustumCulled=false;pgM.count=0;pgM.renderOrder=1;scene.add(pgM)}
// só marca em chão mole: nada de tábua do cais, pedra, convés, piso ou água
const moleP=(x,z)=>deck(x,z)==null&&supA(x,z)<alt(x,z)-.01&&abs(chao(x,z)-alt(x,z))<.06;
const vN_=new V3,qR_=new THREE.Quaternion;
function poePg(x,z,r,l,t=0,de='eu'){const v=PGL.findIndex(p=>p.t>=PGVD),i=v>=0?v:PGL.length<PGN?PGL.length:PGL.reduce((m,p,j)=>p.t>PGL[m].t?j:m,0),h=.12,y=alt(x,z);vN_.set(alt(x-h,z)-alt(x+h,z),2*h,alt(x,z-h)-alt(x,z+h)).normalize();O3.position.set(x,y,z).addScaledVector(vN_,.014);O3.quaternion.setFromUnitVectors(iB.set(0,1,0),vN_).multiply(qR_.setFromAxisAngle(iB.set(0,1,0),r+l*.1));O3.scale.set(l*1.75,1,1.75);O3.updateMatrix();pgM.setMatrixAt(i,O3.matrix);O3.scale.set(1,1,1);O3.rotation.set(0,0,0);PGL[i]={x,z,r,l,t,de,o:++pgO,sa:0};
 // de cada pessoa ficam só as três últimas; as outras apagam em meio segundo
 PGL.filter(p=>p.de===de&&p.t<PGVD&&!p.sa).sort((a,b)=>a.t-b.t||b.o-a.o).slice(PGQ).forEach(p=>p.sa=.001);
 pgM.count=PGL.length;pgM.instanceMatrix.needsUpdate=true;pgU=0}
function pegadaT(dt){const P=S.eu;let ap=0;for(const p of PGL){p.t+=dt*(S.chuva>0?3:1);if(p.sa&&p.t<PGVD){ap=1;if((p.sa+=dt)>.5)p.t=PGVD}}if(ap)pgU=min(pgU,.05);
 if(rodando&&!painel&&!DEN&&!SL&&!dnI&&!S.mont&&!S.bordo&&!nadando&&!PU&&vel>3.1){pgD+=vel*dt;if(pgD>1.12){pgD=0;pgS=pgS>0?-1:1;const x=P.x-cos(P.r)*pgS*-.15,z=P.z+sin(P.r)*pgS*-.15;if(moleP(x,z)){const q=[+x.toFixed(2),+z.toFixed(2),+wr(P.r).toFixed(2),pgS];poePg(...q);if(JJ.on&&PGF.length<8)PGF.push(q)}}}else pgD=min(pgD,.6);
 if((pgU-=dt)<=0&&PGL.length){pgU=.2;const a=pgM.geometry.attributes.ida;PGL.forEach((p,i)=>a.array[i]=cl((PGVD-p.t)/14)*(p.sa?cl(1-p.sa*2):1));a.needsUpdate=true}}
// rede: cada passo vai junto do recado de posição; no "olá" vão as minhas que ainda se veem, com a idade
const pgSai=()=>PGF.length?PGF.splice(0):undefined,pgTodas=()=>PGL.filter(p=>p.de==='eu'&&!p.sa&&p.t<PGVD-3).sort((a,b)=>a.t-b.t).slice(0,PGQ).map(p=>[p.x,p.z,p.r,p.l,+p.t.toFixed(2)]);
function pgChega(p,L,max){if(!Array.isArray(L))return;for(const q of L.slice(0,max)){if(!Array.isArray(q)||q.length<4)continue;const [x,z,r,l,t]=[nuJ(q[0]),nuJ(q[1]),nuJ(q[2]),q[3]<0?-1:1,cl(nuJ(q[4]),0,PGVD)];if(!PGL.some(o=>o.de===p.id&&o.x===x&&o.z===z))poePg(x,z,r,l,t,p.id)}}
