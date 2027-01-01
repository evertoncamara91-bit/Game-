import re,os,sys
import os;P=os.path.dirname(os.path.abspath(__file__))+'/';R_=os.path.dirname(P[:-1])+'/';s=open(P+'base.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
rep("<title>Lida: vida no campo</title>","<title>Degola</title>")
s=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="Jogo 3D de pirata em mundo aberto, no navegador. A pessoa anda por uma cidade portuária low poly, sobe a bordo de um navio, pega o timão, navega pela baía, sobe o rio até o rancho, atira com os canhões e procura o tesouro numa ilha.">',s,1)
rep("<h1>Lida</h1><p id=\"msg\">Um rancho, um cavalo e um vale inteiro de serviço.</p>","<h1>Degola</h1><p id=\"msg\">Um porto, um navio e um mar inteiro pela frente.</p>")
rep("Montando o rancho…</button>","Montando o porto…</button>");rep("'Montando o rancho… '","'Montando o porto… '");rep("'Começar a lida'","'Ir para o porto'");rep("'Apagar o rancho atual?'","'Apagar este jogo?'")
rep("const KEY='lida_v1'","const KEY='mare_v1'")
rep("const tot=4549212","const tot="+str(os.path.getsize(R_+'arte.json')))
rep("eu:{x:3,z:4,r:0},cav:{x:7,z:7,r:.6}","eu:{x:1.5,z:190,r:.1},cav:{x:-3.5,z:180,r:.5},nav:{x:6,z:270,r:PI/2},bordo:null")
# ---------- terreno maior, com mar
rep("const HALF=200,N=TOQUE?130:170,CEL=HALF*2/N;","const HALF=200,ZS=440,N=TOQUE?130:170,CEL=HALF*2/N,NZ=Math.round(N*(HALF+ZS)/(HALF*2));")
rep("const AG=-1.15,PADS=[","""const VI={x:-4,z:203,poco:[-2.5,205.5]},ILH={x:34,z:366,r:25},CAIS={y:.82,R:[[4,8,222,262],[-8,20,262,266]]},PNT={x:2,z:168.3,y:.6},ROCHA=[];
const costa=x=>231+58*sm(-70,-135,x)+50*sm(118,175,x)+4*sin(x/13)+2.5*sin(x/5.3),rioL=z=>sm(70,218,z);
const AG=-1.15,PADS=[[VI.x,VI.z,42,22,.95],""")
rep("sm(160,200,z)*16;","sm(168,206,z)*20*max(sm(-78,-128,x),sm(122,165,x));")
rep("return lerp(-3.1,h,sm(5,19,abs(x-rioX(z))))}","""{const k=rioL(z);h=lerp(-3.1-2.8*k,h,sm(5+6*k,19+12*k,abs(x-rioX(z))))}
  if(z>190){const d=z-costa(x);h=lerp(h,-7.5,sm(-12,28,d));const e=hypot(x-ILH.x,z-ILH.z)*(1+.1*sin(atan2(z-ILH.z,x-ILH.x)*3+1));h=max(h,3.6*(1-(e/ILH.r)**2)+(fbm(x/7,z/7)-.5)*1.1*sm(ILH.r,8,e))}return h}
function deck(x,z){for(const R of CAIS.R)if(x>=R[0]&&x<=R[1]&&z>=R[2]&&z<=R[3])return CAIS.y;if(abs(x-PNT.x)<1.7&&abs(z-PNT.z)<6.1)return PNT.y+.5*cos((z-PNT.z)/6.2*PI/2);return null}
const onda=(x,z,t)=>(.12+.88*sm(236,330,z))*(.4*sin(x*.055+t*.75)+.32*sin(z*.075-t*.95+x*.03));""")
rep("const HG=new Float32Array((N+1)*(N+1));for(let j=0;j<=N;j++)","const HG=new Float32Array((N+1)*(NZ+1));for(let j=0;j<=NZ;j++)")
rep("v=cl((z+HALF)/CEL,0,N-.001),i=floor(u)","v=cl((z+HALF)/CEL,0,NZ-.001),i=floor(u)")
rep("[[60,6],[77,8]],[[110,8],[142,36]]];","[[60,6],[77,8]],[[110,8],[142,36]],[[-18,84],[-10,128]],[[-10,128],[2,162.6]],[[2,174],[2,200]],[[2,200],[6,222]]];\nPNT.y=(alt(PNT.x,PNT.z-6)+alt(PNT.x,PNT.z+6))/2+.06;")
rep("  const f=max(abs(x-L.curral[0])-12.5","  {const d=costa(x)-z,i=hypot(x-ILH.x,z-ILH.z);A.lerp(cB.setHex(0xf2dba4),max(sm(24,11,d)*sm(5,1.8,h),z>300?sm(2.9,1.7,h):0)*sm(.7,.9,ny));A.lerp(cB.setHex(0xd2a06a),sm(44,33,hypot((x-VI.x)*.92,z-VI.z)+(vn(x/6,z/6)-.5)*12)*sm(-1.5,.4,h)*.85)}\n  const f=max(abs(x-L.curral[0])-12.5")
rep("{const g=new THREE.PlaneGeometry(HALF*2,HALF*2,N,N).rotateX(-PI/2);for(let i=0;i<HG.length;i++)g.attributes.position.setY(i,HG[i]);const q=g.toNonIndexed();","{const g=new THREE.PlaneGeometry(HALF*2,HALF+ZS,N,NZ).rotateX(-PI/2).translate(0,0,(ZS-HALF)/2);for(let i=0;i<HG.length;i++)g.attributes.position.setY(i,HG[i]);{const I=g.index.array,o=[];for(let i=0;i<I.length;i+=3)if(max(HG[I[i]],HG[I[i+1]],HG[I[i+2]])>-6.6)o.push(I[i],I[i+1],I[i+2]);g.setIndex(o)}const q=g.toNonIndexed();")
# mar: malha fina perto da costa, larga no horizonte; cor pela profundidade
rep("const agua=new THREE.Mesh(","""{const X=[],Z=[];for(let x=-200;x<=200;x+=5)X.push(x);for(const v of [235,290,370,480,640,900]){X.push(v);X.unshift(-v)}for(let z=200;z<=440;z+=5)Z.push(z);Z.push(475,520,580,660,780,960);const P=[],C=[],I=[],w=X.length;for(const z of Z)for(const x of X){P.push(x,0,z);const d=z>438||abs(x)>200?6.3:AG-alt(x,z);cA.setHex(0x8fdccb).lerp(cB.setHex(0x3fa9b0),sm(.1,2.2,d)).lerp(cB.setHex(0x1f7396),sm(2.6,6.2,d));cA.lerp(cB.setHex(0x4fb3b0),sm(240,203,z)*(abs(x-rioX(z))<44?1:0));C.push(cA.r,cA.g,cA.b)}for(let j=0;j<Z.length-1;j++)for(let i=0;i<w-1;i++){const a=j*w+i;I.push(a,a+w,a+1,a+w,a+w+1,a+1)}
 const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(new Float32Array(P),3));g.setAttribute('color',new THREE.BufferAttribute(new Float32Array(C),3));g.setIndex(I);g.computeVertexNormals();const m=new THREE.MeshPhongMaterial({vertexColors:true,transparent:true,opacity:.9,shininess:80,specular:0x9a8f70,flatShading:true});m.onBeforeCompile=s=>{s.uniforms.t=aguaU.t;s.vertexShader='uniform float t;\\n'+s.vertexShader.replace('#include <begin_vertex>','vec3 transformed=position;transformed.y+=sin(position.x*.55+t*1.3)*.09+sin(position.z*.7+t*1.7)*.08+(.12+.88*smoothstep(236.,330.,position.z))*(.4*sin(position.x*.055+t*.75)+.32*sin(position.z*.075-t*.95+position.x*.03));')};const o=new THREE.Mesh(g,m);o.position.y=AG;o.receiveShadow=true;o.frustumCulled=false;scene.add(o)}
const agua=new THREE.Mesh(""")
rep("transformed.y+=sin(position.x*.55+t*1.3)*.09+sin(position.z*.7+t*1.7)*.08;')};\nconst","transformed.y+=sin(position.x*.55+t*1.3)*.09+sin(position.z*.7+t*1.7)*.08;')};\nconst") if False else None
# árvores: coqueiro na costa, nada em cima da vila
rep("||LOTE.some(l=>l.s&&hypot(x-l.s[0],z-l.s[1])<5);","||LOTE.some(l=>l.s&&hypot(x-l.s[0],z-l.s[1])<5)||hypot((x-VI.x)*.9,z-VI.z)<42||hypot(x+118,z-262)<12||z>195&&costa(x)-z<5;")
rep("'taquara','seco'],ARV","'taquara','seco','coqueiro','coqueiro2'],ARV")
rep("t<9000&&ARV.length<(TOQUE?430:700)","t<11000&&ARV.length<(TOQUE?500:800)");rep("const x=(G1()-.5)*384,z=(G1()-.5)*384,h=alt(x,z);if(h<.1","const x=(G1()-.5)*384,z=-192+G1()*490,h=alt(x,z);if(h<.1")
rep("ARV.push({x,z,y:h,t:rio&&q<.55","ARV.push({x,z,y:h,t:z>186&&h<9?9+(q2>.5?1:0):rio&&q<.55")
rep("[50,-14]])ARV.push({x,z,y:alt(x,z),t:x===41||x===-31?1:0,s:1.15,r:x});","[50,-14]])ARV.push({x,z,y:alt(x,z),t:x===41||x===-31?1:0,s:1.15,r:x});\nfor(const [x,z,s] of [[-24.5,200.6,1],[-24,221,1.1],[-38.6,214.4,.95],[-29,223.5,1.2],[12.5,196.8,.9],[13,223.5,1.15],[25,221,1],[30,199,1.1],[-3,178.5,1],[18.5,177.5,1.1],[-26,171.8,1],[-61,204.5,1.05],[-50,207,1.2],[-53,217,1],[-41,186,1.1],[23,184,1],[-58,226,1.1],[31,212,.9]])ARV.push({x,z,y:alt(x,z),t:9+(abs(floor(x))%2),s:s*1.12,r:x*7});\n{const R1=rng(31);for(let i=0,n=0;i<400&&n<17;i++){const a=R1()*6.28,d=5+R1()*17,x=ILH.x+cos(a)*d,z=ILH.z+sin(a)*d,h=alt(x,z);if(h<.35||hypot(x-ILH.x+3,z-ILH.z-2)<4.5)continue;n++;ARV.push({x,z,y:h,t:9+(n%2),s:.95+R1()*.5,r:R1()*6})}}")
# caminhar em cima do cais e da ponte; limites do mundo
rep("o.x=cl(o.x,-192,192);o.z=cl(o.z,-170,192)}","o.x=cl(o.x,-192,192);o.z=cl(o.z,-170,434)}")
rep("chao=(x,z)=>naPt(x,z)?ptY(x):max(alt(x,z),AG-.75);","chao=(x,z)=>naPt(x,z)?ptY(x):deck(x,z)??max(alt(x,z),AG-.75);")
rep("const nPt=naPt(P.x,P.z),riac","const px0=P.x,pz0=P.z,nPt=naPt(P.x,P.z)||deck(P.x,P.z)!=null,riac")
rep("bate(P,S.mont?.75:.35)}","bate(P,S.mont?.75:.35)}if(P.z>150&&alt(P.x,P.z)<-4.4&&deck(P.x,P.z)==null&&alt(P.x,P.z)<=alt(px0,pz0)){P.x=px0;P.z=pz0;vel=0}")
rep("const mo=","const mo=",0) if False else None
rep("mo=!naPt(S1.x,S1.z)&&(","mo=!S.bordo&&!naPt(S1.x,S1.z)&&deck(S1.x,S1.z)==null&&(")
rep("poT-=dt*vel;if(vel>1&&poT<0)","poT-=dt*vel;if(!S.bordo&&vel>1&&poT<0)")
rep("SEG=[...SEG0,...SEGP];if(!S.porteira)","SEG=[...SEG0,...SEGP,...SEGV];if(!S.porteira)")
rep("!naAr(X,Z,1)","!naAr(X,Z,1)",0) if False else None
rep("ob=OBS.filter(o=>o.r>.9","if(z_vila(X,Z)){lim=true}else ob=OBS.filter(o=>o.r>.9") if False else None
rep("lim=h0>19||h0<AG+.2||","lim=h0>19||h0<AG+.2||Z>176&&(hypot((X-VI.x)*.92,Z-VI.z)<33||costa(X)-Z<13)&&Z<300||Z>300&&h0<2.3||")
# andar/embarcar no laço
rep("else{MI.on&&!S.mont?moveA(dt):move(dt);gado(dt);","else{navega(dt);S.bordo?moveB(dt):MI.on&&!S.mont?moveA(dt):move(dt);povoP(dt);balas(dt);espumaP();gado(dt);")
rep("eu.position.set(S.eu.x,chao(S.eu.x,S.eu.z)+y,S.eu.z);eu.rotation.set(0,S.eu.r,0);","if(S.bordo)poeB(y);else{eu.position.set(S.eu.x,chao(S.eu.x,S.eu.z)+y,S.eu.z);eu.rotation.set(0,S.eu.r,0)}")
rep("let carT=-1e9;function acoes(){","let carT=-1e9;function acoes(){if(S.bordo)return acoesB();")
rep("  if(m)return A.sort((a,b)=>a.d-b.d);\n","  acoesP(ad);if(P.z>205&&!m&&abs(P.x-rioX(P.z))>15&&(alt(P.x,P.z)<.1||(deck(P.x,P.z)!=null&&P.z>240)))A.push({d:2.6,t:'Pescar',s:3.4,fer:'vara',pode:true,f:()=>{if(random()<.72)ganha('peixe',1);else{flut('vara','escapou');SOM.toque()}}});\n  if(m)return A.sort((a,b)=>a.d-b.d);\n")
rep("(abs(P.x-rioX(P.z))<15&&alt(P.x,P.z)<.5||riaD(P.x,P.z)<4.6))A.push","(P.z<200&&abs(P.x-rioX(P.z))<15&&alt(P.x,P.z)<.5||riaD(P.x,P.z)<4.6&&deck(P.x,P.z)==null))A.push")
rep("function montar(){if(","function montar(){if(S.bordo||");rep("function assobio(){if(","function assobio(){if(S.bordo||");rep("function construir(){if(","function construir(){if(S.bordo||")
rep("function sacar(){if(","function sacar(){if(S.bordo){if(rodando&&!painel)bordada();return}if(")
rep("MI.L].join();if(h===gunH)return;gunH=h;","MI.L].join();if(h===gunH)return;gunH=h;if(S.bordo){$('arma').querySelector('span').innerHTML=ic('canhao');$('arma').setAttribute('aria-label','Disparar canhões');return}")
rep("function tocou(cx,cy){if(","function tocou(cx,cy){if(S.bordo||")
# câmera
rep("cp=o.a?1.9*o.a.s:o.r,ry","cp=o.a?1.9*o.a.s:o.r+(o.h?.8:0),ry");rep("ry<alt(o.x,o.z)+4.6))lv=min(lv,max(4,","ry<alt(o.x,o.z)+(o.h||4.6)))lv=min(lv,max(o.h?2.6:4,")
rep("cam.position.set(-13+sin(t)*3,8.5,17);cam.lookAt(3,2.2,-7);return","cam.position.set(31+sin(t)*4,9.5,247+cos(t)*2);cam.lookAt(-3,4.2,222);return")
rep("if(vel>1.5&&!constr&&performance.now()-CAM.tq","if((vel>1.5||noLeme()&&NAU.v>1)&&!constr&&performance.now()-CAM.tq")
rep("(PV.on?1.9:S.mont?1.1:.55)","(PV.on?1.9:noLeme()?.75:S.mont?1.1:.55)")
rep("CAM.d=cl(CAM.d*pin/max(20,d),5,42)","CAM.d=cl(CAM.d*pin/max(20,d),5,S.bordo?64:42)");rep("CAM.d=cl(CAM.d*(1+e.deltaY*.0011),5,42)","CAM.d=cl(CAM.d*(1+e.deltaY*.0011),5,S.bordo?64:42)")
rep("new THREE.PerspectiveCamera(50,1,.3,620)","new THREE.PerspectiveCamera(50,1,.3,1400)")
rep("sun.target.position.set(P.x,alt(P.x,P.z),P.z)","sun.target.position.set(P.x,max(alt(P.x,P.z),AG),P.z)")
rep("  for(const c of S.con)if(c.k==='lampiao')","  p.push(...LUZP);for(const c of S.con)if(c.k==='lampiao')")
rep("const da=" ,"const da=",0) if False else None
rep("riaD(P.x,P.z)*1.4);AMB.v","riaD(P.x,P.z)*1.4,S.bordo?4:max(3,costa(P.x)-P.z-2),abs(hypot(P.x-ILH.x,P.z-ILH.z)-26)+3);AMB.v")
# rede de segurança: desmaio volta para o porto
rep("Object.assign(S.eu,{x:0,z:-8});Object.assign(S.cav,{x:5,z:-5});","S.bordo=null;modoB();Object.assign(S.eu,{x:1.5,z:192});Object.assign(S.cav,{x:-3.5,z:180});",2);rep("Um vizinho te trouxe para casa e cobrou $30.","A taverna te acolheu e cobrou $30.")
rep("cA.setHex(k===2||k===4?0xbd8551:k===3?(vn(i/3,r)>.52?0xb9ab58:0xd8a771):0xd9a773)","cA.setHex(A[2]>176?(k===2||k===4?0xc8955c:0xd4a56c):k===2||k===4?0xbd8551:k===3?(vn(i/3,r)>.52?0xb9ab58:0xd8a771):0xd9a773)")
rep("RIA.forEach((_,q)=>{const p=RS.filter","{const y=(197+HALF)/2;g.drawImage(q,0,y,n,n2-y,0,y*2*ME,c.width,(n2-y)*2*ME)}RIA.forEach((_,q)=>{const p=RS.filter")
rep("'Serviço feito!'","'Feito!'")
# objetivos
i=s.index("const META=[[()=>'Monte no cavalo'");j=s.index("const ICA=[");s=s[:i]+"""const META=[[()=>'Vá até o cais',()=>S.fez.bordo||deck(S.eu.x,S.eu.z)===CAIS.y,()=>[6,226]],
 [()=>'Suba a bordo do navio',()=>S.fez.bordo,()=>S.bordo?null:[S.nav.x,S.nav.z]],
 [()=>'Suba a escada da popa e pegue o timão',()=>S.fez.leme,()=>nvM(0,-8)],
 [()=>'Navegue até a ilha',()=>S.fez.bau||hypot(S.nav.x-ILH.x,S.nav.z-ILH.z)<46,()=>[ILH.x,ILH.z]],
 [()=>'Desça na praia e ache o baú',()=>S.fez.bau,()=>BAU],
 [()=>'Volte com o navio para o porto',()=>S.nav.z<285&&hypot(S.nav.x-6,S.nav.z-268)<24,()=>[6,268]]];
"""+s[j:]
rep("'O rancho é seu. Daqui para a frente, a lida é livre.'","'Você já é do mar. Agora o rumo é seu.'")
rep("const ICA=[","const ICA=[[/rmeiro/,'golpe'],[/navio|bordo|terra$|praia|porto/,'ancora'],[/cais/,'ancora'],[/timão/,'leme'],[/ilha/,'leme'],[/canhão/,'canhao'],[/baú/,'saco'],[/Prosear/,'pessoa'],[/taverna/,'panela'],")
rep("const ic=k=>","""Object.assign(IC,{golpe:(()=>{let d='';for(const s of [-1,1]){const p=(x,y)=>{const a=s*Math.PI/4,c=Math.cos(a),n=Math.sin(a);return (256+x*c-y*n).toFixed(1)+' '+(256+x*n+y*c).toFixed(1)},g=l=>'M'+l.map(q=>p(...q)).join('L')+'z';d+=g([[-20,96],[-20,-196],[0,-244],[20,-196],[20,96]])+g([[-66,100],[66,100],[66,128],[-66,128]])+g([[-15,132],[15,132],[15,206],[-15,206]])+g([[-27,206],[27,206],[27,238],[-27,238]])}return d})(),ancora:'M256 28a58 58 0 0 0-26 109.900V170h-74v50h74v202c-60-12-106-52-122-104l38 12-64-108-46 116 36-8c22 94 104 150 184 158 80-8 162-64 184-158l36 8-46-116-64 108 38-12c-16 52-62 92-122 104V220h74v-50h-74v-32.100A58 58 0 0 0 256 28zm0 36a22 22 0 1 1 0 44 22 22 0 0 1 0-44z',leme:(()=>{let d='M256 78a178 178 0 1 0 0 356 178 178 0 0 0 0-356zM256 122a134 134 0 1 1 0 268 134 134 0 0 1 0-268z';for(let i=0;i<8;i++){const a=i*Math.PI/4,c=Math.cos(a),s=Math.sin(a),p=(r,w)=>(256+c*r-s*w).toFixed(1)+' '+(256+s*r+c*w).toFixed(1);d+='M'+p(20,13)+'L'+p(20,-13)+'L'+p(205,-13)+'L'+p(212,-20)+'L'+p(248,-16)+'L'+p(248,16)+'L'+p(212,20)+'L'+p(205,13)+'z'}return d+'M256 212a44 44 0 1 0 0 88 44 44 0 0 0 0-88z'})(),canhao:'M40 214l250-96 30-26 22 10 10 28 96-36 26 66-96 38 6 26-20 20-34 0-84 32a92 92 0 1 1-150 34l-32 12-20-10-18-46 10-22zM182 268a66 66 0 1 0 0 132 66 66 0 0 0 0-132zm0 40a26 26 0 1 1 0 52 26 26 0 0 1 0-52zM300 380h150v44H300z'});
const ic=k=>""")
# armas brancas
rep("const ARMA={revolver:","const BRANCA={faca:{n:'Faca de pesca',$:12,dano:22,cad:.42,alc:1.65,emp:.1,corte:1,fura:1},porrete:{n:'Porrete',$:10,dano:26,cad:.62,alc:1.9,emp:.22},cutelo:{n:'Cutelo',$:22,dano:32,cad:.58,alc:1.75,emp:.2,corte:1},machadob:{n:'Machado de abordagem',$:38,dano:52,cad:.92,alc:2.05,emp:.25,corte:1,duas:1},marreta:{n:'Marreta de tanoeiro',$:42,dano:66,cad:1.15,alc:2.1,emp:.6,duas:1},alfanje:{n:'Alfanje',$:55,dano:40,cad:.6,alc:2,emp:.25,corte:1},sabre:{n:'Sabre',$:70,dano:38,cad:.5,alc:2.1,emp:.2,corte:1,fura:1},espada:{n:'Espada âncora',$:90,dano:46,cad:.56,alc:2.15,emp:.25,corte:1,fura:1}};for(const k in BRANCA)Object.assign(BRANCA[k],{br:1,cap:1,rec:1,co:0,esp:0,ch:1,cano:.5,mun:'bala'});\nconst ARMA={revolver:")
rep("zoom:.8,lun:1}},MUN=","zoom:.8,lun:1},...BRANCA},MUN=")
rep("empunha(EU,AW[k],k,MI.p,S.mont?","if(A.br)golpeia(dt,A,k);else empunha(EU,AW[k],k,MI.p,S.mont?")
rep("function atira(){const A=Arm(),k=S.arm.sel;if(","function atira(){const A=Arm(),k=S.arm.sel;if(A.br){golpe();return}if(")
rep("function recarrega(){const A=Arm(),k=S.arm.sel;if(","function recarrega(){const A=Arm(),k=S.arm.sel;if(A.br||")
rep("S.arm.sel=a;MI.rec=0;","S.arm.sel=a;MI.rec=0;MI.gs=0;")
rep("--v',MI.rec>0?","--v',A.br?(MI.gs>0?MI.gs*100:100):MI.rec>0?")
rep("$('arma').querySelector('span').innerHTML=ic(MI.L?'fechar':MI.on?'coldre':k)","document.body.classList.toggle('branca',!!A.br);$('arma').querySelector('span').innerHTML=MI.L?ic('fechar'):MI.on?ic('coldre'):icW(k)")
rep("innerHTML=ic(A.lun&&!MI.L?'luneta':'mirar');$('tiro').querySelector('em').textContent=S.arm.p[k]+' / '+S.inv[A.mun];$('troca').querySelector('span').innerHTML=ic(k)}","innerHTML=ic(A.br?'golpe':A.lun&&!MI.L?'luneta':'mirar');$('tiro').querySelector('em').textContent=A.br?'':S.arm.p[k]+' / '+S.inv[A.mun];$('troca').querySelector('span').innerHTML=icW(k)}")
rep("for(const k in ARMA){if(!S.arm.tem.includes(k))S.arm.tem.push(k);","for(const k in ARMA){if(ARMA[k].br)continue;if(!S.arm.tem.includes(k))S.arm.tem.push(k);")
rep("S.arm.tem.length<4||S.inv.bala<40","S.arm.tem.filter(k=>!BRANCA[k]).length<4||S.inv.bala<40")
rep("mapa:'Mapa do vale'}[painel]","mapa:'Mapa',armeiro:'Armeiro'}[painel]")
rep("  if(painel==='viv'){","  if(painel==='armeiro')h+=painelW();\n  if(painel==='viv'){")
rep("  if(D.mu){","  if(D.w)compraW(D.w);if(D.mu){")
rep("THUMB[k]=cv2.toDataURL();s.remove(g)}","THUMB[k]=cv2.toDataURL();s.remove(g)}for(const k in BRANCA){const g=new THREE.Group(),m=mod(k,g);m.rotation.set(0,PI/2,0);g.rotation.z=-.75;s.add(g);const b=new THREE.Box3().setFromObject(g),e=b.getCenter(new V3()),z=b.getSize(new V3()).length();c.position.copy(e).add(new V3(.1,.12,1).normalize().multiplyScalar(z*1.28));c.lookAt(e);R.render(s,c);g2.clearRect(0,0,112,112);g2.drawImage(R.domElement,0,0);THUMB['w_'+k]=cv2.toDataURL();s.remove(g)}gunH='';")
rep("body.leme #arma{","body.branca #carga,body.branca #mira{display:none!important}#troca img.ic,#arma img.ic{width:74%;height:74%}.t img.ic{width:58px;height:58px;margin:0}\nbody.leme #arma{") if False else None
# mapa com o mar
rep("c.width=c.height=HALF*2*ME;","c.width=HALF*2*ME;c.height=(HALF+ZS)*ME;");rep("q.width=q.height=n;const g2=q.getContext('2d'),I=g2.createImageData(n,n)","const n2=(HALF+ZS)/2;q.width=n;q.height=n2;const g2=q.getContext('2d'),I=g2.createImageData(n,n2)");rep("for(let j=0;j<n;j++)for(let i=0;i<n;i++){const x=i*2-HALF,z=j*2-HALF,t=fbm(x/26,z/26)","for(let j=0;j<n2;j++)for(let i=0;i<n;i++){const x=i*2-HALF,z=j*2-HALF,t=fbm(x/26,z/26)")
rep("I.data[k+3]=255}g2.putImageData","I.data[k+3]=255;if(z>196&&h<1.4){const u=h<AG?sm(AG,-6,h):-1,q=u<0?[224,196,140]:[lerp(70,31,u),lerp(150,98,u),lerp(158,122,u)];for(let m=0;m<3;m++)I.data[k+m]=q[m]+e*.5}}g2.putImageData")
rep("g.drawImage(q,0,0,c.width,c.width)","g.drawImage(q,0,0,c.width,c.height)");rep("for(let z=-HALF;z<=HALF;z+=4)rio.push([rioX(z),z]);","for(let z=-HALF;z<=208;z+=4)rio.push([rioX(z),z]);")
rep("for(const e of EST)lin(e,4.6,'#4a2c14');","for(const e of EST)lin(e,4.6,'#4a2c14');for(const R of CAIS.R){g.fillStyle='#3a2412';g.fillRect(X(R[0])-3,X(R[2])-3,(R[1]-R[0])*ME+6,(R[3]-R[2])*ME+6);g.fillStyle='#a8713c';g.fillRect(X(R[0]),X(R[2]),(R[1]-R[0])*ME,(R[3]-R[2])*ME)}{const T={taverna:['#c8402f',9,7],ferraria:['#565462',7,6],estaleiro:['#6f95bf',11,8],trapiche:['#b98142',10,7],casat:['#4c958c',6,5.500],casap:['#b98142',6,5],palafita:['#d8b05c',6,6],armeiro:['#7a8f4e',7,6],farol:['#f3ead6',5,5]};for(const p of PJ){const t=T[p.k];if(!t)continue;g.save();g.translate(X(p.x),X(p.z));g.rotate(-p.r);const w=t[1]*ME,h=t[2]*ME;g.fillStyle='#2b170c';g.fillRect(-w/2-2,-h/2-2,w+4,h+4);g.fillStyle=t[0];g.fillRect(-w/2,-h/2,w,h);g.fillStyle='#0003';g.fillRect(-w/2,0,w,h/2);g.restore()}}")
rep("oz=cl(oz,-HALF+H/2/e,HALF-H/2/e)","oz=cl(oz,-HALF+H/2/e,ZS-H/2/e)")
rep("const LUG=()=>[","const LUG=()=>[{x:VI.x,z:VI.z,i:'loja',n:'Porto'},{x:TAV.position.x,z:TAV.position.z,i:'panela',n:'Taverna'},{x:12.6,z:182,i:'golpe',n:'Armeiro'},{x:-118,z:262,i:'lampiao',n:'Farol'},{x:ILH.x,z:ILH.z,i:'saco',n:'Ilha do baú'},...(nauA()?[{x:S.nav.x,z:S.nav.z,i:'ancora',n:C.n,cla:1}]:[]),{x:MES[0],z:MES[1],i:'navio',n:'Estaleiro'},...(S.prof.vigia&&S.bordo?BRL.filter(b=>S.dia-((S.fez.brl||{})[b.f]??-9)>=2).map(b=>({x:b.x,z:b.z,i:'barril',n:'Carga boiando',cla:1})):[]),")
# estilos do timão
rep("</style>\n<div id=\"pn\"","body.bordo #cav,body.bordo #bconstr{display:none!important}body.bordo #arma{right:102px;bottom:18px;width:60px;height:60px}body.branca #carga,body.branca #mira{display:none!important}#troca img.ic,#arma img.ic{width:76%;height:76%}.t img.ic{width:60px;height:60px;margin:0}body.leme #arma{right:116px;bottom:18px;width:76px;height:76px}\n</style>\n<div id=\"pn\"")
# código do porto
c=open(P+'cascos.js').read()+open(P+'fisica.js').read()+open(P+'porto.js').read()+open(P+'arsenal.js').read()+open(P+'mar.js').read()+open(P+'frota.js').read()+open(P+'inimigo.js').read()
i=s.index("// ===================== CÉU, CÂMERA E PAINEL DE CIMA");s=s[:i]+c+"\n"+s[i:]
rep("miniaturas();refazGado();","if(S.bordo)CAM.d=S.bordo.l?34:14;miniaturas();refazGado();")
rep("document.body.classList.add('on');","document.body.classList.add('on');modoB();")
rep("if(location.hash==='#debug')window.__g={","if(location.hash==='#debug')window.__g={get MI(){return MI},AL,golpeia,sacar,troca,NAU,ARMR,BRANCA,compraW,golpe,pertoW,CINT,AW,mkBandido,BN,nvM,nvL,preN,get C(){return C},CLS,get VELA(){return VELA},get CANH(){return CANH},get hN(){return hN},vesteN,novaNau,noCais,nauA,efN,danoN,avariaN,quebraM,afundaN,carga,cabeP,acFr,trocaB,MES,noPorto,revN,soma,saida,embarca,desce,timaoOn,timaoOff,bordada,dispara,TI,BRL,GP2,deck,alt,costa,ILH,CAIS,VI,BAU,nv,PJ,TAV,FER,TRA,EST_,verMeta,")

# ===== arsenal: roleta, limite, desgaste, munição velha, ímã calibrado =====
rep("arm:{tem:['revolver'],sel:'revolver',p:{revolver:6,espingarda:2,carabina:7}}","ima:1,arm:{tem:['revolver'],moc:[],bau:[],d:{},q:{bala:.8,cartucho:.8},pq:{},sel:'revolver',p:{revolver:6,espingarda:2,carabina:7}}")
rep("band.visible=S.arm.tem.length>1;","band.visible=S.arm.tem.some(k=>LONGA[k]);vesteW(k);")
i=s.index("if(k!=='revolver')ultL=k;");j=s.index("for(const w in AW)AW[w].visible=MI.on&&w===k;");s=s[:i]+s[j:]
rep("let ultL='carabina';","")
rep("ganha=(k,n)=>{S.inv[k]+=n;","ganha=(k,n)=>{if(MUNV[k])entraM(k,n,.55);S.inv[k]+=n;");rep("const NOME={","const MUNV={bala:1,cartucho:1},NOME={")
rep("setTimeout(()=>{S.inv.bala+=n.chefe?8:3;if(n.chefe)S.inv.cartucho+=4;","setTimeout(()=>{entraM('bala',n.chefe?8:3,.5);S.inv.bala+=n.chefe?8:3;if(n.chefe){entraM('cartucho',4,.5);S.inv.cartucho+=4}")
rep("if(S.din>=p){S.din-=p;S.inv[k]+=n;SOM.ok()}}if(D.t","if(S.din>=p){S.din-=p;entraM(k,n,1);S.inv[k]+=n;SOM.ok()}}if(D.cw)consertaW(D.cw);if(D.pw)retiraW(D.pw);if(D.t")
rep("if(!S.arm.tem.includes(k))S.arm.tem.push(k);S.arm.p[k]=ARMA[k].cap}S.inv.bala=max(S.inv.bala,60);S.inv.cartucho=max(S.inv.cartucho,24);","poeW(k);S.arm.p[k]=ARMA[k].cap}entraM('bala',60-S.inv.bala,.9);entraM('cartucho',24-S.inv.cartucho,.9);S.inv.bala=max(S.inv.bala,60);S.inv.cartucho=max(S.inv.cartucho,24);")
rep("S.arm.tem.filter(k=>!BRANCA[k]).length<4||","meusW().filter(k=>!BRANCA[k]).length<4||")
rep("function amanhece(){","function amanhece(){envelheceW();")
rep("if(!S.arm.p[k]){recarrega();return}S.arm.p[k]--;MI.cd=A.cad;const o=","if(!S.arm.p[k]){recarrega();return}if(falhouW(k))return;const QF=tiroW(k);S.arm.p[k]--;MI.cd=A.cad;const o=")
rep("const e=A.esp*(1+MI.bl*2.4)+MI.sem,","const e=A.esp*(1+MI.bl*2.4)+MI.sem+QF.esp,")
rep("let q=raioT(o,d,A.alc,min0);","let q=raioT(o,d,QF.alc,min0);");rep("const q2=raioT(o,vD,A.alc,min0);","const q2=raioT(o,vD,QF.alc,min0);")
rep("MI.alvo&&!(q.h&&(q.h.n||q.h.a))&&MI.ang<.045","MI.alvo&&!(q.h&&(q.h.n||q.h.a))&&MI.ang<imaS().cor")
rep("const f=A.ch>1?cl(1.25-q.t/A.alc,.25,1):1;fere(h.n,","const f=quedaW(A,q.t,QF.alc)*QF.d;fere(h.n,")
rep("setTimeout(()=>som(cab?1500:1050,.05,'square',.05),30)}gunHud()}","setTimeout(()=>som(cab?1500:1050,.05,'square',.05),30)}desgasta(k);gunHud()}")
rep("MI.sem=vel*(S.mont?.0016:.0035)","MI.sem=S.mont?.014+abs(vel)*.0032:vel*.0035")
rep("const n=min(A.cap-S.arm.p[k],S.inv[A.mun]);S.arm.p[k]+=n;","const n=min(A.cap-S.arm.p[k],S.inv[A.mun]);carregaM(k,n);S.arm.p[k]+=n;")
rep("let b=null,m=.13;const ver=","const TW=tiroW(k);let b=null,m=.13;const ver=");rep("if(l>A.alc)return;const a=Math.acos","if(l>TW.alc)return;const a=Math.acos")
i=s.index("  if(b&&TOQUE&&!MI.L&&(MI.mx>0");j=s.index("  if(A.lun)gatilho(dt);");s=s[:i]+"  imaW(dt,b,m,o);\n"+s[j:]
rep("  if(A.lun)gatilho(dt);","  if(A.lun&&!S.mont)gatilho(dt);")
rep("+A.esp*190).toFixed(1)","+A.esp*190+TW.esp*900).toFixed(1)");rep("const h=raioT(o,vD,A.alc,3).h;","const h=raioT(o,vD,TW.alc,3).h;")
rep("(MI.alvo&&TOQUE?.55:1)","(MI.alvo&&TOQUE&&MI.ang<imaS().cone?imaS().len:1)");rep("MI.mx=.25;CAM.tq=","MI.mx=.25;MI.gx=(MI.gx||0)*.6-dx*.4;CAM.tq=")
rep("if(D<45&&a<.9&&D*(1+a)<m)","if(S.ima!==0&&D<30&&a<.5&&D*(1+a)<m)")
rep("if(MI.on){guarda();return}MI.on=true;","if(MI.on){guarda();return}if(condW(S.arm.sel)<=0){abreR();return}MI.on=true;")
rep("if(MI.on&&k==='KeyR')recarrega();if(/^Digit[1-4]$/.test(k))troca(+k[5]-1);","if(MI.on&&k==='KeyR')recarrega();")
rep("$('arma').onclick=()=>MI.L?fechaL():sacar();","");rep("$('troca').onclick=()=>troca();","")
rep("S.inv[A.mun],S.arm.tem.length,MI.L].join()","S.inv[A.mun],S.arm.tem.length,MI.L,S.mont,condW(k)|0,qualP(k)*20|0].join()")
rep("ic(A.br?'golpe':A.lun&&!MI.L?'luneta':'mirar')","ic(A.br?'golpe':A.lun&&!MI.L&&!S.mont?'luneta':'mirar')")
rep("$('troca').querySelector('span').innerHTML=icW(k)}","$('tiro').querySelector('em').style.color=qualP(k)>.75?'':qualP(k)>.5?'#ffbf4a':'#ff8d66';$('troca').querySelector('span').innerHTML=icW(k);$('troca').style.setProperty('--v',condW(k));$('troca').style.setProperty('--c',corW(condW(k)))}")
rep("(Object.entries(BRANCA)" ,"",0) if False else None
rep("for(const k in BRANCA){const g=new THREE.Group(),m=mod(k,g);m.rotation","for(const k in ARMA){const g=new THREE.Group(),m=mod(k,g);m.rotation")
rep("if(BP&&BP.cam&&!painel)dt*=BP.ts;","if(BP&&BP.cam&&!painel)dt*=BP.ts;if(RO.on){if(painel||!rodando||S.bordo)fechaR();else dt*=.12}")
# luneta: a bala velha sai mais devagar, cai antes e bate mais fraco
rep("pB.copy(d).multiplyScalar(VB);","const VQ=VBq();pB.copy(d).multiplyScalar(VQ);");rep("T+=q.t/VB;","T+=q.t/VQ;");rep("d1.clone().multiplyScalar(VB)","d1.clone().multiplyScalar(VBq())")
rep("const k=Math.round(MI.z*2);if(MI.mk!==k)","const VQ=VBq(),k=Math.round(MI.z*2)+'|'+Math.round(VQ);if(MI.mk!==k)");rep("GB*(D/VB)**2","GB*(D/VQ)**2")
rep("!S.arm.p.precisao)return;S.arm.p.precisao--;","!S.arm.p.precisao)return;if(falhouW('precisao'))return;const QF=tiroW('precisao').d;S.arm.p.precisao--;")
rep("ts:1,cam:false,q};","ts:1,cam:false,q,d:QF};");rep("mata=n.vida<=A.dano*","mata=n.vida<=A.dano*QF*");rep("fere(h.n,ARMA.precisao.dano*","fere(h.n,ARMA.precisao.dano*BP.d*")
rep("if(MI.L)eu.visible=false;camOk=false}BP=null}","if(MI.L)eu.visible=false;camOk=false}if(BP){BP=null;desgasta('precisao')}}")
# golpes também gastam a arma
rep("function acertaW(A){const L=","function acertaW(A){const kW=S.arm.sel,dn=Math.round(A.dano*tiroW(kW).d),L=");rep("if(!L.length)return;const x=sin(CAM.yaw)","if(!L.length)return;desgasta(kW);const x=sin(CAM.yaw)")
rep("flut('golpe',A.dano)","flut('golpe',dn)");rep("else{fere(t,A.dano,vD","else{fere(t,dn,vD")
rep("body.leme #arma{right:116px;","""#roda{inset:0;z-index:7;pointer-events:auto;touch-action:none;background:radial-gradient(circle,#1a0a0333,#1a0a03b8);display:grid;place-items:center;animation:clareia .12s}#roda[hidden]{display:none!important}
#rsv{height:calc(var(--h)*.97);width:calc(var(--h)*.97);filter:drop-shadow(0 8px 14px #1a0a03b3);animation:lab2 .16s ease-out}@keyframes lab2{from{transform:scale(.8);opacity:0}}
#rsv .ff{fill:url(#rc)}#rsv .fa:nth-of-type(n+6) .ff{fill:url(#rm)}#rsv .vz .ff{fill:#1f0e06;fill-opacity:.75}#rsv .sel .ff,#rsv .em .ff{fill:url(#rs)!important}#rsv.tem .sel:not(.em) .ff{fill:url(#rc)!important}#rcen small{font:700 12px/1.1 Barlow,sans-serif;color:#ff9a78;max-width:84px}#rsv .em image{transform:scale(1.12);transform-box:fill-box;transform-origin:center}#rsv .qb image{filter:grayscale(1) brightness(.55)}#rsv image{filter:drop-shadow(0 2px 2px #1a0a0399)}
#rsv text{font-family:Barlow,sans-serif;font-weight:800;pointer-events:none}.rt{font-size:15px;fill:#ffe3a3;letter-spacing:1.5px}.rn{font-size:15px;text-anchor:middle;paint-order:stroke;stroke:#1a0a03;stroke-width:3.5px;stroke-linejoin:round}
#rcen{position:absolute;width:calc(var(--h)*.345);height:calc(var(--h)*.345);border-radius:50%;padding:0;min-height:0;border:0;background:var(--base) center/104% 104%;color:var(--cr);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;box-shadow:inset 0 0 26px 8px #1a0a0399}#rcen strong{font:800 14px/1.05 Barlow,sans-serif;max-width:88px;text-shadow:var(--som)}#rcen .br u{width:46px;box-shadow:inset 0 0 0 1px #fbeac680}#rcen .br .ic{fill:var(--cr)}#rcen em{display:grid}#rcen em .ic{width:24px;height:24px;margin:2px 0 0}
#rima{position:absolute;left:max(16px,env(safe-area-inset-left));bottom:16px;min-height:48px;padding:6px 14px 6px 10px;display:flex;align-items:center;gap:8px;border:0;border-image:var(--ce) 46 fill/14px round;border-style:solid;border-width:0;background:none;color:var(--cr);text-align:left;font:700 13px/1.15 Barlow,sans-serif;text-shadow:var(--som)}#rima b{display:block;color:#ffc83d;font-size:16px}#rima .ic{width:26px;height:26px;margin:0}
#troca::before{content:"";position:absolute;inset:-5px;border-radius:50%;background:conic-gradient(var(--c,#8fbf4a) calc(var(--v,100)*1%),#1a0a0399 0);-webkit-mask:radial-gradient(closest-side,#0000 calc(100% - 5px),#000 calc(100% - 4px));mask:radial-gradient(closest-side,#0000 calc(100% - 5px),#000 calc(100% - 4px))}
body.leme #arma{right:116px;""")
rep("window.__g={get MI(){return MI},","window.__g={get MI(){return MI},ve,raioT,get vel(){return vel},RO,abreR,fechaR,pegaW,casasW,condW,qualP,tiroW,quedaW,entraM,envelheceW,desgasta,poeW,arrumaW,consertaW,retiraW,meusW,IMAS,COSW,atira,")
# ===== mar vivo: maré e altura das ondas nas águas, vento e correnteza =====
rep("const onda=(x,z,t)=>(.12+.88*sm(236,330,z))*(.4*sin(x*.055+t*.75)+.32*sin(z*.075-t*.95+x*.03));","const onda=(x,z,t)=>aguaU.a.value*(.12+.88*sm(236,330,z))*(.4*sin(x*.055+t*.75)+.32*sin(z*.075-t*.95+x*.03))+aguaU.m.value*sm(120,216,z);")
rep("const aguaU={t:{value:0}},","const aguaU={t:{value:0},m:{value:0},a:{value:1}},")
rep("matA.onBeforeCompile=s=>{s.uniforms.t=aguaU.t;s.vertexShader='uniform float t;\\n'","matA.onBeforeCompile=s=>{s.uniforms.t=aguaU.t;s.uniforms.mr=aguaU.m;s.vertexShader='uniform float t,mr;\\n'")
rep("+sin(position.z*.7+t*1.7)*.08;')};\n{const X=[]","+sin(position.z*.7+t*1.7)*.08+mr*smoothstep(120.,216.,position.z);')};\n{const X=[]")
rep("flatShading:true});m.onBeforeCompile=s=>{s.uniforms.t=aguaU.t;s.vertexShader='uniform float t;\\n'","flatShading:true});m.onBeforeCompile=s=>{s.uniforms.t=aguaU.t;s.uniforms.mr=aguaU.m;s.uniforms.oa=aguaU.a;s.vertexShader='uniform float t,mr,oa;\\n'")
rep("*.08+(.12+.88*smoothstep(236.,330.,position.z))*(","*.08+mr*smoothstep(120.,216.,position.z)+oa*(.12+.88*smoothstep(236.,330.,position.z))*(")
rep("x=rioX(z)+e.o*18;y=AG+.08;","x=rioX(z)+e.o*18;y=AG+.08+aguaU.m.value*sm(120,216,z);")
rep("else{navega(dt);S.bordo?","else{mareV(dt);navega(dt);inimigo(dt);riscos(dt);vtHud();S.bordo?")
rep("SOM.madeira();modoB()}\nfunction timaoOff","SOM.madeira();modoB();if(!S.fez.vt){S.fez.vt=1;aviso('As setas claras no guia mostram para onde o vento sopra.',5)}}\nfunction timaoOff")
rep("AMB.a.gain.setTargetAtTime(pa*.16*sm(26,3,da),n,.5)","AMB.a.gain.setTargetAtTime(pa*(.16+(S.bordo?.09*VTO.f:0))*sm(26,3,da),n,.5)")
rep("#roda{inset:0;","#vt{display:none}#vt path{stroke:#e6fbff;stroke-width:6;filter:drop-shadow(0 0 2px #06303f) drop-shadow(0 1px 1px #06303f);transition:opacity .4s}body.leme #vt{display:block}@media(pointer:fine){body.leme #joy{display:block;pointer-events:none}}\n#roda{inset:0;")
rep("window.__g={get MI(){return MI},","window.__g={get MI(){return MI},VTO,MR,rosa,corre,ventoEm,horaM,aguaU,onda,saida,")
# ===== frota: classes, painel do barco, estaleiro =====
rep("S=Object.assign(NOVO(),j);S.inv=","S=Object.assign(NOVO(),j);if(!j.fr)S.fr=null;S.inv=")
rep("inv:{madeira:0,","fr:{l:[],at:-1},prof:{},inv:{corda:0,lona:0,bomba:0,acucar:0,rum:0,tecido:0,especiaria:0,madeira:0,")
rep("armeiro:'Armeiro'}[painel]","armeiro:'Armeiro',est:'Estaleiro',rend:INI.eu?'Sua rendição':'Rendição',barco:painel==='barco'&&nauA()?C.n:''}[painel]")
rep("if(painel==='armeiro')h+=painelW();","if(painel==='armeiro')h+=painelW();if(painel==='barco')h+=painelB();if(painel==='est')h+=painelE();if(painel==='rend')h+=painelR();if(painel==='arm'&&valeP()>0)h+=`<div class=\"sep\">${ic('barril')}Porão: ${C.n}</div><div class=\"gr acn\">${bt('vporao','moeda','Vender a carga do porão','+$'+valeP())}</div>`;")
rep("if(D.w)compraW(D.w);","if(D.fr&&acFr(D.fr))return;if(D.w)compraW(D.w);")
rep("function abre(p){if(TRO)return;","function abre(p){if(TRO)return;VC=-1;BAUM=0;")
rep("if(S.bordo){$('arma').querySelector('span').innerHTML=ic('canhao');$('arma').setAttribute('aria-label','Disparar canhões');return}","if(S.bordo){hN_='';hudN();return}document.body.classList.remove('semcanhao');")
rep("const META=[","const META=[[()=>`Junte $150 com pesca e rancho ${min(150,floor(S.din))}/150`,()=>S.fr.l.length||S.din>=150,()=>null],[()=>'Compre o botinho no estaleiro',()=>S.fr.l.length>0,()=>MES],")
rep("[()=>'Suba a bordo do navio'","[()=>'Suba a bordo'");rep("()=>S.bordo?null:[S.nav.x,S.nav.z]]","()=>S.bordo||!nauA()?null:[S.nav.x,S.nav.z]]");rep("[()=>'Suba a escada da popa e pegue o timão',()=>S.fez.leme,()=>nvM(0,-8)]","[()=>'Pegue o timão',()=>S.fez.leme,()=>nauA()?nvM(0,C.lz):null]");rep("[()=>'Volte com o navio para o porto'","[()=>'Volte para o porto'")
rep("const ICA=[","const ICA=[[/bandeira/,'certo'],[/estaleiro|botinho/,'navio'],[/Junte/,'moeda'],")
rep("S.bordo.l?34:14","S.bordo.l?CLS[S.fr.l[S.fr.at].k].cam:CLS[S.fr.l[S.fr.at].k].cam2")
rep("#vt{display:none}","""#barco{display:none;right:16px;bottom:102px;width:54px;height:54px}body.bordo #barco{display:grid}#barco .ic{width:32px;height:32px}body.leme #barco{right:20px;bottom:112px}body.leme #alf{right:92px;bottom:112px}
#barco::before,body.bordo #arma::before{content:"";position:absolute;inset:-5px;border-radius:50%;background:conic-gradient(var(--c,#e0a01f) calc(var(--v,100)*1%),#1a0a0399 0);-webkit-mask:radial-gradient(closest-side,#0000 calc(100% - 5px),#000 calc(100% - 4px));mask:radial-gradient(closest-side,#0000 calc(100% - 5px),#000 calc(100% - 4px))}
#barco.meio{--b:#f0b04a;--b2:#d98a24}#barco.mal{--b:#ef7355;--b2:#c93a20;animation:bate_ .8s infinite alternate}@keyframes bate_{to{transform:scale(1.09)}}
#arma em{position:absolute;left:50%;bottom:-9px;transform:translateX(-50%);display:flex;align-items:center;gap:2px;padding:1px 8px 1px 5px;border-radius:10px;background:#33190b;color:#ffe9bd;font:800 14px/1.25 Barlow,sans-serif;z-index:1}#arma em .ic{width:14px!important;height:14px!important;margin:0;fill:#ffe9bd}
body.semcanhao.bordo #arma{display:none!important}
.nbs{display:grid;grid-template-columns:1fr 1fr;gap:8px 22px;margin:2px 0 14px}.nb{display:grid;grid-template-columns:24px 66px 1fr 44px;align-items:center;gap:6px;font-size:15px;font-weight:700}.nb .ic{width:22px;height:22px;margin:0}.nb u{height:14px;border-radius:7px;background:linear-gradient(90deg,var(--c) calc(var(--v)*1%),#5a341c55 0);box-shadow:inset 0 0 0 1.5px #6b3a2266}.nb b{text-align:right}
.nota{font-size:12px;line-height:1.2;font-weight:600;opacity:.85}.cst .f{color:#b23a1e}.gr.acn{margin-bottom:12px}.gr.seis{grid-template-columns:repeat(6,1fr);gap:10px}.volta{display:inline-flex;align-items:center;gap:6px;min-height:40px;padding:4px 16px 4px 8px;margin:0 0 10px;border:0;border-radius:20px;background:#33190b;color:#ffe9bd;font:800 15px Barlow,sans-serif}.volta .ic{width:24px;height:24px;margin:0;fill:#ffe9bd}
#vt{display:none}""")
rep("window.__g={get MI(){return MI},","window.__g={get MI(){return MI},INI,CXS,CLE,criaI,zeraI:someI,temPainel:()=>painel,rendeI,rendeN,afundaI,acRend,zonaP,get EP(){return EP},set EP(v){EP=v},")
rep("for(const k in ARMA){const g=new THREE.Group(),m=mod(k,g);m.rotation","for(const k in CLS){const g=CLS[k].g,v=g.visible;g.visible=true;s.add(g);const b=new THREE.Box3().setFromObject(g),e=b.getCenter(new V3()),z=b.getSize(new V3()).length();c.position.copy(e).add(new V3(1,.42,.75).normalize().multiplyScalar(z*2.1));c.lookAt(e);R.render(s,c);g2.clearRect(0,0,112,112);g2.drawImage(R.domElement,0,0);THUMB['n_'+k]=cv2.toDataURL();nv.add(g);g.visible=v}for(const k in ARMA){const g=new THREE.Group(),m=mod(k,g);m.rotation")
# ===== ruído procedural: relevo, costa, cor do chão, mar e sons =====
# relevo: cristas na serra e ondulação no campo. LIVRE (0 a 1) zera isso nos lotes, estradas, riachos, rio e lugares fixos
_e=re.search(r"const EST=(\[\[.*?\]\]\]);\n",s);assert _e;s=s.replace(_e[0],"const EST=ESTB;\n",1)
rep("function alt1(x,z){let h=(fbm(x/62+9,z/62)-.42)*17+(fbm(x/17,z/17)-.5)*2.2;","const ESTB="+_e[1]+""",RET=[[-54,54,-38,54],[-54,20,52,124],[18,72,52,114],[-102,-50,-64,10],[-36,52,-106,-36],[-104,-60,55,127],[-60,-26,-80,-34],[72,115,2,14]],
 FIX=[[128,-14,19],[-24,-128,16],[-98,38,17],[-4,203,64],[-118,262,16],[-72,-18,5],[44,-70,5],[-32,108,5],[60,92,5],[136,-34,5],[-146,4,5],[128,112,5],[-128,-52,5]];
const perS=(x,z,a,b)=>{const dx=b[0]-a[0],dz=b[1]-a[1],t=cl(((x-a[0])*dx+(z-a[1])*dz)/(dx*dx+dz*dz));return hypot(x-a[0]-dx*t,z-a[1]-dz*t)};
function LIVRE(x,z){let d=abs(x-rioX(z))-20;for(const [a,b,c,e] of RET)d=min(d,hypot(max(a-x,0,x-b),max(c-z,0,z-e)));for(const [a,b,r] of FIX)d=min(d,hypot(x-a,z-b)-r);if(d<=0)return 0;for(const [a,b] of ESTB)d=min(d,perS(x,z,a,b)-4);for(const P of RIA)for(let i=1;i<P.length;i++)d=min(d,perS(x,z,P[i-1],P[i])-7);return sm(0,24,d)}
// crista: ruído dobrado, com o desenho torcido por outro ruído para não sair em linha reta
const torce=(x,z,e,f)=>[x+(vn(x/e+31,z/e)-.5)*f,z+(vn(x/e,z/e+57)-.5)*f],crista=(x,z,e)=>{const [a,b]=torce(x,z,e*1.3,e*1.1),q=(u,v)=>(1-abs(2*vn(u,v)-1))**1.6;return q(a/e,b/e)*.72+q(a/e*2.2+5,b/e*2.2)*.28};
function relevo(x,z){const k=LIVRE(x,z);if(!k)return 0;const s=max(sm(98,165,-z),sm(145,190,abs(x))*.75*sm(190,150,z)),[a,b]=torce(x,z,38,22);return k*(s*((crista(x,z,44)-.42)*21)+(1-s)*((fbm(a/30+3,b/30)-.46)*9))}
function alt1(x,z){let h=(fbm(x/62+9,z/62)-.42)*17+(fbm(x/17,z/17)-.5)*2.2;""")
rep("if(h<1.2)h=1.2-(1.2-h)*.13;   //","h+=relevo(x,z);if(h<1.2)h=1.2-(1.2-h)*.13;   //")
# RIA precisa existir antes do primeiro alt1: já existe (alt1 só é chamado no RIA.forEach)
# costa e ilha: recorte irregular, igual ao de antes na frente da cidade e do cais
rep("+4*sin(x/13)+2.5*sin(x/5.3),rioL","+4*sin(x/13)+2.5*sin(x/5.3)+(fbm(x/29+50,3.7)-.5)*26*max(sm(-74,-96,x)*sm(8,24,abs(x+118)),sm(126,146,x)),rioL")
rep("(1+.1*sin(atan2(z-ILH.z,x-ILH.x)*3+1))","(1+BORDA(x-ILH.x,z-ILH.z))")
rep("const AG=-1.15,","const BORDA=(a,b)=>{const r=hypot(a,b)||1;return(fbm(a/r*1.35+20,b/r*1.35+20)-.5)*.62};\nconst AG=-1.15,")
# cor do chão: manchas grandes e pequenas torcidas, terra seca, mata fechada, ondinhas na areia
rep("const t=fbm(x/21,z/21),A=cA.setHex(0xa9b84a).lerp(cB.setHex(0xe0c566),sm(.42,.7,t)).lerp(cB.setHex(0x7fa242),sm(.5,.26,t)*.9);",
"""const [u,v]=torce(x,z,17,13),t=fbm(u/21,v/21)*.7+vn(u/64+4,v/64)*.3,A=cA.setHex(0xa9b84a).lerp(cB.setHex(0xe0c566),sm(.46,.7,t)).lerp(cB.setHex(0x7fa242),sm(.5,.28,t)*.9);
  A.lerp(cB.setHex(0x5f8f3c),sm(.6,.76,fbm(u/27+60,v/27))*.7);A.lerp(cB.setHex(0xcfa062),sm(.63,.74,fbm(u/12+11,v/12+80))*.6);""")
rep("A.offsetHSL(0,0,(hash(x,z)-.5)*.05);return A}","{const q=max(sm(20,6,abs(costa(x)-z)),z>300?1:0)*sm(3.2,1.2,h);A.offsetHSL((vn(x/8+3,z/8)-.5)*.018,0,(hash(x,z)-.5)*.045+(vn(x/6.5,z/6.5+30)-.5)*.05+q*.028*sin(z*1.05+(vn(x/9,z/9)-.5)*9))}return A}")
# grão fino do chão: uma textura pequena de ruído que se repete sem emenda, lida em dois tamanhos
rep("q.setAttribute('color',new THREE.BufferAttribute(c,3));const m=new THREE.Mesh(q,MAT);","""q.setAttribute('color',new THREE.BufferAttribute(c,3));
 const nG=128,dG=new Uint8Array(nG*nG*4),rG=(x,y,p)=>{const i=floor(x),j=floor(y),f=x-i,g=y-j,u=f*f*(3-2*f),v=g*g*(3-2*g),H=(a,b)=>hash((a%p+p)%p+p*3,(b%p+p)%p+9);return lerp(lerp(H(i,j),H(i+1,j),u),lerp(H(i,j+1),H(i+1,j+1),u),v)};for(let j=0;j<nG;j++)for(let i=0;i<nG;i++){const a=i/nG,b=j/nG,w=rG(a*8,b*8,8)*.4+rG(a*16,b*16,16)*.33+rG(a*43,b*43,43)*.27;dG.fill(cl(w)*255,(j*nG+i)*4,(j*nG+i)*4+4)}
 const tG=new THREE.DataTexture(dG,nG,nG);tG.wrapS=tG.wrapT=THREE.RepeatWrapping;tG.magFilter=THREE.LinearFilter;tG.minFilter=THREE.LinearMipmapLinearFilter;tG.generateMipmaps=true;tG.needsUpdate=true;
 const MATC=new THREE.MeshLambertMaterial({vertexColors:true,flatShading:true});MATC.onBeforeCompile=s=>{s.uniforms.gr={value:tG};s.vertexShader='varying vec2 vG;\\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\\nvG=position.xz;');s.fragmentShader='varying vec2 vG;uniform sampler2D gr;\\n'+s.fragmentShader.replace('#include <color_fragment>','#include <color_fragment>\\nfloat gn=texture2D(gr,vG*.115).r*.55+texture2D(gr,vec2(vG.y-vG.x*.4,vG.x+vG.y*.4)*.031).r*.45;diffuseColor.rgb*=1.+(gn-.5)*.42;')};
 const m=new THREE.Mesh(q,MATC);""")
# mar: três ondas de direções diferentes, tortas, em grupos fortes e fracos. A conta do navio e a do desenho têm que ser iguais
_o="(.72+.42*sin(X*.017+t*.06+1.7*sin(Z*.013-t*.045)))*(.4*sin(X*.055+t*.75+1.2*sin(Z*.023+t*.09))+.3*sin(Z*.075-t*.95+X*.03+1.1*sin(X*.019-t*.07))+.17*sin((X*.8+Z*.6)*.135-t*1.35+.9*sin(Z*.041-X*.027)))"
rep("(.4*sin(x*.055+t*.75)+.32*sin(z*.075-t*.95+x*.03))+aguaU.m.value",_o.replace('X','x').replace('Z','z')+"+aguaU.m.value")
_g=_o.replace('X','position.x').replace('Z','position.z')
rep("transformed.y+=sin(position.x*.55+t*1.3)*.09+sin(position.z*.7+t*1.7)*.08+mr*smoothstep(120.,216.,position.z)+oa*(.12+.88*smoothstep(236.,330.,position.z))*(.4*sin(position.x*.055+t*.75)+.32*sin(position.z*.075-t*.95+position.x*.03));",
"float on="+_g+";float mz=sin(position.x*.021+position.z*.034+t*.13+1.8*sin(position.z*.017-position.x*.012+t*.05));transformed.y+=(sin(position.x*.55+position.z*.23+t*1.3)*.09+sin(position.z*.7-position.x*.31+t*1.7)*.08)*(1.+.45*mz)+mr*smoothstep(120.,216.,position.z)+oa*(.12+.88*smoothstep(236.,330.,position.z))*on;vColor.rgb*=1.-.1*smoothstep(.1,.9,mz);vColor.rgb=mix(vColor.rgb,vec3(.6,.88,.9),.17*smoothstep(.28,.75,on*oa)*smoothstep(236.,330.,position.z));")
# sons: vento em rajadas, ondas que quebram uma a uma, e tiro que nunca sai igual
rep("if(!AMB){const b=AC.createBuffer(1,AC.sampleRate*3,AC.sampleRate),q=b.getChannelData(0);let l=0;for(let i=0;i<q.length;i++){l=l*.6+(random()*2-1)*.4;q[i]=l}const f=(t,fr,Q)=>{const s=AC.createBufferSource(),k=AC.createBiquadFilter(),g=AC.createGain();s.buffer=b;",
"""if(!AMB){const R_=AC.sampleRate,rui=(seg,tp)=>{const n=floor(seg*R_),e=floor(R_*.5),b=AC.createBuffer(1,n,R_),q=b.getChannelData(0),w=new Float32Array(n+e);let l=0,a=0,c=0,d=0,mx=0;for(let i=0;i<n+e;i++){const r=random()*2-1;if(tp==='r'){a=.99765*a+r*.099046;c=.963*c+r*.2965164;d=.57*d+r*1.0526913;l=a+c+d+r*.1848}else l=(l+.02*r)/1.02;w[i]=l}for(let i=0;i<n;i++){const k=i<e?i/e:1;q[i]=w[i]*Math.sqrt(k)+(i<e?w[n+i]*Math.sqrt(1-k):0);mx=max(mx,abs(q[i]))}for(let i=0;i<n;i++)q[i]*=.62/mx;return b},rosa_=rui(7,'r'),grave=rui(5,'m');const f=(t,fr,Q,b=rosa_)=>{const s=AC.createBufferSource(),k=AC.createBiquadFilter(),g=AC.createGain();s.buffer=b;""")
rep("s.start(0,random()*2);return g};AMB={v:f('lowpass',420,.4),a:f('bandpass',950,.5),c:f('highpass',2600,.2)}}","s.start(0,random()*4);g.k=k;return g};AMB={v:f('lowpass',420,.4),z:f('bandpass',620,3.2),a:f('bandpass',950,.5),m:f('lowpass',260,.3,grave),q:f('bandpass',1500,.35),c:f('highpass',2600,.2)}}")
_i=s.index("AMB.v.gain.setTargetAtTime(");_f=s.index("AMB.c.gain.setTargetAtTime(");assert 0<_f-_i<400
s=s[:_i]+"""const raj=cl(fbm(T*.16,3)*1.5-.25)*(.6+.8*VTO.f),dm=S.bordo?6:min(max(3,costa(P.x)-P.z-2),abs(hypot(P.x-ILH.x,P.z-ILH.z)-26)+3),dr=min(abs(abs(P.x-rioX(P.z))-8),riaD(P.x,P.z)*1.4),qb=vn(T*.21,8)*.55+vn(T*.47,21)*.45,on_=sm(.42,.8,qb),mar=sm(46,4,dm)*(.6+.6*VTO.f);
  AMB.v.gain.setTargetAtTime(pa*(.03+.085*raj+vel*.004),n,.5);AMB.v.k.frequency.setTargetAtTime(260+520*raj,n,.5);AMB.z.gain.setTargetAtTime(pa*.032*raj*raj*(S.bordo?1.8:1),n,.4);AMB.z.k.frequency.setTargetAtTime(430+430*raj+90*vn(T*.6,40),n,.35);
  AMB.a.gain.setTargetAtTime(pa*(.17+.05*vn(T*.9,60))*sm(26,3,dr)*(P.z<215?1:0),n,.4);AMB.a.k.frequency.setTargetAtTime(820+320*vn(T*.7,77),n,.3);AMB.m.gain.setTargetAtTime(pa*mar*(.14+.2*on_),n,.6);AMB.q.gain.setTargetAtTime(pa*mar*(.02+.16*on_*on_),n,on_>.4?.25:.9);AMB.q.k.frequency.setTargetAtTime(900+1500*on_,n,.4);"""+s[_f:]
rep("let RUI=null;function estouro","let RUI=null,RUV=[];function estouro")
rep("for(let i=0;i<q.length;i++)q[i]=random()*2-1}const n=AC.currentTime,f=(tp,fr,vol,d)=>{const s=AC.createBufferSource(),b=AC.createBiquadFilter(),g=AC.createGain();s.buffer=RUI;b.type=tp;b.frequency.setValueAtTime(fr,n);b.frequency.exponentialRampToValueAtTime(fr*.25,n+d);g.gain.setValueAtTime(vol,n);g.gain.exponentialRampToValueAtTime(.0008,n+d);s.connect(b).connect(g).connect(AC.destination);s.start(n,random()*.1,d+.02)};f('lowpass',3800*gr,v,l);f('lowpass',420*gr,v*.9,l*1.8);",
"""for(let i=0;i<q.length;i++)q[i]=random()*2-1;for(let k=0;k<3;k++){const b=AC.createBuffer(1,RUI.length,AC.sampleRate),w=b.getChannelData(0);let e=1,p=1;for(let i=0;i<w.length;i++){if(i%(90+k*47)===0)p=.45+random()*.55;e+=(p-e)*.02;w[i]=(random()*2-1)*e}RUV.push(b)}}const pt_=.91+random()*.18,B_=RUV[floor(random()*3)],f=(tp,fr,vol,d,at=0)=>{const n=AC.currentTime+at,s=AC.createBufferSource(),b=AC.createBiquadFilter(),g=AC.createGain();s.buffer=B_;s.loop=true;s.playbackRate.value=pt_;b.type=tp;b.frequency.setValueAtTime(fr*pt_,n);b.frequency.exponentialRampToValueAtTime(fr*.25,n+d);g.gain.setValueAtTime(vol,n);g.gain.exponentialRampToValueAtTime(.0008,n+d);s.connect(b).connect(g).connect(AC.destination);s.start(n,random()*.3);s.stop(n+d+.02)};f('lowpass',3800*gr,v*1.25,l);f('lowpass',420*gr,v*1.15,l*1.8);if(v>.12)f('lowpass',650*gr,v*.2,l*2.6,.19+random()*.16);""")
rep("window.__g={get MI(){return MI},","window.__g={get MI(){return MI},LIVRE,relevo,alt1,costa,estouro,get AMB(){return AMB},ambiente,setAC:a=>{AC=a;AMB=null;RUI=null;RUV=[]},")
# ===== imagem: superfícies (cedo, junto dos materiais) e acabamento (no fim, antes do laço) =====
_m="MAT2=new THREE.MeshLambertMaterial({vertexColors:true,flatShading:true,side:THREE.DoubleSide});"
rep(_m,_m+"\n"+open(P+'superficie.js').read())
rep("const m=new THREE.Mesh(q,MATC);","rica(MATC,{e:.11,a:.15,b:.16,chao:1});const m=new THREE.Mesh(q,MATC);")
rep("const o=new THREE.Mesh(g,m);o.position.y=AG;","ricaAgua(m);m.userData.agua=1;const o=new THREE.Mesh(g,m);o.position.y=AG;")
rep("smoothstep(120.,216.,position.z);')};\n{const X=[]","smoothstep(120.,216.,position.z);')};ricaAgua(matA);\n{const X=[]")
rep("MATG=vento({side:THREE.DoubleSide},.32,false,true);","MATG=vento({side:THREE.DoubleSide},.32,false,true);rica(MATV,{e:.5,a:.05,b:.05,l:.3});rica(MATF,{e:.5,a:.02,b:.04,l:.4});rica(MATP,{e:.5,a:.02,b:.05,l:.35});rica(MATG,{e:.5,a:.02,b:.02,l:.2,sn:1});")
rep("let qF=0,qT=0,qN=0;function laco",open(P+'imagem.js').read()+"let qF=0,qT=0,qN=0;function laco")
rep("if(qF/qT<33){qN++;","if(qF/qT<33&&(CRI||!caiG())){qN++;")
rep("{quadro(dt);CRI?R.render(criaC,camR):R.render(DEN?casa:scene,cam)}","{quadro(dt);pinta(dt)}")
rep("#ini button:active{","#ini #img_{position:absolute;right:max(20px,env(safe-area-inset-right));top:16px;min-height:44px;padding:4px 26px;font-size:15px}\n#ini button:active{")
rep("window.__g={get MI(){return MI},","window.__g={get MI(){return MI},pinta,GF,nivelG,caiG,RFX,alt,")
# ===== física: sólidos no choque do personagem e água calma junto do seu barco =====
rep("function bate(o,r){for(const c of OBS){const R0=c.r;if(!R0)continue;","function bate(o,r){for(const c of OBS){const R0=c.r;if(!R0||c.sol)continue;")
rep("cerca(o,r);o.x=cl(o.x,-192,192)","cerca(o,r);empurraS(o,r);o.x=cl(o.x,-192,192)")
rep("let qF=0,qT=0,qN=0;function laco","fixaSolidos();let qF=0,qT=0,qN=0;function laco")
rep("*.08)*(1.+.45*mz)+mr*","*.08)*(1.+.45*mz)*smoothstep(bc.z*.9,bc.z*2.2+3.,distance(position.xz,bc.xy))+mr*")
rep("window.__g={get MI(){return MI},","window.__g={get MI(){return MI},SOL,ROP,CLE,CSC,bate,empurraS,flutua,larg,bdN,POC,novoFuro,furaVela,")
rep("const aguaU={t:{value:0},m:{value:0},a:{value:1}},","const aguaU={t:{value:0},m:{value:0},a:{value:1},bc:{value:new THREE.Vector3(-9999,-9999,1)}},")
rep("s.uniforms.mr=aguaU.m;","s.uniforms.mr=aguaU.m;s.uniforms.bc=aguaU.bc;",2)
rep("uniform float t,mr,oa;","uniform vec3 bc;uniform float t,mr,oa;");rep("uniform float t,mr;","uniform vec3 bc;uniform float t,mr;")
rep("transformed.y+=sin(position.x*.55+t*1.3)*.09+sin(position.z*.7+t*1.7)*.08+mr*","transformed.y+=(sin(position.x*.55+t*1.3)*.09+sin(position.z*.7+t*1.7)*.08)*smoothstep(bc.z*.9,bc.z*2.2+3.,distance(position.xz,bc.xy))+mr*")
rep("riscos(dt);vtHud();","riscos(dt);pocas(dt);vtHud();")
rep("bate(P,S.mont?.75:.35)}","empurraG(P,S.mont?.75:.35);bate(P,S.mont?.75:.35)}");rep("P.z+=mvz*dt;bate(P,.35);","P.z+=mvz*dt;empurraG(P,.35);bate(P,.35);")
rep("lim=h0>19||","lim=abs(X)>197||h0>19||")   # nada de capim além da borda do mapa
# o cão não anda sobre a água: espera em terra e reaparece perto do dono quando ele volta
rep("if(b.k!=='Pug'&&alt(b.x,b.z)<-.3){","if(b.k==='Pug'){if(alt(b.x,b.z)<AG-.1&&deck(b.x,b.z)==null&&!naPt(b.x,b.z)){b.x-=sin(b.r)*o.v*dt;b.z-=cos(b.r)*o.v*dt;o.v=0}}else if(alt(b.x,b.z)<-.3){")
rep("let tx=P.x-sin(P.r)*2.2","if(D>45&&!S.bordo&&alt(P.x-sin(P.r)*6,P.z-cos(P.r)*6)>AG){b.x=P.x-sin(P.r)*6;b.z=P.z-cos(P.r)*6}let tx=P.x-sin(P.r)*2.2")
# ===== modelos leves: modelos.json (feito por fonte/arte/dieta.mjs), versões simples ao longe e só o que está à vista =====
_a=s.index("const ART=await(async()=>{");_b=s.index("const LIN=Float32Array.from",_a);import os as _os
s=s[:_a]+"""const ART=await(async()=>{const r=await fetch('modelos.json');if(!r.ok)throw new Error('modelos '+r.status);const tot=TAMANHO,rd=r.body.getReader(),ch=[];let n=0;
  for(;;){const {done,value}=await rd.read();if(done)break;ch.push(value);n+=value.length;$('go').textContent='Montando o porto… '+min(99,floor(n/tot*100))+'%'}
  // aparelho antigo sem descompressão no navegador: usa o arquivo completo
  if(typeof DecompressionStream==='undefined'){const q=await fetch('arte.json');if(!q.ok)throw new Error('modelos '+q.status);return q.json()}
  const z=b64(JSON.parse(await new Blob(ch).text()).z),B=await new Response(new Blob([z]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer(),U=new Uint8Array(B),h=new DataView(B).getUint32(0,true),H=JSON.parse(new TextDecoder().decode(U.subarray(4,4+h))),A=H.r;let o=4+h;const I=U.subarray(o,o+=H.nt*6),P=U.subarray(o,o+=H.nv*9),C=U.subarray(o,o+=H.nt*3);for(const k in H.m)A[k]={e:H.m[k][0],L:H.m[k].slice(1),I,P,C,nt:H.nt,nv:H.nv};return A})();
// abre um modelo do pacote: pontos, índices e cor por triângulo
function abreM(a,l){if(a.p)return{q:new Int16Array(b64(a.p).buffer),c:b64(a.c)};const [n,v,t0,v0]=a.L[l],V=new Int16Array(v*3),q=new Int16Array(n*9),c=new Uint8Array(n*3),nt=a.nt*3,nv=a.nv;let novo=0;for(let j=0;j<3;j++){let s=0;for(let i=0,o=v0+j*nv;i<v;i++,o++){const z=a.P[o]|a.P[o+nv*3]<<8|a.P[o+nv*6]<<16;s+=z>>1^-(z&1);V[i*3+j]=s}let r=0;for(let i=0,o=t0*3+j;i<n;i++,o+=3)r=c[i*3+j]=r+a.C[o]&255}
  for(let i=0,o=t0*3;i<n*3;i++,o++){const w=novo-(a.I[o]|a.I[o+nt]<<8);if(w===novo)novo++;q[i*3]=V[w*3];q[i*3+1]=V[w*3+1];q[i*3+2]=V[w*3+2]}return{q,c}}
""".replace("TAMANHO",str(_os.path.getsize(R_+'modelos.json')))+s[_b:]
rep("function gm(k){if(GEO[k])return GEO[k];const a=ART[k],q=new Int16Array(b64(a.p).buffer),c=b64(a.c),p=","const GEOL={};function gm(k,l=0){if(l){const g=GEOL[k+l];if(g)return g}else if(GEO[k])return GEO[k];const a=ART[k],{q,c}=abreM(a,l),p=")
rep("g.computeVertexNormals();return GEO[k]=g}","g.computeVertexNormals();g.userData={k,l,nl:a.L?a.L.length:1};return l?GEOL[k+l]=g:GEO[k]=g}")
rep("const c=DCO[k]||=b64(ART[k].c),","const c=DCO[k]||=abreM(ART[k],0).c,")
rep("O3.updateMatrix();m.setMatrixAt(k,O3.matrix);m.instanceMatrix.needsUpdate=true};","O3.updateMatrix();if(m.mm){O3.matrix.toArray(m.mm,k*16);VIlv.suj=true;return}m.setMatrixAt(k,O3.matrix);m.instanceMatrix.needsUpdate=true};")
rep("if(a.k>=0){instA[a.t].setMatrixAt(a.k,a.m);instA[a.t].instanceMatrix.needsUpdate=true}","if(a.k>=0){const m=a.l?instL[a.t][a.l]:instA[a.t];m.setMatrixAt(a.k,a.m);m.instanceMatrix.needsUpdate=true}")
rep("instA.forEach(m=>m.count=0);for(const a of ARV)","instL.forEach(L=>L.forEach(m=>m.count=0));for(const a of ARV)")
rep("const m=instA[a.t];a.k=m.count++;m.setMatrixAt(a.k,a.m)}instA.forEach(m=>m.instanceMatrix.needsUpdate=true)}","a.l=nivelL(instA[a.t].geometry,d,a.s);const m=instL[a.t][a.l];a.k=m.count++;m.setMatrixAt(a.k,a.m)}for(const L of instL)L.forEach(sobeM)}")
rep("poda(dt);fauna(dt);","fauna(dt);")
_a=s.index("let podT=0;function poda(dt){");_b=s.index("a.l=nivelL(",_a);s=s[:_a]+"function poda(){const c=cam.position;instL.forEach(L=>L.forEach(m=>m.count=0));for(const a of ARV){const x=a.x-c.x,z=a.z-c.z,d=hypot(x,z),g=instA[a.t].geometry,r=raioG(g)*a.s;if(!a.q||d>scene.fog.far||d>30&&fora(x,z,d,r)||oculto(a.x,a.m.elements[13]+r*.6,a.z,r,true)){a.k=-1;continue}"+s[_b:]
rep("const cen=DEN?casa:scene;","const cen=DEN?casa:scene;if(!DEN){cam.updateMatrixWorld();vista(dt)}")
# objetos trazidos de fora (fonte/arte/tripo.py): lista de lugares em fonte/objetos.json
rep("const SOLK=/^(","const SOLK=/^(x_.*|")
rep("fixaSolidos();let qF=0","for(const o of "+open(P+'objetos.json').read().strip()+"){if(!ART[o.k])continue;const m=mod(o.k);m.position.set(o.x,chao(o.x,o.z)+(o.y||0),o.z);m.rotation.y=(o.r||0)*PI/180;m.scale.setScalar(o.s||1)}fixaSolidos();let qF=0")
rep("fixaSolidos();let qF=0","fixaSolidos();\n"+"const TAPA=ART._tapa||{};"+open(P+'leve.js').read()+"scene.children.slice().forEach(o=>o.isInstancedMesh&&enxuga(o));let qF=0")
# o chão em blocos: o que está atrás da câmera não vai para o desenho
rep("const m=new THREE.Mesh(q,MATC);m.receiveShadow=true;scene.add(m)}","""const A=q.attributes.position.array,Q=q.attributes.color.array,G=new Map();for(let t=0;t<A.length;t+=9){const k=floor((A[t]+A[t+3]+A[t+6])/150)*99+floor((A[t+2]+A[t+5]+A[t+8])/150);(G.get(k)||G.set(k,[]).get(k)).push(t)}for(const L of G.values()){const a=new Float32Array(L.length*9),b=new Float32Array(L.length*9);L.forEach((t,i)=>{for(let j=0;j<9;j++){a[i*9+j]=A[t+j];b[i*9+j]=Q[t+j]}});const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(a,3));g.setAttribute('color',new THREE.BufferAttribute(b,3));g.computeVertexNormals();const m=new THREE.Mesh(g,MATC);m.receiveShadow=true;scene.add(m)}}""")
# ===== nado: personagem, bandido e cavalo nadam; os outros bichos não entram na água. O cachorro saiu do jogo (28/12/2026) =====
rep("[['Pug',2,7],['Sheep',2,39]","[['Sheep',2,39]")
rep("o.g.material.dispose()});BC=[...S.bic.map(mkBicho)","o.g.material.dispose()});S.bic=S.bic.filter(b=>b.k!=='Pug');BC=[...S.bic.map(mkBicho)")
rep("fixaSolidos();\nconst TAPA","fixaSolidos();\n"+open(P+'nado.js').read()+"const TAPA")
rep("const HC=256,TAU=PI*2,","const HC=256,")
rep("else alvoV=5.4*f*fr*(ag?.45:riac?.7:1);","else alvoV=nadando?2.7*f*(S.ene<=6?.6:1):5.4*f*fr*(ag?.45:riac?.7:1);")
rep("P.r=wr(P.r+da*min(1,dt*11))}else curva","P.r=wr(P.r+da*min(1,dt*(nadando?4.5:11)))}else curva")
rep("if(P.z>150&&alt(P.x,P.z)<-4.4","if(S.mont&&P.z>150&&alt(P.x,P.z)<-4.4")
rep("cv.position.set(c.x,chao(c.x,c.z),c.z);const s=chao(c.x+sin(c.r)*1.1,c.z+cos(c.r)*1.1)-chao(c.x-sin(c.r)*1.1,c.z-cos(c.r)*1.1);","const cn=chaoP(c.x,c.z,TREG),cn_=cn>alt(c.x,c.z)+.05&&!naPt(c.x,c.z)&&deck(c.x,c.z)==null;if(cn_)espumaB(c.x,c.z,vCav);cv.position.set(c.x,cn+(cn_?sin(t*2)*.04:0),c.z);const s=cn_?-.35:chaoP(c.x+sin(c.r)*1.1,c.z+cos(c.r)*1.1,TREG)-chaoP(c.x-sin(c.r)*1.1,c.z-cos(c.r)*1.1,TREG);")
rep("else{eu.position.set(S.eu.x,chao(S.eu.x,S.eu.z)+y,S.eu.z);eu.rotation.set(0,S.eu.r,0)}","else poeEu(y,dt)")
rep("povoP(dt);balas(dt)","nado(dt);povoP(dt);balas(dt)")
rep("y=eu.position.y+(S.mont?1.1:1.3);","y=lerp(eu.position.y,supA(P.x,P.z)-.55,S.mont||S.bordo?0:ndQ)+(S.mont?1.1:1.3);")
rep("(DEN?acoesC():acoes())","(DEN?acoesC():nadando?acoesN():S.bordo||!S.chp?acoes():acaoCh(acoes()).sort((a,b)=>a.d-b.d))")
rep("if(!rodando||painel||constr||DEN||TRO)return;if(MI.on){guarda();return}","if(!rodando||painel||constr||DEN||TRO||nadando)return;if(MI.on){guarda();return}")
rep("if(!b){aviso('Chegue mais perto da terra ou do cais.',2.5);return}","if(!b){if(!pula())aviso('Chegue mais perto da terra ou do cais.',2.5);return}")
rep("C.remos?null:{d:0,t:'Largar o tim","C.remos?NAU.v<1&&lugarP()?{d:0,t:'Pular na água',s:.9,f:pula,pode:true}:null:{d:0,t:'Largar o tim")
rep("&&!A.length)A.push({d:1,t:'Descer em terra',s:.35,f:desce,pode:true});return A}","&&!A.length)A.push({d:1,t:'Descer em terra',s:.35,f:desce,pode:true});if(!s&&!A.length&&NAU.v<2.2&&abs(B.x)>1&&lugarP())A.push({d:1,t:'Pular na água',s:.6,f:pula,pode:true});return A}")
# bichos
_a=s.index("if(o.v){b.x+=sin(b.r)*o.v*dt;b.z+=cos(b.r)*o.v*dt;if(b.k==='Pug')");_b=s.index("passoB(o,dt);o.g.position.set(b.x,",_a)
s=s[:_a]+"{const x0=b.x,z0=b.z,ca=b.k==='Horse';if(o.v){b.x+=sin(b.r)*o.v*dt;b.z+=cos(b.r)*o.v*dt;if(D<110)bate(b,.45)}if(ca)cavaloA(b,x0,z0,o);else if(D<110||o.v)seco(b,x0,z0,o,dt)}\n    "+s[_b:]
rep("o.g.position.set(b.x,chao(b.x,b.z)+(b.k==='Pug'?.02:0),b.z);const s=alt(","const nd=b.k==='Horse'&&funda(b.x,b.z)>TREG&&deck(b.x,b.z)==null&&!naPt(b.x,b.z);if(nd)espumaB(b.x,b.z,o.v);o.g.position.set(b.x,b.k==='Horse'?chaoP(b.x,b.z,TREG):chao(b.x,b.z),b.z);const s=nd?.25:alt(")
rep("b.x+=sin(b.r)*o.v*dt;b.z+=cos(b.r)*o.v*dt;bate(b,.7);if(alt(b.x,b.z)<-.6){b.x-=.1*Math.sign(b.x-rioX(b.z))*-1}","{const x0=b.x,z0=b.z;b.x+=sin(b.r)*o.v*dt;b.z+=cos(b.r)*o.v*dt;bate(b,.7);seco(b,x0,z0,o,dt,1)}")
# bandidos
rep("py=alt(n.x,n.z)+(n.alto||0);if(BP","nd=!n.alto&&funda(n.x,n.z)>PEITO,py=nd?supA(n.x,n.z)-PEITO:alt(n.x,n.z)+(n.alto||0);if(BP")
rep("if(n.vis||ve(n.x,py+1.6,n.z,P.x,eu.position.y+1.2,P.z)){tiroB(n,D)","if(!nd&&(n.vis||ve(n.x,py+1.6,n.z,P.x,eu.position.y+1.2,P.z))){tiroB(n,D)")
rep("n.r=wr(n.r+wr(ra-n.r)*min(1,dt*9));n.v+=(va-n.v)","if(nd){va=min(va,1.8);mi=ag=0}n.r=wr(n.r+wr(ra-n.r)*min(1,dt*9));n.v+=(va-n.v)")
rep("n.g.position.set(n.x,py+off,n.z);n.g.rotation.set(0,n.r,0);return true}","n.nq=(n.nq||0)+((nd?1:0)-(n.nq||0))*min(1,dt*6);if(n.w)n.w.visible=n.nq<.3;if(n.nq>.01){n.np=(n.np||0)+dt*(1.2+n.v*2.1)*cl(n.v*2);poeN(n.g,n.x,n.z,n.r,poseN(n,n.np,cl(n.v/1.5),n.nq),n.g.scale.y,n.nq,py+off);espumaB(n.x,n.z,n.v)}else{n.g.position.set(n.x,py+off,n.z);n.g.rotation.set(0,n.r,0)}return true}")
rep("(random()-.5)*1.6,.55,.12+vel*.012,0xe6fbf8)}else if","(random()-.5)*1.6,.55,(.12+vel*.012)*(nadando||funda(S1.x,S1.z)>1?.38:1),0xe6fbf8)}else if")
rep("S.per=c.p;document.activeElement","S.per=c.p;S.chp=null;chSem=false;document.activeElement")
rep("const ICA=[","const ICA=[[/Pegar o chap/,'chapeu'],[/Pular na/,'sede'],")
rep("if(nd){va=min(va,1.8);","if(nd){if(n.per&&n.per.ch)tiraCh(n);va=min(va,1.8);")
# ===== pesca com vara (28/12/2026) =====
rep("const TAPA=ART._tapa||{};",open(P+'pesca.js').read()+"const TAPA=ART._tapa||{};")
rep("inv:{corda:0,","inv:{galho:0,fibra:0,linha:0,corda:0,")
rep("Object.assign(NOME,{corda:'Corda',","Object.assign(NOME,{galho:'Graveto',fibra:'Fibra de folha',linha:'Linha de pesca',corda:'Corda',")
rep("IC.tecido=IC.lona;","IC.tecido=IC.lona;IC.galho=IC.madeira;IC.fibra=IC.muda;IC.linha=IC.corda;")
rep("nadando?acoesN():S.bordo||!S.chp?acoes():acaoCh(acoes()).sort((a,b)=>a.d-b.d))","nadando?acoesN():acaoV(S.bordo||!S.chp?acoes():acaoCh(acoes()).sort((a,b)=>a.d-b.d)))")
rep("nado(dt);povoP(dt)","nado(dt);pescaT(dt);dicaV();povoP(dt)")
rep("const fer_=window.__fer||(prog>0&&atual&&atual.fer);","seguraV();const fer_=window.__fer||(prog>0&&atual&&atual.fer);")
rep("(window.__fer||prog>0&&atual&&atual.fer)===k;","((window.__fer||prog>0&&atual&&atual.fer)===k||k==='vara'&&vrM);")
rep("ganha('madeira',4)}});","ganha('madeira',4);setTimeout(()=>ganha('galho',2),800);setTimeout(()=>ganha('fibra',2),1600)}});")
rep("[['tabua',2,5],['ferro',1,2],","[['tabua',2,5],['tecido',1,2],['ferro',1,2],")
rep("S.inv.bala+=n.chefe?8:3;if(n.chefe){","S.inv.bala+=n.chefe?8:3;if(random()<.45)S.inv.tecido++;if(n.chefe){")
rep("if(D.fr&&acFr(D.fr))return;","if(D.fr&&acFr(D.fr))return;if(D.vp)clicaV(D.vp);")
rep("'','','data-t')}</div>`;","'','','data-t')}</div>`+painelV();if(painel==='merc')h+=painelM();")
rep("arm:'Armazém',alf:'Alforje'","arm:'Armazém',merc:'Mercado de pesca',alf:'Alforje'")
rep("casaP('barraca2',8.8,207.2,-PI/2+.12,3.8,2.4);","casaP('barraca2',8.8,207.2,-PI/2+.12,3.8,2.4);casaP('barraca2',...BPT,PI,3.8,2.4);")
rep("const GP2=[","const GP2=[['Seu Nico',BPT[0],BPT[1]+2.4,PI,{rs:1,pe:0x8a5a3c,cab:0,cc:0x8f8a84,bb:3,tp:1,c1:0x4a6f5a,c2:0x7a4a26,c3:0x4a4038,ch:1,c5:0xb98548},['O peixe do rio gosta de sombra. Embaixo da ponte é bom.','Vara de galho serve, mas quebra logo. A minha aguenta bem mais.']],")
rep("function acoesP(ad){","function acoesP(ad){if(!S.mont)for(const [x,z] of [[6.5,207.4],[BPT[0],BPT[1]-2.2]])ad(x,z,2.7,'Mercado de pesca',.1,()=>abre('merc'),true,undefined,-.4);")
rep("const ICA=[","const ICA=[[/Mercado de pesca/,'loja'],[/Pegar a vara/,'vara'],")
rep("PNT={x:2,z:168.3,y:.6}","PNT={x:2,z:168.3,y:.6},BPT=[70,13.6]")
# ===== menos brilho na tela, a pedido do dono (28/12/2026) =====
rep("S.bordo||!S.chp?acoes():acaoCh(acoes())","S.bordo||!S.chp&&!CHF.length?acoes():acaoCh(acoes())")
rep("[/Pegar o chap/,'chapeu'],","[/chapéu$/,'chapeu'],")
rep("n.morto=.001;","n.morto=.001;if(!n.treino&&n.per&&n.per.ch)tiraCh(n);")
# rio e mar se encontram em z=200: ali os dois ficam lisos, senão abre uma fresta que brilha
rep("vec3 transformed=position;transformed.y+=(sin(position.x*.55+t*1.3)*.09+sin(position.z*.7+t*1.7)*.08)*","vec3 transformed=position;transformed.y+=(sin(position.x*.55+t*1.3)*.09+sin(position.z*.7+t*1.7)*.08)*smoothstep(0.,9.,abs(position.z-200.))*")
rep("*.08)*(1.+.45*mz)*","*.08)*(1.+.45*mz)*smoothstep(0.,9.,abs(position.z-200.))*")
rep("+oa*(.12+.88*smoothstep(236.,330.,position.z))*on;","+oa*(.12*smoothstep(0.,9.,position.z-200.)+.88*smoothstep(236.,330.,position.z))*on;")
rep("transformed.y+=sin(position.x*2.1+position.z*1.7-t*3.4)*.05;')};","transformed.y+=sin(position.x*2.1+position.z*1.7-t*3.4)*.05;');s.fragmentShader=s.fragmentShader.replace('#include <lights_fragment_end>',CALMA)};")
rep("size:5,transparent:true,opacity:0","size:3.2,transparent:true,opacity:0")
rep("r.addColorStop(.25,'#ffffffaa');r.addColorStop(1,'#fff0');g.fillStyle=r;g.fillRect(0,0,64,64)","r.addColorStop(.12,'#ffffff88');r.addColorStop(.35,'#ffffff30');r.addColorStop(.7,'#ffffff0a');r.addColorStop(1,'#fff0');g.fillStyle=r;g.fillRect(0,0,64,64)")
rep("matB.opacity=luz*.85;","matB.opacity=luz*.6;")
rep("new THREE.MeshBasicMaterial({color:0xf2fffb,transparent:true,opacity:.6})","new THREE.MeshBasicMaterial({color:0xf2fffb,transparent:true,opacity:.32})")
# borboletas: menos, menores e só em cima do campo
rep("const NB=TOQUE?14:24","const NB=TOQUE?6:10")
rep("O3.scale.set(k?-1:1,1,1);O3.updateMatrix();BB","{const e=alt(b.x,b.z)<AG+.6||P.z>205?.0001:.7;O3.scale.set(k?-e:e,e,e)}O3.updateMatrix();BB")
rep("window.__g={get MI(){return MI},","window.__g={get MI(){return MI},fere,CB,")
# ===== jogo dentro de um desenho de giz de cera (28/12/2026): opção no botão Imagem =====
rep("// ---------- níveis: o automático desce sozinho",open(P+'giz.js').read()+"// ---------- níveis: o automático desce sozinho")
rep("window.pronto=true;$('go').disabled=false;","if(GF.modo==='giz')ligaGiz(1);if(R.capabilities.isWebGL2)btG.hidden=false;window.pronto=true;$('go').disabled=false;")
rep("window.__g={get MI(){return MI},","window.__g={get MI(){return MI},ligaGiz,andaGiz,gzM,get gzP(){return gzP},")
rep("body.semcanhao.bordo #arma{","body.giz #noite{opacity:.12!important}body.semcanhao.bordo #arma{")
rep("dia:1,h:6.5","dia:1,h:8")
# ===== telas em papel e giz (28/12/2026): troca as peças de madeira e couro, as letras e a logo =====
import re as _re,base64 as _b6
s=_re.sub(r'\bBarlow\b(?![A-Za-z0-9+/]{4})','GizT',s);s=s.replace('Rye,serif','GizB,serif')
_u=lambda n,t:'url(data:'+t+';base64,'+_b6.b64encode(open(P+'ui/'+n,'rb').read()).decode()+')'
for _n in ('bt','ba','base','pomo','placa','painel','ct','ce'):
    s,_q=_re.subn(r'--'+_n+r':url\(data:image/webp;base64,[A-Za-z0-9+/=]+\)',lambda m:'--'+_n+':'+_u(_n+'.webp','image/webp'),s);assert _q==1,(_n,_q)
s,_q=_re.subn(r'<link rel="stylesheet" href="https://fonts.googleapis[^>]*>','',s);assert _q==1
_i=s.index('</style>',s.index('/* luneta */'));s=s[:_i]+"@font-face{font-family:GizT;src:"+_u('letra.woff2','font/woff2')+" format('woff2');font-weight:100 900;size-adjust:97%;ascent-override:92%;descent-override:30%}@font-face{font-family:GizB;src:"+_u('titulo.woff2','font/woff2')+" format('woff2')}:root{--placav:"+_u('placav.webp','image/webp')+";--placaz:"+_u('placaz.webp','image/webp')+";--logo:"+_u('logo.webp','image/webp')+"}"+open(P+'papel.css').read()+s[_i:]
# créditos: fora da tela a pedido do dono (31/12/2026); ficam no arquivo creditos.txt, que vai junto do jogo (a licença dos ícones exige)
rep('<small style="position:absolute;right:16px;bottom:10px;color:#f3e3c0b0;font-size:12px;font-weight:500">Ícones: game-icons.net, CC BY 3.0</small>',"")
# mapa: papel onde ainda não se pintou, cor onde já
rep("g.drawImage(mapaBase,(ox+HALF-W/2/e)*ME,(oz+HALF-H/2/e)*ME,W/e*ME,H/e*ME,0,0,W,H);","g.drawImage(mapaBase,(ox+HALF-W/2/e)*ME,(oz+HALF-H/2/e)*ME,W/e*ME,H/e*ME,0,0,W,H);if(GF.giz)papelMapa(g,ox,oz,W,H,e);")
rep("g.fillStyle=l.cla?'#ead8b4':'#2b170ce8';g.fill();g.lineWidth=sel?3.5:1.8;g.strokeStyle=sel?'#ff7a2b':'#b98f55'","g.fillStyle=l.cla?'#f7bd35':'#fffdf6';g.fill();g.lineWidth=sel?4:2.5;g.strokeStyle=sel?'#e2452e':'#23305e'")
rep("g.fillStyle=l.cla?'#6b3514':'#f7e7c4';g.fill(P2","g.fillStyle='#23305e';g.fill(P2")
rep("g.lineWidth=4;g.strokeStyle='#2b170c';g.lineJoin='round';g.strokeText('$'+l.p,x,y+r+14);g.fillStyle='#ffd15c'","g.lineWidth=4;g.strokeStyle='#fffdf6';g.lineJoin='round';g.strokeText('$'+l.p,x,y+r+14);g.fillStyle='#23305e'")
rep("g.strokeStyle=t?'#f6bd38':'#fff2d6'","g.strokeStyle=t?'#f08a2c':'#23305e88'")
# roleta de armas
for _a,_b in (('#6d3a1c','#fffdf6'),('#99592c','#fbf5e6'),('#3f2a1c','#dcebf9'),('#5f452f','#cfe2f6'),('#c8822e','#f7c955'),('#f3c057','#f7bd35')):rep('stop-color="'+_a+'"','stop-color="'+_b+'"')
rep('<circle r="197" fill="#2b1409"/><circle r="194" fill="#7a4622"/><circle r="194" fill="none" stroke="#c8953c" stroke-width="2.5"/><circle r="173" fill="#2b1409"/>','<circle r="197" fill="#23305e"/><circle r="193" fill="#2f7fd0"/><circle r="173" fill="#23305e"/>')
rep('stroke="#e9c98a" stroke-opacity="${k?.55:.22}"','stroke="#2f7fd0" stroke-opacity="${k?.8:.35}"')
rep('stroke="#1a0a03" stroke-opacity=".7" stroke-width="7"','stroke="#23305e" stroke-width="8"')
rep("fill=\"${qualP(k)>.75?'#fff1cf':qualP(k)>.5?'#ffbf4a':'#ff7d55'}\"","style=\"fill:${qualP(k)>.75?'#23305e':qualP(k)>.5?'#b8720c':'#cf3b25'}\"")
rep("qualP(k)>.75?'':qualP(k)>.5?'#ffbf4a':'#ff8d66'","qualP(k)>.75?'':qualP(k)>.5?'#ffe08a':'#ffd0c0'")
# ===== mapa: a arte do dono no lugar do mapa antigo (28/12/2026). Imagem: fonte/arte/mapa.py grava mapa.webp =====
_a=s.index("// mapa desenhado à mão");_b=s.index("const LUG=()=>[",_a);s=s[:_a]+s[_b:]
_a=s.index("function mapa(c){");_b=s.index("// ===================== OBJETIVOS",_a);s=s[:_a]+open(P+'mapa.js').read()+"\n"+s[_b:]
rep("window.__g={get MI(){return MI},","window.__g={get MI(){return MI},naArte,LUG,")
_a=s.index("// mapa: o que ainda não foi pintado aparece como papel");_b=s.index("\n",s.index("function papelMapa(",_a));s=s[:_a]+s[_b+1:]
# ===== alforje com aba Criar (28/12/2026): receitas por categoria =====
rep("const TAPA=ART._tapa||{};",open(P+'criar.js').read()+"const TAPA=ART._tapa||{};")
rep("VC=-1;BAUM=0;","VC=-1;BAUM=0;ABA=0;CAT=null;")
rep("let h=`<header><h2>${T}</h2>","let h=`<header>${painel==='alf'?abasA():`<h2>${T}</h2>`}")
rep("if(painel==='alf')h+=`<div class=\"gr\">","if(painel==='alf')h+=ABA?painelCri():`<div class=\"gr\">")
rep("'','','data-t')}</div>`+painelV();","'','','data-t')}${tlV()}</div>`;")
rep("if(D.fr&&acFr(D.fr))return;","if(clicaC(D))return desenha();if(D.fr&&acFr(D.fr))return;")
# ===== ofício (28/12/2026): rendimento pelo tamanho, ferramenta tosca, desgaste e conserto =====
rep("const TAPA=ART._tapa||{};",open(P+'oficio.js').read()+"const TAPA=ART._tapa||{};")
rep("const O3=new THREE.Object3D(),inst=","""// tamanho de cada árvore: fina, média, grossa ou gigante (o tronco e a copa mudam junto com o que ela rende)
for(const a of ARV){if(![0,1,3,4,5].includes(a.t))continue;const h=hash(a.x*3.7,a.z*1.9);a.c=h<.3?'f':h<.76?'m':'g';if(h>.965&&hypot(a.x,a.z)>62&&a.z<150&&!LOTE.some(l=>l.s&&hypot(a.x-l.s[0],a.z-l.s[1])<14))a.c='x';[a.s,a.w]=a.c==='f'?[a.s*.74,.74]:a.c==='g'?[a.s*1.16,1.22]:a.c==='x'?[1.45*1.75,1.3]:[a.s,1];a.R=a.c==='x'?1.15:a.c==='g'?.6:.45}
const O3=new THREE.Object3D(),inst=""")
rep("O3.scale.setScalar(q?a.s:.0001);O3.updateMatrix();(a.m||=","{const e=q?a.s:.0001,w=e*(a.w||1);O3.scale.set(w,e,w)}O3.updateMatrix();(a.m||=")
rep("a.o.r=q===1?.45:0}","a.o.r=q===1?a.R||.45:0}")
rep("espalha('arbusto',","const ARBU=espalha('arbusto',");rep("espalha('pedra',TOUQUE".replace('TOUQUE','TOQUE'),"const PDRA=espalha('pedra',TOQUE")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,rendA,rendP,qualF,usaF,colB,leva,diaC,porArv,OBS,empurraS,")
_a=s.index("  for(const p of PED)if(!S.ped[p.i])ad(");_b=s.index("\n",s.index("  if(m1)A.push({d:d1-.8,t:'Cortar árvore'",_a));s=s[:_a]+"  acoesO(A,ad);"+s[_b:]
rep("for(const k in S.ped)if(--S.ped[k]<=0)delete S.ped[k];","for(const k in S.ped)if(--S.ped[k]<=0)delete S.ped[k];diaC();")
rep("S.fer.enxada?.45:1","qualF('enxada')==='ferro'?.45:1")
rep("f.ri=i;ad(o.x,o.z,2.2,t,s,f,p,fe)","const f1=fe==='enxada'?()=>{f();usaF('enxada',4)}:f;f1.ri=f.ri=i;ad(o.x,o.z,2.2,t,s,f1,p,fe)")
rep("const ICA=[","const ICA=[[/gravetos/,'galho'],[/Pegar pedra|Quebrar/,'pedra'],[/^Cortar|machado/,'machado'],[/picareta/,'picareta'],")
rep("${tlV()}</div>`;","${tlV()}${tlF()}</div>`;")
rep("cst(r)}</button>`}).join('')}</div>`;","cst(r)}</button>`}).join('')}</div>`+(painel==='forja'?painelF():'');")
# mina maior: veios novos no fim da lista (o salvo guarda pelo número)
rep("['carvao',-19,-138]].forEach(([k,x,z],i)=>{","['carvao',-19,-138],['minerio',-35,-118,1],['minerio',-37,-137],['carvao',-38,-124],['pedra',-9,-119,1],['minerio',-9,-130],['carvao',-11,-137],['pedra',-29,-112,1],['minerio',-15,-142,1]].forEach(([k,x,z,q=0],i)=>{")
rep("a.scale.setScalar(1.25);a.rotation.y=i;","a.scale.setScalar(q?1.7:1.25);a.rotation.y=i;")
rep("const p={i,k,x,z,m:g,o:{x,z,r:1.3}};","const p={i,k,x,z,q,m:g,o:{x,z,r:q?1.7:1.3}};if(q)g.scale.setScalar(1.25);")
# ===== fogo e comida (28/12/2026): fogueira, fogão a lenha, panela e espeto =====
rep("const TAPA=ART._tapa||{};",open(P+'fogo.js').read()+"const TAPA=ART._tapa||{};")
rep("inv:{galho:0,","inv:{ensopado:0,canjica:0,galho:0,")
_a=s.index("    if(S.inv.peixe>0)ad(...L.fogo,3.4,'Assar peixe'");_b=s.index("S.fome<80)}",_a);s=s[:_a]+"    acoesF(ad)}"+s[_b+len("S.fome<80)}"):]
_a=s.index("()=>ingr().length>1?'Cozinhar marmita'");_b=s.index("CM.fogao.tr=.4});",_a);s=s[:_a]+"()=>(S.fgo||0)>0?'Cozinhar no fogão':'Pôr lenha no fogão',.1,()=>abreFg('fogao'));"+s[_b+len("CM.fogao.tr=.4});"):]
_a=s.index(",ingr=()=>[");_b=s.index(";",_a);s=s[:_a]+s[_b:]
rep("  S.chuva=max(0,S.chuva-h);if(antes<5","  S.chuva=max(0,S.chuva-h);gastaFg(h);if(antes<5")
rep("function refazCon(){","function refazCon(){refazFg();")
rep("let luz=0,camF=0;function ceu(dt){","let luz=0,camF=0;function ceu(dt){fogoT(dt);")
rep("const pf=hypot(P.x-L.fogo[0],P.z-L.fogo[1])<16;","const Fp=luzFg(P,16),pf=!!Fp;")
rep("if(pf)lamp.position.set(L.fogo[0],1.6,L.fogo[1]);","if(pf)lamp.position.set(Fp[0],alt(...Fp)+1.6,Fp[1]);")
rep("pof(CHA[0],CHA[1],CHA[2],","if(S.fgo>0)pof(CHA[0],CHA[1],CHA[2],")
rep("LZ.fo.intensity=10*fl;","LZ.fo.intensity=S.fgo>0?10*fl:0;")
rep("i===3?.55*fl:","i===3?(S.fgo>0?.55*fl:0):")
rep("arm:'Armazém',merc:","arm:'Armazém',fogo:FGA==='fogao'?'Fogão a lenha':'Fogueira',merc:")
rep("if(painel==='merc')h+=painelM();","if(painel==='merc')h+=painelM();if(painel==='fogo')h+=painelG();")
rep("(painel==='forja'?painelF():'')","(painel==='forja'?painelN()+painelF():'')")
rep("${tlV()}${tlF()}</div>`;","${tlV()}${tlF()}${tlP()}</div>`;")
rep("const d=5+floor(random()*18);setTimeout","revPn();const d=5+floor(random()*18);setTimeout")
rep("flut('lupa',n+'/8');","achaPn(.05);flut('lupa',n+'/8');")
rep("const ICA=[","const ICA=[[/no fogão/,'panela'],[/fogueira/,'fogo'],")
rep("'Peixe assado enche mais que milho.'","'Peixe no espeto enche mais que milho. Leve um graveto.'")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,FGM,lugarFg,naoFg,abreFg,horaF,luzFg,achaPn,gastaFg,FOGO,refazFg,abreF:o=>abreFg(o),")
# ===== igreja, cemitério, freira, velho doido e roubo do cofre (28/12/2026) =====
rep("const TAPA=ART._tapa||{};",open(P+'tranca.js').read()+open(P+'arromba.js').read()+open(P+'largada.js').read()+open(P+'prosa.js').read()+open(P+'igreja.js').read()+"const TAPA=ART._tapa||{};")
rep("inv:{ensopado:0,","inv:{gazua:0,ensopado:0,")
rep("const EST=ESTB;","const EST=[...ESTB,[[2,200],[-7,198]],[[-7,198],[-27,194]]];")
rep("// tamanho de cada árvore: fina","for(const a of ARV)if(a.x>-66&&a.x<-26&&a.z>184&&a.z<204){a.x=-67-hash(a.x,a.z)*5;a.y=alt(a.x,a.z)}\n// tamanho de cada árvore: fina")
rep("lim=abs(X)>197||","lim=abs(X)>197||abs(X+36)<9&&abs(Z-194)<6.5||")
rep("for(const o of GP2){const d=hypot(P.x-o.x,P.z-o.z);o.g.visible","for(const o of GP2){if(o.fi)continue;const d=hypot(P.x-o.x,P.z-o.z);o.g.visible")
rep("povoP(dt);balas(dt);","povoP(dt);povoI(dt);balas(dt);")
rep("anima(dt);fantasma();ceu(dt);","gazT(dt);anima(dt);fantasma();ceu(dt);")
rep("  acoesP(ad);if(P.z>205","  acoesP(ad);acoesI(A,ad);barraP(A);if(P.z>205")
rep("fogo:FGA===","gaz:'Cofre',fogo:FGA===")
rep("if(painel==='fogo')h+=painelG();","if(painel==='fogo')h+=painelG();if(painel==='gaz')h+=painelZ();")
rep("if(random()<.45)S.inv.tecido++;","if(random()<.45)S.inv.tecido++;if(random()<(n.chefe?1:.22)){S.inv.gazua++;setTimeout(()=>flut('gazua','+1'),1200)}")
rep("setTimeout(()=>ganha('bala',10),700);","setTimeout(()=>ganha('bala',10),700);setTimeout(()=>ganha('gazua',2),2100);")
rep("const ICA=[","const ICA=[[/cofre|Cofre/,'gazua'],[/sopa/,'panela'],[/Rezar|Confessar/,'coracao'],")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,RS,rioX,AG,IGR,locI,denI,naIg,FIEL,PADRE,FREI,POBR,AJUD,VELHO,IGM,emCulto,quemVe,flagra,abreGz,gazT,moveZ,soltaZ,okZ,TZ,get GZN(){return GZN},tocaSino,get sinoN(){return sinoN},povoI,barulho,velho,")
# ===== clima: estações, chuva, neblina e raio (28/12/2026) =====
rep("const TAPA=ART._tapa||{};",open(P+'clima.js').read()+"const TAPA=ART._tapa||{};")
rep(" const MATC=new THREE.MeshLambertMaterial("," MATC=new THREE.MeshLambertMaterial(");rep("function corChao(","let MATC;function corChao(")
rep("  S.chuva=max(0,S.chuva-h);gastaFg(h);","  S.chuva=max(0,S.chuva-h);climaH(h);gastaFg(h);")
rep("if(random()<.3)S.chuva=3+random()*5;if(S.chuva>0)noite","if(S.chuva>0)noite")
rep("function ceu(dt){fogoT(dt);","function ceu(dt){fogoT(dt);climaT(dt);")
rep("ch=S.chuva>0?1:0,dia=S.h>5.4","ch=CLV.n,dia=S.h>5.4")
rep("if(ch){cT.lerp(cB.setHex(dia?0x7f959c:0x10182c),.75);cH.lerp(cB.setHex(dia?0xb4c0bb:0x202a40),.75)}","if(ch){cT.lerp(cB.setHex(dia?0x7f959c:0x10182c),.75*ch);cH.lerp(cB.setHex(dia?0xb4c0bb:0x202a40),.75*ch)}")
rep("sun.intensity=lerp(a[4],b[4],t)*(ch?.35:1)","sun.intensity=lerp(a[4],b[4],t)*(1-.65*ch)")
rep("multiplyScalar(ch?0:dia?1:.35)","multiplyScalar((1-ch)*(dia?1:.35))")
rep("estrelas.material.opacity=ch?0:luz*.9","estrelas.material.opacity=(1-ch)*luz*.9")
rep("chuva.visible=!!ch;if(ch){","chuva.visible=CLV.r>.03;if(chuva.visible){chuva.geometry.setDrawRange(0,ceil(NCH*min(1,CLV.r+.12))*2);")
rep("(S.chuva>0?.2:0),.3,1)","(S.chuva>0?.1+.3*CLV.r:0),.3,1)")
rep("pa*(S.chuva>0?.09:0)","pa*(S.chuva>0?.03+.085*CLV.r:0)")
rep("u.ch.value=S.chuva>0?1:0","u.ch.value=CLV.n")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,CLV,estacao,poeC,raio:raioC,climaH,climaT,sorteiaC,MATV,MATC,")
# ===== jóquei: pista oval, baias e corrida (28/12/2026) =====
rep("const TAPA=ART._tapa||{};",open(P+'joquei.js').read()+"const TAPA=ART._tapa||{};")
rep("function alt1(x,z){let h=","const jqD=(x,z)=>hypot(x-cl(x,-62,-26),z-141);\nfunction alt1(x,z){let h=")
rep("   // sem buracos: baixada vira campo quase plano","{const d=jqD(x,z);if(d<32)h=lerp(1.7,h,sm(24,32,d))}   // sem buracos: baixada vira campo quase plano")
rep("+(fbm(x/7,z/7)-.5)*1.1*sm(ILH.r,8,e))}return h}","+(fbm(x/7,z/7)-.5)*1.1*sm(ILH.r,8,e))}{const d=jqD(x,z);if(d<20)h=lerp(1.7,h,sm(17,20,d))}return h}")
rep("for(const a of ARV)if(a.x>-66&&a.x<-26&&a.z>184","for(const a of ARV)if(jqD(a.x,a.z)<25){const cx=cl(a.x,-62,-26),l=hypot(a.x-cx,a.z-141)||1,q=26+hash(a.x,a.z)*8;let dx=(a.x-cx)/l,dz=(a.z-141)/l;if(dz>-.2){dz=-abs(dz)-.3;dx=a.x<-44?-1:1;const e=hypot(dx,dz);dx/=e;dz/=e}a.x=cx+dx*q;a.z=141+dz*q;a.y=alt(a.x,a.z);if(estD(a.x,a.z)<4)a.x-=7}\nfor(const a of ARV)if(a.x>-66&&a.x<-26&&a.z>184")
rep("poeI(m,c++,x,h,z,G1()*6,esc[0]+G1()*esc[1])","poeI(m,c++,x,h,z,G1()*6,(esc[0]+G1()*esc[1])*(jqD(x,z)<24?0:1))")
rep("lim=abs(X)>197||","lim=abs(X)>197||abs(jqD(X,Z)-10)<5.4||abs(Z-121)<4&&X>-61&&X<-15||")
rep("povoI(dt);balas(dt);","povoI(dt);joqueiT(dt);empurraJ();balas(dt);")
rep("acoesI(A,ad);barraP(A);","acoesI(A,ad);barraP(A);acoesJ(A,ad);")
rep("const v=d||PV.on;$('pista').hidden=!v||constr;","if(JC.e)return;const v=d||PV.on;$('pista').hidden=!v||constr;")
rep("const ICA=[","const ICA=[[/jóquei|baia/,'ferradura'],")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,JQ,JL,JC,JG,RIV,posJ,sJ,jqD,inscreve,joqueiT,GALD,RAIAS,vagasJ,")
# ===== foz dos riachos no nível do rio (28/12/2026): desce antes da margem e termina por baixo da água do rio =====
rep("  L0.forEach(([x,z],i)=>{const o={x,z,q,i,y:lerp(y[i],AG,sm(L0.length-16,L0.length-5,i))};","  let foz=L0.findIndex(([x,z],i)=>{const k=rioL(z);return i>L0.length/2&&lerp(-3.1-2.8*k,alt1(x,z),sm(5+6*k,19+12*k,abs(x-rioX(z))))<AG+.25});if(foz<0)foz=L0.length-6;\n  L0.forEach(([x,z],i)=>{const o={x,z,q,i,fz:i>foz+2,y:lerp(y[i],AG+.02,sm(foz-19,foz,i))-.5*sm(foz-1,foz+2,i)};")
rep("if(a.q!==b.q||p.q!==a.q)continue;","if(a.q!==b.q||p.q!==a.q||b.fz)continue;")
rep("if(A.q!==B.q){O3.scale.setScalar(.0001)","if(A.q!==B.q||B.fz){O3.scale.setScalar(.0001)")
# ===== nascer na praia e mapa como item (28/12/2026) =====
rep("const TAPA=ART._tapa||{};",open(P+'nasce.js').read()+"const TAPA=ART._tapa||{};")
rep("inv:{gazua:0,","inv:{mapa:0,gazua:0,")
rep("function comeca(){if(rodando)return;","function comeca(){if(rodando)return;if(!temSave&&!S.fez.nasc){S.fez.nasc=1;naPraia()}")
rep("modoB();Object.assign(S.eu,{x:1.5,z:192});Object.assign(S.cav,{x:-3.5,z:180});S.h=min(23,S.h+3);","modoB();naPraia();Object.assign(S.cav,{x:-3.5,z:180});S.h=min(23,S.h+3);")
rep("'. Um vizinho te trouxe para casa.'","'. Você acordou em uma praia.'")
rep("modoB();Object.assign(S.eu,{x:1.5,z:192});Object.assign(S.cav,{x:-3.5,z:180});S.fome=S.sede=55;","modoB();naPraia();Object.assign(S.cav,{x:-3.5,z:180});S.fome=S.sede=55;")
rep("Você desmaiou. A taverna te acolheu e cobrou $30.","Você desmaiou e acordou em uma praia. Sumiram $30.")
rep("Object.assign(S.eu,{x:-3,z:222,r:PI})","naPraia()")
rep("if(k==='KeyM')abre('mapa');","if(k==='KeyM'&&temMp())abre('mapa');")
rep("if(D.c&&S.din>=COMPRA[D.c]){","if(D.c&&S.din>=COMPRA[D.c]&&!(D.c==='mapa'&&temMp())){")
rep(",S.din<p)).join('')}${Object.entries(MUN)",",S.din<p||k==='mapa'&&temMp())).join('')}${Object.entries(MUN)")
rep("achaPn(.05);","achaPn(.05);achaMp(k);")
rep("function hud(){","function hud(){mapaT();")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,praias,praiaAl,naPraia,achaMp,temMp,cai,get temSave(){return temSave},")
rep("if(D.t!=null){S.inv.bala+=60;S.inv.cartucho+=20;S.din+=1500;S.inv.tabua+=120;S.inv.pedra+=40;S.inv.ferro+=10;aviso('Material de teste no alforje')}","if(D.t!=null&&!SRV)kitT();")
rep("${tl('martelo','Material de teste','','','data-t')}","")
rep("if(painel==='alf')h+=ABA?painelCri():`<div class=\"gr\">","if(painel==='alf')h+=ABA?painelCri():`<div class=\"gr\">${tl('martelo','Material de teste','','','data-t')}")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,kitT,")
# tabela de preços para o fiscal do servidor (testes/fiscal.py grava em servidor/precos.json)
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,TABP:()=>({VENDE,COMPRA,MERC,MUN,CIDC,SEMV,ITJ:Object.fromEntries(Object.entries(ITJ).map(([k,v])=>[k,[v.c,v.p]])),ARMA:Object.fromEntries(Object.entries(ARMA).map(([k,v])=>[k,[v.$||0,v.cap||1]])),CLS:Object.fromEntries(Object.entries(CLS).map(([k,v])=>[k,[v.$||0,Math.max(v.CANH?.length||0,novaNau(k).n)]])),EQP:Object.fromEntries(Object.entries(EQP).map(([k,v])=>[k,v.$])),LOTE:LOTE.map(l=>l.p),CASK:Object.fromEntries(Object.entries(CASK).map(([k,v])=>[k,v.tot])),LJ:Object.fromEntries(Object.entries(LJ).map(([k,v])=>[k,v.soc||0])),INV:Object.keys(NOVO().inv)}),")
# ===== dentro da igreja: câmera entre as paredes e banco para sentar (28/12/2026) =====
rep("if(S.bordo)poeB(y);else poeEu(y,dt)","if(SBI)poeSB();else if(S.bordo)poeB(y);else poeEu(y,dt)")
rep("vtHud();S.bordo?moveB(dt):","vtHud();SBI?sentadoI():S.bordo?moveB(dt):")
rep("  camG+=((S.mont&&vel>7.5?1:0)-camG)*min(1,dt*1.3);camB+=","  if(dnI&&!S.mont&&!S.bordo&&!constr&&naIg(S.eu.x,S.eu.z,.1)){cameraI(dt);return}\n  camG+=((S.mont&&vel>7.5?1:0)-camG)*min(1,dt*1.3);camB+=")
rep("if(MI.on)cameraA(dt);else camera(dt);","if(MI.on){cameraA(dt);if(dnI){const [a,b]=denI(cam.position.x,cam.position.z),[x,z]=locI(cl(a,-4.1,4.1),cl(b,-7.1,7.1));cam.position.set(x,min(cam.position.y,yIG+3.9),z)}}else camera(dt);")
rep("chuva.visible=CLV.r>.03;","chuva.visible=CLV.r>.03&&!dnI;")
rep("else lamp.position.set(P.x+sin(P.r+.6)*.9,eu.position.y+2.2,P.z+cos(P.r+.6)*.9);","else if(!dnI)lamp.position.set(P.x+sin(P.r+.6)*.9,eu.position.y+2.2,P.z+cos(P.r+.6)*.9);if(dnI)lamp.intensity=26+20*luz;")
rep("const ICA=[","const ICA=[[/Sentar|Levantar/,'balanco'],")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,get SBI(){return SBI},bancoI,sentaI,levantaI,get dnI(){return dnI},")
rep("const jqD=","const LOTEJ=[[-22.5,-13.5,172.5,180.5],[-16.5,-10.5,-113.5,-106.5]],noLJ=(x,z)=>LOTEJ.some(([a,b,c,d])=>x>a&&x<b&&z>c&&z<d);const jqD=") if "const jqD=" in s else rep("function jqD(","const LOTEJ=[[-22.5,-13.5,172.5,180.5],[-16.5,-10.5,-113.5,-106.5]],noLJ=(x,z)=>LOTEJ.some(([a,b,c,d])=>x>a&&x<b&&z>c&&z<d);function jqD(")
rep("*(jqD(x,z)<24?0:1))","*(jqD(x,z)<24||noLJ(x,z)?0:1))")
# ===== lojas vivas: carpintaria, ferreiro, mina e mercado do porto (28/12/2026) =====
rep("const TAPA=ART._tapa||{};",open(P+'lojas.js').read()+"const TAPA=ART._tapa||{};")
rep("inv:{mapa:0,","inv:{cabo:0,prego:0,sal:0,salgado:0,mapa:0,")
rep("madeira:3,tabua:5,pedra:3,minerio:6,carvao:5,ferro:30}","madeira:2,tabua:3,pedra:2,minerio:4,carvao:3,ferro:21}")
rep("climaH(h);gastaFg(h);","climaH(h);gastaFg(h);setTimeout(lojasH,0);")
rep("ad(...FER.loc(4.6,2.2),3.4,'Forja do ferreiro',.1,()=>abre('forja'));","ad(...FER.loc(4.6,2.2),3.4,'Forja do ferreiro',.1,()=>abreLj('ferr'));")
rep("ad(...EST_.loc(-3.4,2.4),3.2,'Carpintaria',.1,()=>abre('banca'));","")
rep("ad(x,z,2.7,'Mercado de pesca',.1,()=>abre('merc')","ad(x,z,2.7,'Mercado de pesca',.1,()=>x<20?abreLj('merc'):abre('merc')")
rep("  acoesP(ad);acoesI(A,ad);","  acoesP(ad);acoesLj(ad);acoesI(A,ad);")
rep("joqueiT(dt);empurraJ();","joqueiT(dt);empurraJ();lojasT(dt);")
rep("gaz:'Cofre',","gaz:'Cofre',loja:'',")
rep("${painel==='alf'?abasA():","${painel==='loja'?abasJ():painel==='alf'?abasA():")
rep("if(painel==='gaz')h+=painelZ();","if(painel==='gaz')h+=painelZ();if(painel==='loja')h+=painelJ();")
rep("if(clicaC(D))return desenha();","if(D.lj)return clicaJ(D.lj);if(clicaC(D))return desenha();")
rep("a=S.roca.filter(r=>r.g>=1).length,ch=S.chuva;S.chuva=0;","a=S.roca.filter(r=>r.g>=1).length,ch=S.chuva;if(h>1)lojasFora(h);S.chuva=0;")
rep("const ICA=[","const ICA=[[/Entregar a carga/,'saco'],[/Carpintaria do porto/,'martelo'],[/Balcão da mina/,'picareta'],")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,LJ,ITJ,at_,LJP,LJM,LJG,ljS,ljE,fatJ,cobJ,pagJ,horaJ,lojasH,lojasFora,compraJ,vendeJ,encomJ,trabJ,ganhoJ,taxaJ,abreLj,pedidosJ,pegaJ,entregaJ,socioJ,saiSocJ,temF,get LJF(){return LJF},")
# ===== casas que abrem (28/12/2026) =====
rep("const TAPA=ART._tapa||{};",open(P+'casas.js').read()+"const TAPA=ART._tapa||{};")
rep("inv:{cabo:0,","inv:{joia:0,barro:0,tijolo:0,telha:0,porta:0,bauP:0,bauG:0,cama:0,mesa:0,armario:0,tranca1:0,tranca2:0,cabo:0,")
rep("function bate(o,r){","function bate(o,r){if(SL&&o===S.eu){ficaS(o,r);return}")
rep("function deck(x,z){","function deck(x,z){if(SL_()&&naSl(x,z))return SL_().y;")
rep("(DEN?acoesC():","(DEN?acoesC():SL?acoesS():")
rep("  if(dnI&&!S.mont","  if(SL){cameraS(dt);return}if(dnI&&!S.mont")
rep("chuva.visible=CLV.r>.03&&!dnI;","chuva.visible=CLV.r>.03&&!dnI&&!SL;")
rep("else if(!dnI)lamp.position.set(","else if(!dnI&&!SL)lamp.position.set(")
rep("nadando?acoesN():","nadando?acoesN().concat(ptN()).sort((a,b)=>a.d-b.d):")
rep("if(MI.on){cameraA(dt);","if(MI.on){cameraA(dt);if(SL){const [a,b]=denS(SL,cam.position.x,cam.position.z),[x,z]=locS(SL,cl(a,-SL.w+.25,SL.w-.25),cl(b,-SL.p+.25,SL.p-.25));cam.position.set(x,min(cam.position.y,SL.y+SL.h-.4),z)}")
rep("acoesLj(ad);acoesI(A,ad);","acoesLj(ad);acoesPt(ad);acoesI(A,ad);")
rep("lojasT(dt);","lojasT(dt);salaT();")
rep("loja:'',","loja:'',senha:'Porta',")
rep("if(painel==='loja')h+=painelJ();","if(painel==='loja')h+=painelJ();if(painel==='senha')h+=painelS();")
rep("if(D.lj)return clicaJ(D.lj);","if(D.lj)return clicaJ(D.lj);if(D.sn)return clicaS(D.sn);")
rep("const ICA=[","const ICA=[[/Porta trancada/,'tranca1'],[/Entrar na casa/,'porta'],[/^Procurar/,'lupa'],")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,SALAS,CASC,get SL(){return SL},locS,denS,entraS,saiS,portaC,segC,tenC,tentaC,csS,abertaC,get SENN(){return SENN},")
# ===== cartório, banco e casa própria (28/12/2026) =====
rep("const TAPA=ART._tapa||{};",open(P+'obra.js').read()+"const TAPA=ART._tapa||{};")
rep("inv:{joia:0,","inv:{fogaoI:0,joia:0,")
rep("fer:{machado:0,","fer:{martelo:0,machado:0,")
rep("return i>=0&&S.terra.includes(i)};","return i>=0&&S.terra.includes(i)||!!(S.cas&&typeof S.cas.find==='function'&&S.cas.length&&meuTer(x,z))};")
rep("Object.entries(ITEM).map(([k,o])=>`<button data-k","Object.entries(ITEM).filter(([k])=>mostraIt(k)).sort((a,b)=>!!b[1].casa-!!a[1].casa).map(([k,o])=>`<button data-k")
rep("""<img alt="" src="${THUMB[k]||''}">${cst(o)}</button>`""","""${o.casa?ic('casa'):`<img alt="" src="${THUMB[k]||''}">`}${cst(o)}</button>`""")
rep("if(S.mont)montar();constr='cerca';","if(S.mont)montar();constr=S.planta?'k_'+S.planta:'cerca';")
rep("function montaC(k,g,x,z,r,mat){","function montaC(k,g,x,z,r,mat){if(k.startsWith('k_')){const c=k.slice(2),{P,T}=partesC(c),m=peca([...P[1].slice(1),...T[2],...T[3],...T[4]],g);if(mat)m.material=mat;return}")
rep("  if(!meuEm(x-w,z-p)||!meuEm(x+w,z+p))porque='Fora da sua terra';","  if(o.casa)porque=naoCasa(x,z,w,p);else if(constr==='cerca'&&S.cas&&S.cas.length&&meuTer(x,z)&&loteEm(x,z)<0&&S.con.filter(c=>c.k==='cerca'&&meuTer(c.x,c.z)&&loteEm(c.x,c.z)<0).length>=S.cas.reduce((a,c)=>a+CASK[c.k].cer,0))porque='Chegou ao limite de cerca';else if(!meuEm(x-w,z-p)||!meuEm(x+w,z+p))porque='Fora da sua terra';")
rep("o=ITEM[constr];if(o.din)S.din-=o.din;else gasta(o.c);","o=ITEM[constr];if(o.casa){fincaC(o.casa,x,z,rotC);return}if(o.din)S.din-=o.din;else gasta(o.c);")
rep("acoesPt(ad);","acoesPt(ad);acoesOb(ad);if(!S.mont)ad(...BCP,2.8,'Banco e cartório',.1,()=>abre('banco'));")
rep("salaT();","salaT();obraT();")
rep("senha:'Porta',","senha:'Porta',bau:'Baú',obra:'Obra',banco:'',")
rep("${painel==='loja'?abasJ():","${painel==='banco'?abasK():painel==='loja'?abasJ():")
rep("if(painel==='senha')h+=painelS();","if(painel==='senha')h+=painelS();if(painel==='bau')h+=painelBa();if(painel==='obra')h+=painelO();if(painel==='banco')h+=painelK();")
rep("if(D.sn)return clicaS(D.sn);","if(D.sn)return clicaS(D.sn);if(D.ob)return painel==='bau'?clicaB(D.ob):clicaO(D.ob);")
rep("const ICA=[","const ICA=[[/Banco e cartório/,'moeda'],[/Entrar na sua casa/,'casa'],[/Ver a obra/,'casa'],[/Pôr material/,'tabua'],[/artel/,'martelo'],[/fundação|enxada/,'arar'],[/Pôr os móveis/,'mesa'],[/Abrir o baú/,'bauP'],")
rep("function refazCon(){","function refazCon(){if(typeof S.cas==='object'&&CASPR_())refazCas();")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,CASK,etM,casS,CASM,naoCasa,fincaC,refazCas,covO,faltaO,cavaO,poeO,marO,poeMov,saidaM,meuTer,BCO,BCP,diaA,diaO,acP,partesC,")
# ===== moinho, taverna, panos, cana e preço do armazém (28/12/2026) =====
rep("const TAPA=ART._tapa||{};",open(P+'comida.js').read()+"const TAPA=ART._tapa||{};")
rep("inv:{fogaoI:0,","inv:{farinha:0,pao:0,cana:0,m_cana:0,carne:0,salgada:0,fogaoI:0,")
rep("k==='broto'||k==='milho'?k:'p_'+k","k==='broto'||k==='milho'?k:k==='cana'?'milho':'p_'+k")
rep("'+$'+p*S.inv[k],`data-v=","'+$'+valA(k,S.inv[k]),`data-v=")
rep("S.din+=VENDE[D.v]*S.inv[D.v];","S.din+=vendA(D.v,S.inv[D.v]);")
rep("lojasT(dt);","lojasT(dt);comidaT(dt);")
rep("const ICA=[","const ICA=[[/Balcão da taverna/,'rum'],[/Moinho e padaria/,'pao'],[/Casa de panos/,'tecido'],")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,fatA,valA,vendA,armT,NOME,IC,VENDE,ROT_J,")
# ===== fazenda com empregados (28/12/2026) =====
rep("const TAPA=ART._tapa||{};",open(P+'fazenda.js').read()+"const TAPA=ART._tapa||{};")
rep("inv:{farinha:0,","inv:{carroca:0,farinha:0,")
rep("COMPRA={semente:3,marmita:12,","COMPRA={semente:3,marmita:15,") if "COMPRA={semente:3,marmita:12," in s else rep("COMPRA={semente:3,marmita:12}","COMPRA={semente:3,marmita:15}")
rep("senha:'Porta',","senha:'Porta',emp:'Fazenda',")
rep("if(painel==='obra')h+=painelO();","if(painel==='obra')h+=painelO();if(painel==='emp')h+=painelF_();")
rep("if(D.sn)return clicaS(D.sn);","if(D.sn)return clicaS(D.sn);if(D.ef)return clicaF(D.ef);")
rep("if(h>1)lojasFora(h);","if(h>1){lojasFora(h);for(let i=0;i<min(3,floor(h/24));i++)diaF()}")
rep("const ICA=[","const ICA=[[/empregados/,'pessoa'],")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,EMPR,diaF,guardaF,tiraF,temF_,clicaF,sedeF,posR,planta,colhe,CULT,")
# ===== equipamentos, segurar, marujos, viagem e combate no mar (28/12/2026) =====
rep("const TAPA=ART._tapa||{};",open(P+'bordo.js').read()+"const TAPA=ART._tapa||{};")
rep("danoN(d,t.tp,on)","danoN(d*escuN(),t.tp,on)")
rep("function bordada(){if(NAU.rc>0","function bordada(){if(segura_()){firme();return}if(NAU.rc>0")
rep("if(I.rc<0&&D<72&&abs(l)>.93){","if(avT_&&!(I.rc<0&&D<78&&abs(l)>.8))fimT();if(I.rc<0&&D<72&&abs(l)>.93&&preT(dt,c,Math.sign(l))){")
rep("if(D<c.oz*.55+C.oz*.55){","if(D<c.oz*.55+C.oz*.55+2)choca(c,D);if(D<c.oz*.55+C.oz*.55){")
rep("C.vm*(.5+aj))*f**1.15*ef;if(abs(da)>1.9)a*=.4;","C.vm*(.5+aj)*pressa())*f**1.15*ef*(eqA(A).reforco>0?.92:1);if(abs(da)>1.9)a*=.25;")
rep("cl(da*1.5,-1,1)*C.gi*(raso?1.24:1)","cl(da*1.5,-1,1)*C.gi*(abs(da)>1.9&&!C.remos?1.7:1.18-.3*cl(NAU.v/C.vm))*(raso?1.24:1)")
rep("${bt('ep:qua','certo','Qualificação','')}","${bt('ep:qua','certo','Qualificação','')}${bt('ep:eqp','martelo','Equipar','')}")
rep("  if(EP==='qua')h+=","  if(EP==='eqp')return h+painelEq();if(EP==='qua')h+=")
rep("  if(k==='rend'){acRend(v);return true}","  if(k==='rend'){acRend(v);return true}if(['eq','cs','ib','kit','via','trip','dtrip'].includes(k)&&acEq(k,v))return true;")
rep("  if(a)h+=`<div class=\"gr acn\">${a}</div>`;","  if(A.kit>0&&A.c<100)a+=bt('kit','kit','Conserto rápido','casco +20%',false,A.kit);if(a)h+=`<div class=\"gr acn\">${a}</div>`;h+=painelV_();")
rep("lojasT(dt);","lojasT(dt);bordoT(dt);lemeT(dt);")
rep("S.bordo||!S.chp&&!CHF.length?acoes()","S.bordo?acoesBd(acoes()):!S.chp&&!CHF.length?acoes()")
rep("a.setAttribute('aria-label','Disparar canhões');","a.setAttribute('aria-label',segura_()?'Segurar firme':'Disparar canhões');")
rep("if(LJT===0)h+=","if(LJT===0&&k==='tav')h+=painelT_();if(LJT===0)h+=")
rep("diaO();diaF()}","diaO();diaF();diaT()}")
rep("const ICA=[","const ICA=[[/barril de pólvora/,'barril'],[/luneta$/,'luneta'],[/Içar o barril/,'gancho'],[/peixe a bordo/,'fogo'],")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,rumo(a,m=1){const d=cl(wr(a-S.nav.r),-1.7,1.7);J.x=-sin(d)*m;J.y=cos(d)*m},solta(){J.x=J.y=0;CRZ=0},lemeS,alvoS,bordada_:()=>bordada(),get CRZ(){return CRZ},EQL,EQP,CONS,GTR,eqA,nEq,nTrp,vagT,diaT,recT,preT,fimT,firme,escuN,choca,largaB,BPV,barrisP,icaB,LGV,temV,custoV,viaja,TRV,TRS,MJF,PRV,pressa,acoesBd,olhaL,get sgT(){return sgT},get avT(){return avT_},set prs(v){prsT=v},")
# ===== ilha do submundo (28/12/2026) =====
rep("const TAPA=ART._tapa||{};",open(P+'ilha.js').read()+"const TAPA=ART._tapa||{};")
rep("inv:{carroca:0,","inv:{rumc:0,tiquira:0,po:0,flor:0,ouro:0,carroca:0,")
rep("if(SL&&o===S.eu){ficaS(o,r);return}","if(SL&&(o===S.eu||SL.aberta&&o.ilha)){ficaS(o,r);return}")
rep("acoesOb(ad);","acoesOb(ad);acoesIl(ad);")
rep("lojasT(dt);","lojasT(dt);ilhaT(dt);")
rep("if(E>168)limpaBN(n=>!n.treino);","if(E>168)limpaBN(n=>!n.treino&&!n.ilha);")
rep("function cai(de){if(TRO)return;","function cai(de){if(TRO)return;if(SL&&SL.aberta){caiI();return}")
rep("senha:'Porta',","senha:'Porta',ilha:'Ilha',barq:'Porto',somb:'Beco',")
rep("if(painel==='obra')h+=painelO();","if(painel==='obra')h+=painelO();if(painel==='ilha')h+=painelI();if(painel==='barq')h+=painelQ();if(painel==='somb')h+=painelX();")
rep("if(D.ob)return painel==='bau'?clicaB(D.ob):clicaO(D.ob);","if(D.ob){if(painel==='ilha'||painel==='barq'||painel==='somb'){const [a,b]=D.ob.split(':');if(!clicaIl(a,b)){desenha();salvar()}return}return painel==='bau'?clicaB(D.ob):clicaO(D.ob)}")
rep("const ICA=[","const ICA=[[/fundidor/,'ferro'],[/contrabando/,'rum'],[/Taberna do Casco/,'panela'],[/agiota/,'sujo'],[/Voltar para o|barqueiro|fora do mapa/,'leme'],[/Falar baixo/,'pessoa'],[/flor-da-noite/,'flor'],[/Revirar o corpo/,'lupa'],")
rep("nm:{value:new THREE.Matrix4()},nc:{value:new V3()}}","nm:{value:new THREE.Matrix4()},nc:{value:new V3()},il:{value:0},lp:{value:Array.from({length:9},()=>new THREE.Vector4(0,-99,0,1))}}")
rep("uniform mat4 nm;uniform vec3 nc;","uniform mat4 nm;uniform vec3 nc;uniform float il;uniform vec4 lp[9];")
rep("gl_FragColor=vec4(mix(lap,tin,p),1.);}","""if(il>.5){float a=0.;for(int i=0;i<9;i++)a=max(a,smoothstep(lp[i].w,lp[i].w*.2,distance(W,lp[i].xyz)));if(ceu)a=0.;float fr=ceu?1.:smoothstep(20.,58.,z);lap=mix(lap*vec3(.47,.48,.53),lap*vec3(1.03,.86,.47),a);lap=mix(lap,vec3(.40,.41,.46)*(1.+(g.a-.5)*.12),fr*.86);if(!ceu&&k.r>.92&&k.g>.55&&k.b<.62&&k.r-k.b>.38){lap=k;p=0.;}if(distance(W,eu)>1.5||W.y<eu.y-.84)p=0.;tin*=mix(vec3(.62,.63,.7),vec3(1.04,.92,.62),a);}
gl_FragColor=vec4(mix(lap,tin,p),1.);}""")
rep("u.nb.value=S.bordo?1:0;","u.il.value=SL&&SL.aberta?1:0;if(u.il.value)SL.lp.forEach((q,i)=>u.lp.value[i].set(...q));if(PO_T>0)PO_T-=dt;u.nb.value=S.bordo?1:0;")
rep("u.tu.value=CRI?-1:","u.tu.value=CRI||PO_T>0?-1:")
rep("u.nt.value=DEN||CRI?0:luz;","u.nt.value=DEN||CRI||SL&&SL.aberta?0:luz;")
rep("let gzT=0;function marcaGiz(){","let gzT=0,PO_T=0;function marcaGiz(){")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,ILA,ILEG,CIDC,GI,GUA,SOMB,FLO,ANDI,IX,IZ,IY,naAnd,vaiI,voltaI,saiI,caiI,apreende,revista,levaIl,acoesI_,clicaIl,set ILP(v){ILP=v},set ILT(v){ILT=v},LAMPI,")
# ===== duelo, navio tomado, forte e banco (28/12/2026) =====
rep("const TAPA=ART._tapa||{};",open(P+'duelo.js').read()+"const TAPA=ART._tapa||{};")
rep("senha:'Porta',","senha:'Porta',duelo:'Abordagem',")
rep("if(painel==='obra')h+=painelO();","if(painel==='obra')h+=painelO();if(painel==='duelo')h+=painelDu();")
rep("if(D.sn)return clicaS(D.sn);","if(D.sn)return clicaS(D.sn);if(D.du!=null)return tocaDu(+D.du);")
rep("lojasT(dt);","lojasT(dt);dueloT(dt);forteT(dt);")
rep("acoesIl(ad);","acoesIl(ad);acoesBc(ad);")
rep("if(painel!=='rend'&&!mareP())return;","if(painel!=='rend'&&!mareP())return;if(I.st==='rende')return;")
rep("${bt('rend:acordo','certo','Levar metade','ganha fama')}","${bt('rend:acordo','certo','Levar metade','ganha fama')}${I.duel?bt('toma','navio','Ficar com o navio',cabeF()?'vai para a doca':'frota cheia',!cabeF()):''}")
rep("'kit','via','trip','dtrip'].includes(k)&&acEq(k,v))return true;","'kit','via','trip','dtrip'].includes(k)&&acEq(k,v))return true;if(k==='toma'){tomaN();return true}if(k==='trab')mandaT(+v);")
rep("diaT()}","diaT();diaV()}")
rep("function acertoN(t,p){","function acertoN(t,p){if(balaF(t,p))return 2;if(t.de===2){if(!S.bordo)return 0}else ") if False else rep("function acertoN(t,p){const I=INI;if(t.de===0?!(I.st==='caca'):!S.bordo||I.st!=='caca')return 0;","function acertoN(t,p){if(balaF(t,p))return 2;const I=INI;if(t.de===0?!(I.st==='caca'):!S.bordo||I.st!=='caca'&&t.de!==2)return 0;")
rep("const L=S.fr.l.map((n,i)=>[n,i]).filter(([n])=>n.st!=='fundo');if(L.length)h+=sep('seguro'","{const T=S.fr.l.map((n,i)=>[n,i]).filter(([n,i])=>n.st==='doca'&&!CLS[n.k].remos&&i!==S.fr.at);if(T.length)h+=sep('moeda','Mandar trabalhar: 2 dias')+`<div class=\"gr\">${T.map(([n,i])=>bt('trab:'+i,'n_'+n.k,CLS[n.k].n,n.tb?'volta em '+max(1,n.tb-S.dia)+' dias':'$'+(20+CLS[n.k].gente*6),!!n.tb||S.din<20+CLS[n.k].gente*6,'',`<span class=\"nota\">${n.tb?'no mar':'rende perto de $'+PGVD(n)*2}</span>`)).join('')}</div>`}const L=S.fr.l.map((n,i)=>[n,i]).filter(([n])=>n.st!=='fundo');if(L.length)h+=sep('seguro'")
rep("if(k==='usa'){","if(k==='usa'&&S.fr.l[+v]?.tb)aviso('Ela está no mar, trabalhando.',3);else if(k==='usa'){")
rep("  if(k==='vende'){const i=+v,n=S.fr.l[i];","  if(k==='vende'&&S.fr.l[+v]?.tb)aviso('Ela está no mar, trabalhando.',3);else if(k==='vende'){const i=+v,n=S.fr.l[i];")
rep("if(INI.st!=='caca')return false;const x=INI.x-p.x","if(alvoF(p,dx,dz,tp))return true;if(INI.st!=='caca')return false;const x=INI.x-p.x")
rep("const ICA=[","const ICA=[[/^Abordar/,'golpe'],[/Arrombar o banco/,'gazua'],")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,get DU(){return DU},abreDu,tocaDu,podeAb,aborda,tomaN,mandaT,diaV,FOR,forteV,balaF,venceF,cabeF,acoesBc,")
# ===== gente low poly e movimentos gravados (29/12/2026) =====
_g=lambda n:open(P+'gente/'+n+'.js').read()
ROUPA_=_g('roupas').replace("require('./corpo.js')","null")+"\n"+_g('pecas').replace("require('./roupas.js')","null")+"\nconst LR=globalThis.LR;\nconst {CAT:CATR,CONJ:CONJR}=(()=>{"+_g('galeria/catalogo').replace('export ','')+"\nreturn{CAT,CONJ}})();\n"
rep("const LB=.285,LA=.268;","const LB=.285,LA=.268;\n"+open(P+'gente/corpo.js').read().replace("require('./corpo.js')","null")+"\nconst LP=globalThis.LP;\n"+ROUPA_+open(P+'avatar.js').read()+open(P+'veste.js').read())
i_=s.index("  const me=(ks,pai,x=1,y=1,z=x)=>{const m=new THREE.Mesh(gp(ks");j_=s.index("  o.bE.position.x=(f?.186:.222)*w;")
s=s[:i_]+"""  const me=(ks,pai,x=1,y=1,z=x)=>{ks=ks.filter(Boolean);if(!ks.length)return;const m=new THREE.Mesh(gp(ks,pal,p.ch,guarda),o.mat);m.scale.set(x,y,z);m.castShadow=m.receiveShadow=true;pai.add(m);o.ms.push(m);return m};
  me([p.ch<6&&CHAP[p.ch]],o.c,f?.965:1);me((ex.b||[]).filter(k=>k!=='lenco'),o.b,w*1.08);o.saia=null;fazAv(o);
"""+s[j_:]
rep("CHAP=['','ch1','ch2','ch3','ch4','ch5']","CHAP=['','ch1','ch2','ch3','ch4','ch5','ch6']")
rep("function passada(o,f,v,yl=0){","function passada(o,f,v,yl=0){o.mv=v;o.myl=yl;o.mm=0;o.mag=0;o.mmi=0;o.mmao=0;")
rep("function ajoelha(o,a){","function ajoelha(o,a){o.mag=a;")
rep("function monta(o,v,t){","function monta(o,v,t){o.mv=v;o.mm=1;o.mmao=1;")
rep("function empunha(o,W,k,pit,Y,q,co=0,rec=0,cd=0,bx=0){","function empunha(o,W,k,pit,Y,q,co=0,rec=0,cd=0,bx=0){o.mmi=q;")
rep("function pinta(dt){","function pinta(dt){const L=corpoT(dt,CRI?criaC:DEN?casa:scene);pinta0(dt);for(const a of L)soltaA(a)}\nfunction pinta0(dt){")
rep("veste(bonM,p,{},false);passada(bonM,0,0);","veste(bonM,p,{},false);passada(bonM,0,0);const av_=avJa(bonM);")
rep("R.clear();R.render(cenM,camM);","R.clear();R.render(cenM,camM);soltaA(av_);")
rep("const g=gp([CHAP[p.ch]],palF(p));g.computeBoundingBox()","const g=p.ch===6?chap6(p):gp([CHAP[p.ch]],palF(p));g.computeBoundingBox()")
rep("const rosto=foto((s,c)=>{s.add(corpo(EUF()).g);","const rosto=foto((s,c)=>{const o=corpo(EUF());avJa(o);AVS.delete(o);s.add(o.g);")
rep("const TAPA=ART._tapa||{};",open(P+'empunho.js').read()+open(P+'atos.js').read()+"carregaMov();\nconst TAPA=ART._tapa||{};")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,AVS,MOVI,gesto,corpoTeste(){const L=corpoT(.03,scene);depoisA(.03);for(const a of L)soltaA(a)},levaTiro,get movOk(){return movOk},")
rep("carregaMov();\nconst TAPA=",open(P+'mexe.js').read()+open(P+'vida.js').read()+"carregaMov();\nconst TAPA=")
# teclado e movimento
rep("if(k==='KeyE'||k==='Space')segura=true});","if(k==='Space'&&!e.repeat){botaoP();e.preventDefault()}if(k==='KeyE')segura=true});")
rep("if(e.code==='KeyE'||e.code==='Space')segura=false});","if(e.code==='KeyE')segura=false});")
rep("SBI?sentadoI():S.bordo?moveB(dt):","mexeP(dt)?0:SBI?sentadoI():CHAO_?0:S.bordo?moveB(dt):")
rep("function bate(o,r){","function bate(o,r){if(PU&&PU.k==='alto'&&o===S.eu)return;")
rep("cerca(o,r);empurraS(o,r);o.x=","if(!(PU&&o===S.eu&&PU.k==='pulo'&&PU.y>.45))cerca(o,r);empurraS(o,r);o.x=")
rep("lojasT(dt);dueloT","lojasT(dt);vidaT(dt);dueloT")
rep("DEN?acoesC():SL?acoesS():nadando?","DEN?acoesC():PU?acoesPU([]):SL?acoesMe(acoesS()):nadando?")
rep("acaoV(S.bordo?acoesBd(acoes()):!S.chp&&!CHF.length?acoes():acaoCh(acoes()).sort((a,b)=>a.d-b.d))","acoesV_(acoesPU(acaoV(S.bordo?acoesBd(acoes()):!S.chp&&!CHF.length?acoes():acaoCh(acoes()).sort((a,b)=>a.d-b.d))))")
rep("const n=nrm(a.t);S.viu[n]=(S.viu[n]||0)+1;a.f()}","const n=nrm(a.t);S.viu[n]=(S.viu[n]||0)+1;fezA(a);a.f()}")
rep("if(atual.fer&&atual.fer!=='balde'&&atual.fer!=='vara'&&floor(a0*atual.s*1.45)","if(!movOk&&atual.fer&&atual.fer!=='balde'&&atual.fer!=='vara'&&floor(a0*atual.s*1.45)")
rep("  gazT(dt);anima(dt);fantasma();","  alinha(dt);gazT(dt);anima(dt);if(!DEN)puloY();hudP();fantasma();")
rep("const L=corpoT(dt,CRI?criaC:DEN?casa:scene);pinta0(dt);","const L=corpoT(dt,CRI?criaC:DEN?casa:scene);if(!CRI)depoisA(dt);pinta0(dt);")
rep("if(d<r)A.push({d:d-r*.3+pr,t,s,f,pode,fer})};","if(d<r)A.push({d:d-r*.3+pr,t,s,f,pode,fer,x,z})};")
rep("s:(q?golpes('machado',r.h):r.h*1.6)*GOLPE,","x:m1.x,z:m1.z,R:m1.R||.4,s:(q?golpes('machado',r.h):r.h*1.6)*GOLPE,")
rep("else A.push({d:d1-.8,t:'Cortar '+r.n,","else A.push({d:d1-.8,t:'Cortar '+r.n,") if False else None
# dano, soco e faca
rep("function levaTiro(d,de){S.vida-=d;","function levaTiro(d,de){const pr_=protegeP();if(!pr_){som(900,.08,'sine',.05,1500);return}if(pr_<1){d*=pr_;clique(1700);som(1900,.16,'triangle',.09,800)}else if(!MI.on&&vel<.6&&!PU)gesto(d>16?'hit-knockback':'hit-chest',1.2,0,1,{k:14});S.vida-=d;")
rep("function cai(de){if(TRO)return;","function cai(de){if(TRO||PU&&PU.k==='cai')return;tomba(()=>cai0(de))}\nfunction cai0(de){if(TRO)return;")
rep("function golpe(){const A=Arm();if(MI.gs>0||MI.cd>0)return;","function golpe(){const A=Arm();if(MI.gs>0||MI.cd>0||PU)return;if(S.arm.sel==='faca'&&!S.mont&&jogaFaca())return;")
rep("function fere(n,d,dir){if(n.morto)return;","function fere(n,d,dir){if(n.morto)return;if(movOk&&!n.fixo)n.gs={id:d>44?'hit-knockback':'hit-chest',t:0,v:1.15,f:(MOVI[d>44?'hit-knockback':'hit-chest'].d)*.95,hit:1};")
rep("for(const w in AW)AW[w].visible=MI.on&&w===k;","for(const w in AW)AW[w].visible=MI.on&&w===k&&!(FAV&&k==='faca'&&FAV.t>.34);")
# quem cai fica no chão pelo próprio movimento, sem girar o corpo inteiro
rep("n.g.rotation.set(-e*PI/2*.97,n.r,0,'YXZ');n.g.position.set(n.x,py+e*.14-max(0,n.morto-9)*.25,n.z);","n.g.rotation.set(movOk?0:-e*PI/2*.97,n.r,0,'YXZ');n.g.position.set(n.x,py+(movOk?0:e*.14)-max(0,n.morto-9)*.25,n.z);")
rep("n.w.position.lerp(iA.set(-.62,1.25,-.02),k*.2);iS.setFromAxisAngle(iB.set(1,0,0),-PI/2);","n.w.position.lerp(movOk?iA.set(-.7,.05,.3):iA.set(-.62,1.25,-.02),k*.2);if(movOk)iS.setFromEuler(new THREE.Euler(0,.7,PI/2));else iS.setFromAxisAngle(iB.set(1,0,0),-PI/2);")
# nado: corpo dentro da água
rep("g.rotation.set(a*q,r,0,'YXZ')}","g.rotation.set(a*q,r,0,'YXZ');if(movOk){const f=cl((a-.2)/1.16);g.rotation.set(0,r,0);g.position.set(x,lerp(y0,s-lerp(1.34,.98,f)*e,q),z)}}")
# igreja e pobres
rep("const e=o.pobre?-.86:-.4,t=performance.now()/1000+o.p;","const e=movOk?0:o.pobre?-.86:-.4,t=performance.now()/1000+o.p;o.ato=o.pobre?{id:'sit-ground-idle'}:{id:emCulto(h)&&sin(t*.35)>.2?'sitting-idle':'sitting-idle',dz:.27};")
rep("  else{if(o.saia)o.saia.visible=true;if(o.foge){o.p+=0}","  else{o.ato=o.padre&&j==='pulpito'&&parado&&emCulto(h)?{id:'idle-talking',v:1.1}:o.freira&&j==='sopa'&&parado?{id:'pickup-table',v:.7}:null;if(o.saia)o.saia.visible=true;if(o.foge){o.p+=0}")
rep("eu.position.set(SBI.p[0],yIG+.02-.4*eu.scale.y,SBI.p[1])","eu.position.set(SBI.p[0],yIG+.02-(movOk?0:.4)*eu.scale.y,SBI.p[1])")
# quem trabalha nas lojas, marujos e fogueira
rep("if(tr){const b=sin(t*7);","o.ato=tr?{id:o.k==='carp'?'hammering':o.k==='mina'?'mining':'pickup-table',v:o.k==='carp'||o.k==='mina'?1:.55}:(ljS()[o.k]||{ok:1}).ok?null:{id:'idle-foldarms'};poeNaMao(o,tr?o.k==='carp'?'martelo':o.k==='mina'?'picareta':'':'');if(tr){const b=sin(t*7);")
rep("o.g.b=o.b;scene.add(o.g);return o.g}","o.g.b=o.b;o.g.o=o;o.sent=1;o.ato={id:i?'sit-ground-idle':'guitar-playing'};if(!i){const m=mod('violao',o.b);m.scale.setScalar(.82);m.position.set(-.05,.1,.2);m.rotation.set(0,0,1.15)}scene.add(o.g);return o.g}")
rep("g.position.set(x,alt(x,z)-.4,z);g.rotation.y=a+PI;","g.position.set(x,alt(x,z),z);g.rotation.y=a+PI;")
# regador molha os canteiros vizinhos; coisas da loja
rep("A('Regar',.6,()=>{r.w=1;","A('Regar',S.fer.regador?1.1:.8,()=>{r.w=1;if(S.fer.regador)S.roca.forEach((q,j)=>{const O=ROC[j];if(O&&q.s===2&&hypot(O.x-o.x,O.z-o.z)<4.2)q.w=1});")
rep("it==='martelo'?!!S.fer.martelo:false;","it==='martelo'||it==='regador'||it==='lampiao'?!!S.fer[it]:false;")
rep("else if(it==='ferradura'||it==='martelo')S.fer[it]=1;","else if(['ferradura','martelo','regador','lampiao'].includes(it))S.fer[it]=1;")
rep("vara:'Vara de pesca'}[it]||NOME[it])","vara:'Vara de pesca',regador:'Regador',lampiao:'Lampião'}[it]||NOME[it])")
rep("{S.fer[k]=1}S.fer.ferradura=1;","{S.fer[k]=1}S.fer.ferradura=S.fer.regador=S.fer.lampiao=1;")
rep("if(D.u==='leite')S.sede=min(100,S.sede+30);SOM.ok()}","if(D.u==='leite')S.sede=min(100,S.sede+30);if(D.u==='rum'){S.sede=min(100,S.sede+12);S.beb=min(90,(S.beb||0)+35)}COM_=1;SOM.ok()}")
rep("if(I.f)recebeF(it);else S.inv[it]+=n;SOM.ok()}\nfunction vendeJ","if(I.f)recebeF(it);else S.inv[it]+=n;ljB=1;SOM.ok()}\nfunction vendeJ")
# subir a bordo e no cais: sobe a beirada de verdade
rep("function embarca(){const [a]=nvL(S.eu.x,S.eu.z);guarda();","function embarca(){const [a,b_]=nvL(S.eu.x,S.eu.z);if(movOk&&!window.__para&&!PU&&!C.remos){const zz=cl(b_,C.pp+1.5,C.pr-2.5),s=a<0?-1:1,[x,z]=nvM(s*(larg(C,zz,.1)+.5),zz),n=nadando;if(n)[S.eu.x,S.eu.z]=[x,z];sobeEm(n?x:S.eu.x,n?z:S.eu.z,S.nav.r-s*PI/2,(n?supA(x,z)+.2:eu.position.y+.95),embarca1,.62);return}embarca1()}\nfunction embarca1(){const [a]=nvL(S.eu.x,S.eu.z);guarda();")
rep("f:()=>{ndY=eu.position.y;esguicho(S.eu.x,S.eu.z,6,.6);","f:()=>{esguicho(S.eu.x,S.eu.z,6,.6);if(movOk&&!window.__para){const dx=b[0]-S.eu.x,dz=b[1]-S.eu.z,d=hypot(dx,dz)||1,yc=chao(b[0],b[1]),x=b[0]-dx/d*.95,z=b[1]-dz/d*.95,r=atan2(dx,dz);nadando=false;document.body.classList.remove('nada');sobeEm(x,z,r,yc,()=>{S.eu.x=b[0]+dx/d*.35;S.eu.z=b[1]+dz/d*.35;ndQ=0;SOM.madeira()},.8);return}ndY=eu.position.y;")
rep("'Içar o barril',.4,","'Içar o barril',1.6,")
rep("const bo=W.localToWorld","const bo=W.localToWorld") if False else rep("bo=W.localToWorld(new V3(0,.07,A.cano));cam","bo=W.localToWorld(new V3(0,.07,A.cano));if(EU.av&&EU.av.of)bo.y+=EU.av.of[1];cam")
rep("rosto:[1.66,.62],cabelo:[1.65,.78]","rosto:[1.52,.62],cabelo:[1.5,.8]");rep("chapeu:[1.70,.92]","chapeu:[1.55,.95]");rep("rosto:[1.645,.86,.3],cabelo:[1.66,1.35,.6],chapeu:[1.72,1.75,.5],cima:[1.2,","rosto:[1.5,.9,.3],cabelo:[1.5,1.4,.6],chapeu:[1.57,1.75,.5],cima:[1.1,")
rep("[g('Chapéu','ch',[0,1,2,3,4,5],'chapeu')","[g('Chapéu','ch',[0,6,1,2,3,4,5],'chapeu')")
rep("ch:e([0,1,1,2,3,4,5]),","ch:e([0,6,6,1,2,3,4,5]),")
rep("const ICA=[","const ICA=[[/náufrago/,'gancho'],[/mastro|escada/,'pular'],[/corda$/,'corda'],[/soco/,'golpe'],[/na mesa$/,'mesa'],[/Rachar|para rachar/,'machado'],[/^Dançar/,'musica'],[/perto do fogo/,'fogo'],")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,get PU(){return PU},set PU(v){PU=v},botaoP,ESC,CORDAS,acoesPU,acoesV_,sobeE,desceE,pegaCorda,soco,jogaFaca,get FAV(){return FAV},get NFG(){return NFG},nfgT,salvaN,MUS,DORM,CEPO,MESAL,lampOn,get ferV(){return ferV},IXA,quemA,get GES(){return GES},set CHAO_(v){CHAO_=v},get CHAO_(){return CHAO_},mao,varaE,CXM,ANL,embarca,TOR,")
rep("if(S.bordo||S.mont||DEN)nadando=false;","if(S.bordo||S.mont||DEN||PU)nadando=false;")
rep("body.semcanhao.bordo #arma{display:none!important}","#meta{display:none!important}#hora{font:400 21px/1 GizB,serif;min-width:52px;text-align:center;margin-right:8px}#pulo{right:calc(18px + var(--sr,0px));bottom:222px;width:54px;height:54px;pointer-events:auto;touch-action:none}#pulo[hidden]{display:none}#pulo kbd{display:none}body.armado #pulo{bottom:190px;right:26px;width:60px;height:60px}body.cria #pulo,body.obra #pulo,body.luneta #pulo{display:none}body.semcanhao.bordo #arma{display:none!important}")
# ===== tranca de dois dedos e baús trancados (29/12/2026) =====
rep("'Revirar o baú dos bandidos',2,()=>{S.bbau=S.band;","'Baú trancado',.5,()=>bauT('band',()=>{S.bbau=S.band;")
rep("setTimeout(()=>ganha('s_abobora',2),1400);salvar()})}","setTimeout(()=>ganha('s_abobora',2),1400);salvar()},1.25))}")
rep("if(e.target===$('pn')||b&&b.dataset.f!=null)","if(e.target===$('pn')&&painel!=='gaz'||b&&b.dataset.f!=null)")
rep("gaz:'Cofre',","gaz:'Tranca',")
rep("const ICA=[","const ICA=[[/Baú trancado/,'tranca1'],")
rep("function kitT(){","function kitT(){if(S.tz)S.tz.d=-1;for(const k in S.cs||{})S.cs[k].td=-1;")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,apertaZ,giraZ,podeZ,cadZ,cabeZ,hasteZ,giraN,pontaZ,bauT,BAU,CB,")
# ===== hora na tela; sem quadro de tarefa, sem seta e sem marca no mundo (29/12/2026, regra do dono: mundo aberto) =====
i_=s.index("let alvo=null;function verMeta(){");j_=s.index("\n",s.index("metaT-=.15;",i_))
s=s[:i_]+"let alvo=null;function verMeta(){let n=0;while(META[S.meta]&&META[S.meta][1]()&&n++<40)S.meta++;$('meta').hidden=true;alvo=null}"+s[j_:]
rep("marca.visible=!DEN&&!MI.on&&!!alvo&&rodando&&!constr&&$('pista').hidden;","marca.visible=false;")
rep("marc={x,z,i:'muda',n:'Cova '+(+D.ro+1)};fecha();return}","CAM.yaw=atan2(x-S.eu.x,z-S.eu.z);CAM.tq=performance.now();fecha();return}")
rep('<div id="rel"><i></i></div>','<div id="rel"><i></i></div><b id="hora"></b>')
rep("$('rel').firstChild.style.transform=","{const m=floor(S.h*12)*5,t=String(floor(m/60)%24).padStart(2,'0')+':'+String(m%60).padStart(2,'0');if($('hora').textContent!==t)$('hora').textContent=t}$('rel').firstChild.style.transform=")
rep("${tlV()}${tlF()}${tlP()}</div>`","${S.ent?tl(S.ent.it,'Levar para: '+LJ[S.ent.pa].n,S.ent.n,''):''}${tlV()}${tlF()}${tlP()}</div>`")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,marca,olheiro,hud,")
rep("body.semcanhao.bordo #arma{display:none!important}","body.semcanhao.bordo #arma,body.nada #arma,body.nada #bconstr{display:none!important}")
# ===== relação do dono de 29/12/2026: fogo com inventário, validade, escadas, subir nas coisas, luta, luneta, painel do mar =====
rep("carregaMov();\nconst TAPA=",open(P+'cozinha.js').read()+open(P+'sobe.js').read()+open(P+'painelmar.js').read()+open(P+'roteiro.js').read()+"carregaMov();\nconst TAPA=")
rep("inv:{rumc:0,","inv:{p_assado:0,c_assada:0,m_assada:0,milho_a:0,aguar:0,aguaf:0,podre:0,rumc:0,")
rep("climaH(h);gastaFg(h);","climaH(h);cozinhaH(h);gastaFg(h);")
rep("function quadro(dt){if(CRI){criaQ(dt);return}","function quadro(dt){if(CRI){criaQ(dt);return}vivoP(dt);")
rep("vidaT(dt);dueloT","vidaT(dt);queimaT(dt);painelmT(dt);dueloT")
rep("else camera(dt);ven.t.value","else if(LNT.on)cameraN(dt);else camera(dt);ven.t.value")
rep("const gira=(dx,dy)=>{if(MI.on)","const gira=(dx,dy)=>{if(LNT.on)return giraN_(dx,dy);if(MI.on)")
rep("$('zum').onclick=()=>{MI.z=","$('zum').onclick=()=>{MI.z=")
rep("function bate(o,r){if(PU&&PU.k==='alto'&&o===S.eu)return;","function bate(o,r){if(PU&&o===S.eu&&(PU.k==='alto'||PU.k==='cima'||PU.k==='salta'))return;")
rep("if(MI.gs>0||MI.cd>0||PU)return;","if(MI.gs>0||MI.cd>0||PU&&PU.k!=='cima')return;")
rep("v=4*f*(iy<-.3?.75:1)","v=4*f*(MI.gs>0&&Arm().br?.6:1)*(iy<-.3?.75:1)")
# nadar cansa; quem passou mal anda devagar
rep("2.7*f*(S.ene<=6?.6:1):5.4*f*fr*","2.7*f*(S.ene<=4?.3:S.ene<=20?.65:1):5.4*f*fr*(S.doe>0?.72:1)*")
# água do rio
rep("A.push({d:1,t:m?'Dar água ao cavalo e beber':'Beber água',s:1,f:()=>{S.sede=100;S.vig=100;SOM.ok()},pode:S.sede<92||m&&S.vig<92}),m||","acoesAg(A,m),m||")
# subir a bordo nadando: pela escada do costado
rep("function embarca(){","function embarca(){if(nadando&&anim_())return sobeN();")
# mandar fazer na bancada
rep("REC[painel].map((r,i)=>{const ja=r.ja&&r.ja();","REC[painel].map((r,i)=>{const fz=naB(painel,i)&&!!r.ja,ja=r.ja&&r.ja()||fz;")
rep("${ja||!tem(r.c)?'disabled':''}>${ic(RI[r.n])}<span>${r.n}</span>${ja?`<span class=\"pr\">pronto</span>`","${ja||!tem(r.c)||filaB(painel).length>=VAGB?'disabled':''}>${ic(RI[r.n])}<span>${r.n}</span>${ja?`<span class=\"pr\">${fz?'fazendo':'pronto'}</span>`")
rep("if(REC[painel])h+=`<div class=\"gr rc\">","if(REC[painel])h+=painelFi(painel)+`<div class=\"gr rc\">")
rep("if(!tem(r.c))return;gasta(r.c);r.f();S.fez['f_'+r.n]=1;verObras();[0,130,260].forEach(t=>setTimeout(SOM.bate,t));aviso(r.n+': pronto')}","if(!tem(r.c)||filaB(painel).length>=VAGB||r.ja&&(r.ja()||naB(painel,+D.r)))return;gasta(r.c);poeB_(painel,+D.r)}")
rep("else if(a==='r')repara(b);else if(a==='g'){","else if(a==='q'){const [p,n]=b.split(':');pegaB_(p,+n)}else if(a==='r')repara(b);else if(a==='g'){")
rep("const [a,b]=k.split('_');if(a==='f')","const a=k.split('_')[0],b=k.slice(a.length+1);if(a==='f')")
# alforje: nome da comida e quanto ela dura; comida estragada
rep("CO[k]?tl(k,k==='leite'?'Beber':'Comer',n,'',`data-u=\"${k}\"`)","CO[k]?tl(k,NOME[k],n,k==='podre'?'jogar fora':txV(k)||(k==='aguaf'?'beber':'comer'),`data-u=\"${k}\"`)")
rep("  if(D.u&&S.inv[D.u]>0){S.inv[D.u]--;","  if(D.u==='podre'&&S.inv.podre>0&&PDR!==1){PDR=1;aviso('Toque de novo para jogar fora. Comer isso faz mal.',3);setTimeout(()=>PDR=0,2600)}else if(D.u==='podre'&&PDR===1){PDR=0;S.inv.podre=0;SOM.toque()}else if(D.u&&S.inv[D.u]>0){comeu(D.u);S.inv[D.u]--;")
rep("let nadando=false,","let nadando=false,") if False else None
rep("const VALH={","let PDR=0;const VALH={")
# painel do barco com duas abas
rep("painel==='alf'?abasA():","painel==='alf'?abasA():painel==='barco'&&nauA()?abasN():")
rep("VC=-1;BAUM=0;ABA=0;","VC=-1;BAUM=0;ABA=0;XF.a=0;XF.s=null;XF.l='p';")
# marca de tiro
rep("let q=raioT(o,d,QF.alc,min0);","let q=raioT(o,d,QF.alc,min0);const d9=d.clone();")
rep("}else{const ag=h.ch&&q.y<AG+.1;for(let j=0;j<(A.ch>1?1:4);j++)","}else{const ag=h.ch&&q.y<AG+.1;marcaT(o,d9,q.t+7,min0,A.ch>1?.62:k==='carabina'?1.15:.95);for(let j=0;j<(A.ch>1?1:4);j++)")
rep("else{const ag=q.y<AG+.1;for(let j=0;j<8;j++)pof(q.x,q.y+.05","else{const ag=q.y<AG+.1;marcaT(BP.p,dir,9,0,1.5);for(let j=0;j<8;j++)pof(q.x,q.y+.05")
rep("$('tiro').querySelector('span').innerHTML=ic(A.br?'golpe':","$('tiro').querySelector('span').innerHTML=ic(A.punho?'punho':A.br?'golpe':")
rep("}for(const k in ARMA){const g=new THREE.Group(),m=mod(k,g);","}THUMB.w_punho='data:image/svg+xml,'+encodeURIComponent(`<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 512 512\"><path fill=\"#23305e\" d=\"${IC.punho}\"/></svg>`);for(const k in ARMA){if(ARMA[k].punho)continue;const g=new THREE.Group(),m=mod(k,g);")
# fogueiras: sem barreira em volta, para dar para pisar
rep("fixaSolidos();\n","fixaSolidos();\nfor(const [x,z] of [L.fogo,[CB.x,CB.z]])for(const o of OBS)if(hypot(o.x-x,o.z-z)<.4&&o.r<1.2)o.r=0;\n")
rep("const ICA=[","const ICA=[[/Encher a panela|água do rio/,'sede'],[/escada/,'pular'],[/Usar a fogueira/,'fogo'],")
rep("#pulo{right:calc(18px + var(--sr,0px));bottom:222px;width:54px;height:54px;","#pulo{right:calc(187px + var(--sr,0px));bottom:12px;width:54px;height:54px;")
rep("body.armado #pulo{bottom:190px;right:26px;width:60px;height:60px}","body.armado #pulo{right:182px;bottom:20px;width:60px;height:60px}")
rep("function kitT(){","function kitT(){S.doe=0;S.vl={};for(const p in S.fila||{})for(const q of S.fila[p])q.h=0;")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,eu,COZ,noFg,poeFg,pegaFg,filaB,pegaB_,cozinhaH,acertaV,restaV,levaV,adoece,comeu,queimaT,quT_:()=>quT,ESCC,escCais,sobeC,desceC,sobeN,tentaSubir,topoEm,altT,LNT,abreN,fechaN,alvosN,marcaT,MTM,avT2,avH,avB,muB,abreMu,XF,TMOL,CLV,gzU,rosa,ROSA,VTO,mareV,aguaU,GZNo:()=>GZN,prontas(){for(const p in S.fila||{}){for(const q of S.fila[p])q.h=0;while(S.fila[p].length)pegaB_(p,0)}},assa(){for(const o of ['fogao','rancho',...fgs()]){for(const q of noFg(o))q.h=0;while(noFg(o).length)pegaFg(o,0)}},")
rep("polygonOffsetFactor:-2,polygonOffsetUnits:-4}));m.receiveShadow=true;scene.add(m)}","polygonOffsetFactor:-2,polygonOffsetUnits:-4}));m.material.chao=1;m.receiveShadow=true;scene.add(m)}")
rep("if(m===MATC)D.GIZC='';","if(m===MATC||m.chao)D.GIZC='';")
rep("painelmT(dt);","painelmT(dt);roteiroT(dt);")
rep("${tl('martelo','Material de teste','','','data-t')}","${tlRT()}${tl('martelo','Material de teste','','','data-t')}")
rep("if(D.lj)return clicaJ(D.lj);","if(D.rot){if(!clicaRot(D.rot))desenha();return}if(D.lj)return clicaJ(D.lj);")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,ROTP,ROT,cxRT,clicaRT,textoRT,passoRT,set RTI(v){RTI=v;RTM='';RTB=fotoRT();desenhaRT()},get RTI(){return RTI},get RTM(){return RTM},")
# ===== "Encher o alforje": completa também o martelo, o dinheiro para qualquer embarcação e o navio em que se está (29/12/2026) =====
rep("S.fer.ferradura=S.fer.regador=S.fer.lampiao=1;","S.fer.ferradura=S.fer.regador=S.fer.lampiao=S.fer.martelo=1;")
rep("S.din=max(S.din,5000);","S.din=max(S.din,30000);{const A=nauA();if(A){A.c=A.v=100;A.a=0;A.fu=[];A.fv=[];A.m=A.m.map(()=>100);if(A.n>0){A.bp=max(A.bp||0,60);A.bi=max(A.bi||0,30)}}}")
rep("'Tudo no alforje: ferramentas, armas, comida, mapa e 20 gazuas.'","'Alforje cheio: ferramentas, armas, comida, mapa, gazuas e dinheiro para qualquer barco.'")
rep("${tl('martelo','Material de teste','','','data-t')}","${tl('martelo','Encher o alforje','','teste','data-t')}")
# ===== jogar junto: primeira versão, só no endereço do Vercel e nos testes (29/12/2026) =====
rep("carregaMov();\nconst TAPA=",open(P+'junto.js').read()+"carregaMov();\nconst TAPA=")
rep("roteiroT(dt);","roteiroT(dt);comecaJJ();juntoT(dt);")
rep("const d=movOk?quemA(o,a,a.dt,D):null;","const d=movOk?quemA(o,a,a.dt,D):null;if(o===EU)JJ.d=d;")
rep(" if(o.morto)return{id:'death-a'"," if(o.rem)return remA(o,a,dt);\n if(o.morto)return{id:'death-a'")
rep("for(const o of AVS)if(o!==EU&&o.g.visible&&o.g.parent&&","for(const o of AVS)if(o!==EU&&!o.rem&&o.g.visible&&o.g.parent&&")
rep("for(const a of L)soltaA(a)}\nfunction pinta0","for(const a of L)soltaA(a);nomesJ()}\nfunction pinta0")
rep("${tl('martelo','Encher o alforje','','teste','data-t')}","${tlJJ()}${tl('martelo','Encher o alforje','','teste','data-t')}")
rep("if(D.rot){if(!clicaRot(D.rot))desenha();return}","if(D.jj)return abreJJ();if(D.rot){if(!clicaRot(D.rot))desenha();return}")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,JJ,JPS,entraJJ,saiJJ,abreJJ,cxJJ,vaiJP,JJON,JJB,")
# ===== jogar junto: amigo, voz de perto e luta entre jogadores (29/12/2026) =====
rep("  if(gente_)for(const n of BN){if(n.morto)continue;const y=altB(n);","  if(gente_)for(const n of alvJ()){if(n.morto)continue;const y=altB(n);")
rep("for(const n of BN)if(!n.morto)ver(n,altB(n)+1.1)","for(const n of alvJ())if(!n.morto)ver(n,altB(n)+1.1)")
rep("[...BN.filter(n=>!n.morto),","[...alvJ().filter(n=>!n.morto),")
rep("m=1.75;for(const n of BN)if(!n.morto&&!n.fixo)","m=1.75;for(const n of alvJ())if(!n.morto&&!n.fixo&&!n.rem)")
rep("function fere(n,d,dir){if(n.morto)return;","function fere(n,d,dir){if(n.rem){feriJ(n.rem,d);return}if(n.morto)return;")
rep("    risco(bico,q.x,q.y,q.z);const h=q.h;","    risco(bico,q.x,q.y,q.z);if(i===0)tiroJ(k,bico,q);const h=q.h;")
rep("  BP={p:o.clone(),v:d1","  tiroJ('precisao',eu.localToWorld(new V3(-.15,1.45,.9)),q||o.clone().addScaledVector(d1,200));BP={p:o.clone(),v:d1")
rep("if(q&&q.h.n&&q.D>40)","if(q&&q.h.n&&!q.h.n.rem&&q.D>40)")
rep("breu(()=>{if(tr){limpaBN","breu(()=>{if(de.jog)caiJ(de);else if(tr){limpaBN")
rep("TI.push({m,tp,de,","if(de===0&&JPS.size)tiroJ(tp,p,{x:dx,y:w.vy??(tp==='p'?5.6:5.2)-max(0,p.y-AG-3)*.5,z:dz});TI.push({m,tp,de,")
rep("for(const b of BRL)if(b.m.visible&&hypot(b.x-p.x,b.z-p.z)<2.7","for(const b of BRL)if(t.de!==2&&b.m.visible&&hypot(b.x-p.x,b.z-p.z)<2.7")
rep("if(!f)f=acertoN(t,p);","if(!f&&t.de!==2)f=acertaNJ(t,p)||acertoN(t,p);")
rep("function alvoC(p,dx,dz,tp){","function alvoC(p,dx,dz,tp){if(alvoNJ(p,dx,dz,tp))return true;")
rep("if(INI.st==='caca')T=INI;else if(!forteV()","if(INI.st==='caca')T=INI;else if(T=alvoLJ(A&&A.mu));else if(!forteV()")
rep("    acoesF(ad)}","    acoesF(ad);acoesAm(ad)}")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,VOZ,ligaVz,AMJ,amigoJ,pedeAm,respAm,cxAM,alvJ,bVz,fereJ:(d)=>{const p=[...JPS.values()][0];feriJ(p,d)},atiraJ:atira,sacarJ:sacar,bordadaJ:bordada,get acJ(){return AC},")
# ===== computador e necessidades mais lentas (29/12/2026) =====
rep("carregaMov();\nconst TAPA=",open(P+'pc.js').read()+"carregaMov();\nconst TAPA=")
rep("juntoT(dt);","juntoT(dt);pcT();")
rep("vou=null;document.exitPointerLock&&document.exitPointerLock();","vou=null;soltaP();")
rep("function fecha(){painel=null;$('pn').hidden=true;segura=false;salvar()}","function fecha(){painel=null;$('pn').hidden=true;segura=false;salvar();voltaP()}")
rep("SOM.toque();if(document.pointerLockElement)document.exitPointerLock()}","SOM.toque();soltaP()}")
rep("roda.hidden=true;document.body.classList.remove('roda')}","roda.hidden=true;document.body.classList.remove('roda');voltaP()}")
rep("else sacar()}else if(MI.on&&e.button===0","else if(!S.bordo)sacar()}else if(MI.on&&e.button===0")
rep("S.fome=max(0,S.fome-h*(dorme?1.8:3.4));S.sede=max(0,S.sede-h*(dorme?2.2:4.8));","S.fome=max(0,S.fome-h*(dorme?1.4:1.9));S.sede=max(0,S.sede-h*(dorme?1.7:2.6));")
rep("max(0,S.ene-h*1.1);","max(0,S.ene-h*.6);")
rep("S.ene=max(0,S.ene-dt*(.7+1.5*v_*v_));","S.ene=max(0,S.ene-dt*(.4+.85*v_*v_));")
rep("S.ene=max(5,S.ene-2)","S.ene=max(5,S.ene-1.1)",3)
rep("S.ene=max(4,S.ene-4)","S.ene=max(4,S.ene-2.4)")
rep("S.ene=max(4,S.ene-2)","S.ene=max(4,S.ene-1.1)",2)
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,cxPC,ajudaP,passa_:passa,")
# ===== mesmo mundo: relógio, tempo, navio com tripulação e inimigo de todos (29/12/2026) =====
rep("carregaMov();\nconst TAPA=",open(P+'mesmo.js').read()+"carregaMov();\nconst TAPA=")
rep("function nauA(){return ","var CAJ=null,JIN=null,DDJ=0;function nauA(){return CAJ?CAJ.A:")
rep("const horaM=()=>S.dia*24+S.h","const horaM=()=>(S.dia+DDJ)*24+S.h")
rep("estacao=(d=S.dia)=>","estacao=(d=S.dia+DDJ)=>")
rep("if((S.cli.h-=h)<=0)sorteiaC()","if((S.cli.h-=h)<=0){if(segueJ())S.cli.h=.05;else sorteiaC()}")
rep("CLV.rt=6+random()*13;raioC()}","CLV.rt=6+random()*13;if(!segueJ())raioC()}")
rep("L=[],liga=(p,q,w)=>","L=[];if(X==null)mandaW([x,z]);const liga=(p,q,w)=>")
rep("if(rodando&&!painel){passa(dt*.04);","if(rodando&&painel&&JPS.size)passa(dt*.04);if(rodando&&!painel){passa(dt*.04);")
rep("localStorage.setItem(KEY,JSON.stringify(S))","localStorage.setItem(KEY,JSON.stringify(CAJ?salvaCJ():S))")
rep("gunH=''}if(!A)return;let f=0,da=0;","gunH=''}if(!A)return;if(CAJ)NAU.v=NAU.w=NAU.lat=0;let f=0,da=0;")
rep("  const T=aguaU.t.value,F=NAU.F||={};if(ultK!==","  if(CAJ)guiaCJ();const T=aguaU.t.value,F=NAU.F||={};if(ultK!==")
rep("function danoN(p,tp,on){","function danoN(p,tp,on){if(CAJ)return;")
rep("function avariaN(dt,A,f){if(!S.bordo){return}","function avariaN(dt,A,f){if(!S.bordo){return}if(CAJ){NAU.rc=max(0,NAU.rc-dt);if((hudT_-=dt)<0){hudT_=.2;hudN()}return}")
rep("function timaoOn(){","function timaoOn(){if(CAJ)return;LAR='ja';")
rep("abre('barco')","abreBJ()",2)
rep("function fecha(){painel=null;","function abreBJ(){if(CAJ)aviso('Isso é com '+CAJ.p.nome+', que é o capitão.',3);else abre('barco')}\nfunction fecha(){painel=null;")
rep("acoesV_(acoesPU(acaoV(S.bordo?acoesBd(acoes()):!S.chp&&!CHF.length?acoes():acaoCh(acoes()).sort((a,b)=>a.d-b.d))))","tripJ(acoesV_(acoesPU(acaoV(S.bordo?acoesBd(acoes()):!S.chp&&!CHF.length?acoes():acaoCh(acoes()).sort((a,b)=>a.d-b.d)))))")
rep("nadando?acoesN().concat(ptN())","nadando?acoesN().concat(ptN(),nadoNJ())")
rep("acoesF(ad);acoesAm(ad)}","acoesF(ad);acoesAm(ad);acoesNJ(ad)}")
rep("const I=INI;setaI();","if(espelhaI(dt))return;const I=INI;setaI();")
rep("function danoB(t,N,onde,i,X,Y,Z,base){","function danoB(t,N,onde,i,X,Y,Z,base){if(t.de===0&&JIN){for(let k=0;k<6;k++)pof(X,Y,Z,(random()-.5)*6,1+random()*4,(random()-.5)*6,1,.1+random()*.1,0x9a6234);danoIJ(t,onde,i,X,Y,Z,base);return}")
rep("if(INI.st!=='caca'||!S.bordo)return false;const c=CLE","if(INI.st!=='caca'||!S.bordo||JIN||CAJ)return false;const c=CLE")
rep("function choca(c,D){if(baT>0||INI.st!=='caca')return;","function choca(c,D){if(baT>0||INI.st!=='caca'||JIN||CAJ)return;")
rep("const podeRender=()=>INI.st==='caca'&&","const podeRender=()=>INI.st==='caca'&&!JIN&&!CAJ&&")
rep("D=S.bordo?hypot(N.x-F.x,N.z-F.z):999","D=S.bordo&&!CAJ?hypot(N.x-F.x,N.z-F.z):999")
rep("if(de===0&&JPS.size)tiroJ(","if((de===0||de===1&&!JIN)&&JPS.size)tiroJ(")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,get CAJ(){return CAJ},get JIN(){return JIN},get DDJ(){return DDJ},chefeJ,sobeCJ,saiCJ,meuN,poeC_:poeC,horaM_:horaM,estacao_:estacao,criaI_:criaI,desceJ:desce,timaoOn,someI,salvar_:salvar,")
# ===== páreo com vagas (29/12/2026) =====
rep("carregaMov();\nconst TAPA=",open(P+'pareo.js').read()+"carregaMov();\nconst TAPA=")
rep("joqueiT(dt);empurraJ();","pareoT(dt);joqueiT(dt);empurraJ();")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,get PAR(){return PAR},cxPA,abrePa,tocaPa,")
# ===== bateria: ritmo do desenho (30/12/2026) =====
rep("carregaMov();\nconst TAPA=",open(P+'bateria.js').read()+"carregaMov();\nconst TAPA=")
rep("function laco(n){const cru=","function laco(n){if(!window.__para&&pulaB(n,ult)){requestAnimationFrame(laco);return}const cru=")
rep("if((rodando||CRI)&&!document.hidden&&qN<3&&cru<.5)","if((rodando||CRI)&&!painel&&!document.hidden&&qN<3&&cru<.5&&(!EC.on||n-EC.m<3500))")
rep("if(qF/qT<33&&","if(qF/qT<(EC.on?23:27)&&")
rep("quadro(dt);pinta(dt)}requestAnimationFrame(laco)","quadro(dt);pintaB(n,dt)}requestAnimationFrame(laco)")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,EC,ritmoB,pulaB,pintaB,")
# ===== abertura: filme na carga, DEGOLA, pintor e pinceladas (30/12/2026) =====
import json as _j;AB=_j.load(open(P+'abertura.json'));rep("</head><body>","</head><body>"+open(P+'abertura.html').read().replace('/*BAT*/',_j.dumps(AB['bat'],separators=(',',':'))).replace('/*TZ*/',str(AB['tz'])))
rep("if(!window.__para&&pulaB(n,ult))","if(!window.__para&&(paraA()||pulaB(n,ult)))")
rep("carregaMov();\nconst TAPA=","// com a abertura na tela o mundo só desenha os primeiros quadros (o bastante para conferir a imagem) e descansa\nlet abQ=0;const paraA=()=>{const a=window.ABR;return!!a&&a.on&&!a.vivo&&++abQ>14};\ncarregaMov();\nconst TAPA=")
rep("try{AC=new(window.AudioContext||window.webkitAudioContext)()}","try{AC=AC||new(window.AudioContext||window.webkitAudioContext)()}")
rep("$('pronto').onclick=fechaCria;","$('pronto').onclick=()=>CRI&&CRI.ini&&window.ABR?ABR.branco(fechaCria):fechaCria();")
rep("S.fez.nasc=1;naPraia()","S.fez.nasc=1;noCaisN()")
rep("window.pronto=true;$('go').disabled=false;","window.pronto=true;if(window.ABR)ABR.jogo={save:temSave,som:()=>{try{AC=AC||new(window.AudioContext||window.webkitAudioContext)();acorda()}catch(e){}},continua:()=>S.per?comeca():abreCria(true),novo:()=>{if(temSave){S=NOVO();temSave=false;ARV.forEach(a=>porArv(a,1));refazGado();refazRoca();refazCon();refazBichos();verObras()}abreCria(true)}};$('go').disabled=false;")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,noCaisN,pierN,")
rep("if(location.hash==='#debug')window.__g=","if(/^#debug/.test(location.hash))window.__g=")
# ===== criador de personagem no esquema de RP (30/12/2026) =====
rep("carregaMov();\nconst TAPA=",open(P+'criador.js').read()+"carregaMov();\nconst TAPA=")
# ===== caderno de amigos (31/12/2026) =====
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,PROSA,prosa,amizP,")
rep("carregaMov();\nconst TAPA=",open(P+'amigos.js').read()+"carregaMov();\nconst TAPA=")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,FJ,CTA,CADA,btF,fotoG,cadr,abreF,fechaF,FF,tickF,poeAv,lutaF,salaF,")
_K='xcl xca xcp xta xtp xsa xsi xsg xsp xoa xod xot xoi xop xnl xnc xnp xnb xnt xml xma xmp xbl xba xbp xjl xja xjp xql xqa xqp xet xea xfo xom xpe xci xqu xpn xps xtc'.split()
rep("ln:1,c4:0xe9b93f,...o});","ln:1,c4:0xe9b93f,cb:-1,"+','.join(k+':0' for k in _K)+",...o});")
rep("...(ex.op||{})};\n","...(ex.op||{})};if(p.sx!=null)medeC(p,op);\n")
rep("barba:hexA(p.cc)","barba:hexA(p.cb>=0?p.cb:p.cc)")
rep("function fichaJ(){","const semZ=f=>{for(const k in f)if(k[0]==='x'&&!f[k])delete f[k];return f};function fichaJ(){")
_a=s.index("function fichaJ(){");_b=s.index("return r}",_a);s=s[:_a]+s[_a:_b]+"return semZ(r)}"+s[_b+9:]
rep("const f={};for(const q in FICHA())if(Number.isFinite(o.f?.[q]))f[q]=o.f[q];","const f={};for(const q in FICHA())if(Number.isFinite(o.f?.[q]))f[q]=q==='al'?cl(o.f[q],.85,1.15):o.f[q];")
s=s.replace(".replace(/[<>&\"']/g,'').slice(0,14)",".replace(/[<>&\"']/g,'').slice(0,28)")
rep('id="nome" maxlength="14"','id="nome" maxlength="28"')
rep('<button class="r" id="dado" aria-label="Sortear pessoa"></button>','<button class="r" id="dado" aria-label="Sortear pessoa"></button><button class="r" id="desf" aria-label="Desfazer"><svg class="ic" viewBox="0 0 24 24"><path d="M9 5 4 10l5 5M4.500 10H14a5.500 5.500 0 0 1 0 11h-3" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg></button><button class="r" id="olho" aria-label="Ver de perto ou de corpo inteiro"></button>')
# abre: pessoa nova já vem com nome, sobrenome e nascimento
rep("CRI={p:FICHA(S.per||sorteia()),ini,ab:'corpo',r:-.35,rv:0,y:.92,d:2.35,pl:0,fila:[]};if(!CRI.p.nome)CRI.p.nome=escolhe(NOMES[CRI.p.sx]);","MDC=new Set(Object.keys(CORPOS));CRI={p:FICHA(S.per||sorteiaC_()),ini,ab:'ident',rg:'cabeca',r:-.35,rv:0,ra:null,zo:1,py:0,fo:null,un:[],y:.92,d:2.35,pl:0,fila:[]};identC(CRI.p);")
rep("$('nome').value=CRI.p.nome;$('dado').innerHTML=ic('dado');","$('nome').value=CRI.p.nome;medeNC();$('dado').innerHTML=ic('dado');$('olho').innerHTML=ic('lupa');")
rep("[['corpo','pessoa','Corpo'],['rosto','rosto','Rosto'],['cabelo','cabelo','Cabelo'],['roupa','camisa','Roupa'],['chapeu','chapeu','Chapéu e lenço']]","[['ident','livro','Identidade'],['corpo','pessoa','Corpo'],['rosto','rosto','Rosto'],['cabelo','cabelo','Cabelo e barba'],['roupa','camisa','Roupa']]")
rep("c.p.nome=$('nome').value.trim().slice(0,14)||c.p.nome;S.per=c.p;","{const n=nomeC($('nome').value);if(n)c.p.nome=n;else c.p.nome=nomeC(c.p.nome)||sorteiaN(c.p.sx).join(' ')}S.per=c.p;setTimeout(()=>limpaMC(1));")
rep("const vestir=()=>{veste(EU,CRI.p,{},false);CRI.pl=1};","const vestir=q=>{const c=CRI,p=c.p;veste(EU,p.ch&&['rosto','cabelo'].includes(c.ab)?{...p,ch:0}:p,{},false);if(q!==1)c.pl=1;limpaMC()};")
_a=s.index("function secs(){");_b=s.index("const hx=v=>",_a);s=s[:_a]+"const secs=()=>secsC();\n"+s[_b:]
rep("$('pec').innerHTML=L.map((q,i)=>(q.n?","$('pec').innerHTML=L.map((q,i)=>q.h?q.h(q,i):(q.n?")
rep("class=\"gp ${q.t?'baixo':''}\"","class=\"gp ${q.t?'baixo':q.nm?'fila':''}\"")
rep("aria-label=\"${q.n||(v?'Mulher':'Homem')}\"","aria-label=\"${q.nm?q.nm[j]:q.n?q.n+' '+(j+1):v?'Mulher':'Homem'}\"")
rep("<canvas width=\"112\" height=\"112\"></canvas>'}</button>","<canvas width=\"112\" height=\"112\"></canvas>'}${q.nm?`<em>${q.nm[j]}</em>`:''}</button>")
rep("querySelectorAll('#pec .co')","querySelectorAll('#pec .co,#pec .fila,#pec .chips')",2)
rep("value=\"${hx(p[q.k])}\"","value=\"${hx(p[q.k]<0?p.cc:p[q.k])}\"")
rep("const p={...CRI.p,[q.k]:v,al:1};","const p={...CRI.p,[q.k]:v,al:1};")
_a=s.index("function poe(k,v,cor){");_b=s.index("if(cor){",_a);s=s[:_a]+"function poe(k,v,cor){const p=CRI.p;guardaC();if(k==='sx'){if(v===p.sx)return;trocaSx(v)}if(ROUK.has(k)){delete p.pr;CRI.fo=k==='ch'||k==='c5'||k==='ln'||k==='c4'?'chapeu':k==='bo'?'botas':null}p[k]=v;vestir();SOM.toque();"+s[_b:]
rep("const b=e.target.closest('button');if(!b)return;const q=CRI.L","const b=e.target.closest('button');if(!b||cliqueC(b))return;const q=CRI.L")
_a=s.index("const t=e.target;if(t.dataset.al!=null)");_b=s.index("const q=CRI.L[t.closest",_a);s=s[:_a]+"const t=e.target;if(entraC(t))return;"+s[_b:]
rep("CRI.ab=b.dataset.ab;[...$('abas')","abaC(b.dataset.ab);[...$('abas')")
_a=s.index("$('dado').onclick=()=>{");_b=s.index("$('pronto').onclick",_a);s=s[:_a]+"$('dado').onclick=()=>{guardaC();const a=CRI.p,b=sorteiaC_(a.sx);CRI.p=b;$('nome').value=b.nome;medeNC();vestir();SOM.madeira();painelC(true)};$('desf').onclick=voltaC;$('olho').onclick=olhoCC;$('pec').addEventListener('change',()=>{if(CRI)CRI.pg=''});$('pec').addEventListener('keydown',e=>{e.stopPropagation();if(e.key==='Enter')e.target.blur()});$('nome').addEventListener('input',()=>{const p=CRI.p,n=nomeC($('nome').value);p.nome=n;p.sob=n.includes(' ')?n.slice(n.lastIndexOf(' ')+1):'';medeNC();if(CRI.ab==='ident'){const [a,b]=partesNC(p);document.querySelector('[data-id=n]').value=a;document.querySelector('[data-id=s]').value=b}});"+s[_b:]
rep("function criaQ(dt){const c=CRI,[y,d]=ENQ[c.ab],","function criaQ(dt){criadorT(dt);const c=CRI,[y,d]=alvoCC(),")
rep("c.y+=(y*(c.ab==='corpo'||c.ab==='roupa'?1:c.p.al)-c.y)*k","c.y+=(y*c.p.al*(c.p.sx?.942:1)-c.y)*k")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,REGC,CORC,KRX,KCO,fichaJ,fichaA,vestir,modeloA,CORPOS,sorteiaC_,alvoCC,")
# ===== criação do personagem: barra para rolar e todo mundo civil (30/12/2026) =====
rep("carregaMov();\nconst TAPA=",open(P+'barra.js').read()+"carregaMov();\nconst TAPA=")
rep("CRI={p:FICHA(S.per||sorteiaC_()),ini,","CRI={p:civil(FICHA(S.per||sorteiaC_())),ini,")
rep("tp:floor(random()*6),c1","tp:floor(random()*5),c1")
rep("ch:e([0,6,6,1,2,3,4,5]),c5","ch:e(CIVCH),c5")
rep("const sorteia=()=>","const CIVCH=[0,1,2,3,4,5];\nconst sorteia=()=>")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,sorteia,civil,barraR,")
# ===== gente sólida, cabelo e saia que balançam, cabelos crespos (30/12/2026) =====
rep("carregaMov();\nconst TAPA=",open(P+'solido.js').read()+"carregaMov();\nconst TAPA=")
rep(":move(dt);nado(dt);",":move(dt);solidoH();nado(dt);")
rep("const CABS=['',","const CABL=[0,1,2,3,4,5,13,14,15,16,6,7,8,9,10,11],CABS=['',")
rep("cab:e(sx?[3,5,6,6,7,8,9,10,11]:[1,1,2,3,4,5])","cab:e(sx?[3,5,6,7,8,9,10,11,13,14,15,16]:[1,1,2,3,4,5,13,14,15])")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,solidoH,raioH,balanA,CABL,vesteEU(){veste(EU,S.per)},comPose(f){const L=corpoT(.03,scene),r=f();for(const a of L)soltaA(a);return r},")
# ===== roupa nova em todo mundo e o criador novo (30/12/2026) =====
rep("cb:-1,","cb:-1,"+','.join(k+':0' for k in 'ra rb rc rd rk rg rf re rj rh ri'.split())+",")
rep("PELES=[0xf3cda8,0xe8b88c,0xd9a074,0xc4875a,0xa56c42,0x87532f,0x673c22,0x4a2a18],CABC=[0x17110e,0x3b2416,0x5e3a1e,0x8a5a2c,0xb9803a,0xe0b562,0xa8441e,0x7a1f1a,0x8f8a84,0xe6e0d4]","PELES=PELE_,CABC=CABE_")
rep("const EUF=()=>FICHA(S.per||{bb:5,cc:0x2b1c14}),","const EUF=()=>fichaEu(),")
s=s.replace("FICHA(S.per||{bb:5,cc:0x2b1c14})","fichaEu()")
rep("me([p.ch<6&&CHAP[p.ch]],o.c,f?.965:1);","if(ex.habito)me([p.ch<6&&CHAP[p.ch]],o.c,f?.965:1);")
rep("const g=p.ch===6?chap6(p):gp([CHAP[p.ch]],palF(p));g.computeBoundingBox();","const g=chapR(p);g.computeBoundingBox();")
rep("S.per={...p,ch:c.p.ch,c5:c.p.c5};","S.per=pegaCabR({...S.per,...p},c.p);")
rep("const f={};for(const q in FICHA())if(Number.isFinite(o.f?.[q]))f[q]=q==='al'?cl(o.f[q],.85,1.15):o.f[q];","let f={};for(const q in FICHA())if(Number.isFinite(o.f?.[q]))f[q]=q==='al'?cl(o.f[q],.85,1.15):o.f[q];f=limpaR(f);")
# painel antigo, fotos antigas e escolha de cor livre saem
_a=s.index("const temC2=p=>");_b=s.index("const hx=v=>",_a);s=s[:_a]+s[_b:]
_a=s.index("function painelC(rola){const p=CRI.p,y=");_b=s.index("const TMR=112",_a);s=s[:_a]+s[_b:]
_a=s.index("function umaMini([c,q,v]){");_b=s.index("$('pec').addEventListener('click'",_a);s=s[:_a]+s[_b:]
rep("if(!b||cliqueC(b))return;const q=CRI.L[b.parentElement.dataset.i];poe(q.k,+b.dataset.v,!!q.c)});","if(b)cliqueC(b)});")
_a=s.index("$('pec').addEventListener('input',e=>{");_b=s.index("$('abas').addEventListener",_a);s=s[:_a]+"$('pec').addEventListener('input',e=>{entraC(e.target)});\n"+s[_b:]
rep("i<2&&c.fila.length;i++)umaMini(c.fila.shift())","i<2&&c.fila.length;i++)umaFoto(c.fila.shift())")
rep("identC(CRI.p);if(MI.on)guarda();","identC(CRI.p);EU.armR='';if(MI.on)guarda();")
rep("""`<button class="r" data-ab="${k}" aria-label="${n}" aria-selected="${k===CRI.ab}">${ic(i)}</button>`""","""`<button data-ab="${k}" aria-label="${n}" aria-selected="${k===CRI.ab}">${ic(i)}<span>${n.split(' ')[0]}</span></button>`""")
rep("des=min(.48,430/w)*.5+.012","des=min(.56,500/w)*.5")
# armas por cima (ou por baixo) da roupa certa
_a=s.index("cinto.visible=coldre.visible=S.arm.tem.includes('revolver');");_b=s.index("noCol.visible=",_a);s=s[:_a]+"""{const q=(S.arm.tem.includes('revolver')?'r':'')+(S.arm.tem.some(k=>LONGA[k])?'l':'');if((EU.armR||'')!==q){EU.armR=q;fazAv(EU)}}cinto.visible=band.visible=false;const ANC=EU.av.M.anc||{};coldre.visible=!!ANC.coldre;coldre.children[0].visible=false;if(ANC.coldre)coldre.position.set(ANC.coldre[0]*.96,ANC.coldre[1]+.035,ANC.coldre[2]+.01);vesteW(k);if(ANC.costas!=null)for(const w in COSW)if(COSW[w].visible)COSW[w].position.z+=min(.03,ANC.costas+.175);if(ANC.moc)emPeR(ANC.moc);if(ANC.lado)for(const w in CINT)if(CINT[w].visible&&CINT[w].parent===EU.q){const p=CINT[w].position;p.x*=max(1,(ANC.lado+.025)/.222)}"""+s[_b:]
rep("noCol.visible=!(MI.on&&k==='revolver')","noCol.visible=!ANC.casaca&&!(MI.on&&k==='revolver')")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,LUR,LUK,LUDE,CATR,CONJR,tiraR,poR,roupaA,migraR,limpaR,fichaEu,poeConj,roupaPara,sorteiaR,FOTR,coldre,COSW,")
# ===== saúde: coração sempre à vista, micróbio, fome e sede matam (31/12/2026) =====
rep("carregaMov();\nconst TAPA=",open(P+'saude.js').read()+"carregaMov();\nconst TAPA=")
rep("if(k==='vida')b.parentNode.style.display=S.vida<99.5||MI.on?'':'none';b.style","b.style")
rep("b.parentNode.classList.toggle('baixo',S[k]<20)}{const m=floor","b.parentNode.classList.toggle('baixo',S[k]<20)}hudSA();{const m=floor")
rep("if(MI.sd>5&&S.vida<100)","if(MI.sd>5&&S.vida<100&&!semCura())")
rep("if(S.fome<=0||S.sede<=0)S.ene=max(0,S.ene-h*5);","saudeH(h,dorme);if(S.fome<=0||S.sede<=0)S.ene=max(0,S.ene-h*5);")
_a=s.index("if(S.ene<=0&&S.fome<=0&&S.sede<=0){S.din=max(0,S.din-30)");_b=s.index("Sumiram $30.',6)}",_a)+len("Sumiram $30.',6)}");s=s[:_a]+"morreSA();"+s[_b:]
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,emPeR,vesteW,fazAv,saudeH,semCura,hudSA,morreSA,comeu,")
# ===== pegadas de quem corre, iguais para todos (31/12/2026) =====
rep("carregaMov();\nconst TAPA=",open(P+'pegadas.js').read()+"carregaMov();\nconst TAPA=")
rep("juntoT(dt);pcT();","juntoT(dt);pegadaT(dt);pcT();")
rep("JJ.env=n;mandaJJ(e)}","JJ.env=n;mandaJJ({...e,pg:pgSai()})}")
rep("m:VOZ.on?1:0,l:[","m:VOZ.on?1:0,pg:pgTodas(),l:[")
rep("if(o.k==='e'&&Array.isArray(o.p)){","if(o.k==='e'&&Array.isArray(o.p)){pgChega(p,o.pg,8);")
rep("if(!p.viu){p.viu=1;","if(!p.pgv){p.pgv=1;pgChega(p,o.pg,40)}if(!p.viu){p.viu=1;")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,PGL,pgM,moleP,PGVD,")
# ===== arrombar à vista: a pose na fechadura (31/12/2026) =====
rep("alinha(dt);gazT(dt);","alinha(dt);gazT(dt);chegaZ(dt);")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,get CHZ(){return CHZ},gazC,CB,todosI,")
# ===== empunho: corpo armado, arma baixa ao correr, sobe para atirar (31/12/2026) =====
rep("function posa(o,v,dt,m,pit,ag,k,co=0){","function posa(o,v,dt,m,pit,ag,k,co=0){if(o.w)o.arE={m,pit};")
rep("if(!MI.on)return gunHud();MI.k=min(1,MI.k+dt*4.5);","if(!MI.on)return gunHud();MI.k=min(1,MI.k+dt*4.5);sobeMi(dt);")
rep("else if(MI.fogo&&!painel&&rodando&&MI.k>.7)atira();const e=$('mira');","else if(MI.fogo&&!painel&&rodando&&MI.k>.7&&(A.br||MI.mi>.9))atira();const e=$('mira');e.style.opacity=A.br?'':cl((MI.mi-.5)*2.4);")
rep("MI.on=true;MI.k=0;","MI.on=true;MI.k=0;MI.mi=0;MI.sb=0;MI.cor=false;")
rep("v=4*f*(MI.gs>0&&Arm().br?.6:1)*(iy<-.3?.75:1)","v=(MI.cf=ix||iy?f:0,velMi())*f*(MI.gs>0&&Arm().br?.6:1)*(iy<-.3&&MI.mi>.5?.75:1)")
rep("bate(P,.35);P.r=wr(CAM.yaw);mexeu=f>0;","bate(P,.35);viraMi(dt);mexeu=f>0;")
rep("d=m?4.6:2.75,l=m?.95:.68,","mi_=m?1:MI.mi??1,d=m?4.6:lerp(3.7,A.br?3.3:2.55,mi_),l=m?.95:lerp(.42,A.br?.55:.68,mi_),")
rep("if(EU.av&&EU.av.of)bo.y+=EU.av.of[1];","const bc_=canoEmp(EU,A.cano);if(bc_)bo.copy(bc_);else if(EU.av&&EU.av.of)bo.y+=EU.av.of[1];")
rep("b=n.w.localToWorld(new V3(0,.07,L2.cano))","b=canoEmp(n,L2.cano)||n.w.localToWorld(new V3(0,.07,L2.cano))")
rep("b=n.w.localToWorld(new V3(0,.07,1.24))","b=canoEmp(n,1.24)||n.w.localToWorld(new V3(0,.07,1.24))")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,ARN,canoEmp,IXA,sobeMi,")
# ===== bolsa com espaço e menus na moldura única (31/12/2026) =====
rep("carregaMov();\nconst TAPA=",open(P+'bolsa.js').read()+open(P+'menu.js').read()+"carregaMov();\nconst TAPA=")
rep("terra:[0],con:[],","terra:[0],bol:0,sac:[],con:[],")
rep("S.inv=Object.assign(NOVO().inv,j.inv);temSave=true","S.inv=Object.assign(NOVO().inv,j.inv);if(j.bol===undefined)S.bol={k:'mochila',d:100};temSave=true")
rep("if(MUNV[k])entraM(k,n,.55);S.inv[k]+=n;flut(k,'+'+n);SOM.ok()","if(MUNV[k])entraM(k,n,.55);const c=entra_(k,n);if(c)flut(k,'+'+c);SOM.ok()")
rep("p=c?c.$:5;if(S.din>=p){","p=c?c.$:5;if(S.din>=p&&cabeU(D.cs,1)){")
rep("&&!(D.c==='mapa'&&temMp())){S.din-=","&&!(D.c==='mapa'&&temMp())&&cabeU(D.c,1)){S.din-=")
rep("const [k,n,p]=MUN[D.mu];if(S.din>=p){","const [k,n,p]=MUN[D.mu];if(S.din>=p&&cabeU(k,n)){")
rep("for(const k in o.c)S.inv[k]+=max(1,floor(o.c[k]/2))","for(const k in o.c)entra_(k,max(1,floor(o.c[k]/2)))")
rep("S.inv.bala+=n.chefe?8:3;if(random()<.45)S.inv.tecido++;","entra_('bala',n.chefe?8:3);if(random()<.45)entra_('tecido',1);")
rep("{S.inv.gazua++;setTimeout(()=>flut('gazua'","{entra_('gazua',1);setTimeout(()=>flut('gazua'")
rep("S.inv.cartucho+=4}","entra_('cartucho',4)}")
rep("const n=min(10,A.p[v]||0);A.p[v]-=n;","const n=min(10,A.p[v]||0,cabemM(v));if(!n&&A.p[v])bolCheia();A.p[v]-=n;")
rep("const n=min(10,A.b[v]||0);A.b[v]-=n;","const n=min(10,A.b[v]||0,cabemM(v));if(!n&&A.b[v])bolCheia();A.b[v]-=n;")
rep("for(const q in o)S.inv[q]=(S.inv[q]||0)+o[q];S.din+=vale(n)","for(const q in o)entra_(q,o[q]);S.din+=vale(n)")
rep("S.fez.rasga=S.dia;S.inv.tecido++;","S.fez.rasga=S.dia;entra_('tecido',1);")
rep("if(S.din<MERC[b]||b==='vara'&&varas().length>2)return;","if(S.din<MERC[b]||b==='vara'&&varas().length>2||b!=='vara'&&!cabeU(b,1))return;")
rep("const n=it.h>0?it.k:it.o;S.inv[n]=(S.inv[n]||0)+it.q}","entra_(it.h>0?it.k:it.o,it.q)}")
rep("n=min(I.l||1,floor(ljE(k,it)));if(n<1||I.f&&temF(it))return;","n=min(I.l||1,floor(ljE(k,it)));if(n<1||I.f&&temF(it)||!I.f&&!cabeU(it,n))return;")
rep("for(const k in o.dep)S.inv[k]=(S.inv[k]||0)+floor(o.dep[k]/2)","for(const k in o.dep)entra_(k,floor(o.dep[k]/2))")
rep("for(const k in m)S.inv[k]=(S.inv[k]||0)+floor(m[k]/2)","for(const k in m)entra_(k,floor(m[k]/2))")
rep("if(!it||it.h>0)return;L.splice(i,1);ganha(it.o,it.q)","if(!it||it.h>0||!cabeU(it.o,it.q))return;L.splice(i,1);ganha(it.o,it.q)")
rep("if(!q||q.h>0)return;L.splice(n,1);if(REC[p])","if(!q||q.h>0)return;if(!cabeB_(p,q)){bolCheia();return}L.splice(n,1);if(REC[p])")
rep("levaV(b,b.it,S,S.inv,k,b.it[k]);delete b.it[k]}","const n=min(b.it[k],cabemM(k));if(n<1){bolCheia();return}levaV(b,b.it,S,S.inv,k,n);if(!(b.it[k]>0))delete b.it[k]}")
rep("levaV(q.a,q.i,S,S.inv,it,min(+v,q.i[it]||0));","{const n=min(+v,q.i[it]||0,cabemM(it));if(n<1){bolCheia();return}levaV(q.a,q.i,S,S.inv,it,n)}")
rep("S.vida-=d;MI.tr=1;","S.vida-=d;gastaBol(d>12?7:4);MI.tr=1;")
rep("S.per=c.p;","S.per=c.p;bolCri();")
# a bolsa gasta escurece, em mim e nos outros
rep("xtc:0,...o}","xtc:0,xus:0,...o}")
rep("L.push([q[0],CATR[q[0]][3][q[1]]])}const t=","L.push([q[0],k==='ri'&&p.xus>0?gastaT(CATR[q[0]][3][q[1]],p.xus):CATR[q[0]][3][q[1]]])}const t=")
rep("// lista de peças da pessoa.","const gastaT=(t,n)=>{const r={};for(const k in t)r[k]=typeof t[k]==='string'&&t[k][0]==='#'?escR(nuR(t[k]),n>1?.5:.74):t[k];return r};\n// lista de peças da pessoa.")
# sacos no chão, na rede e no botão de fazer
rep("juntoT(dt);pegadaT(dt);","juntoT(dt);pegadaT(dt);sacosT(dt);")
rep("pg:pgTodas(),l:[","pg:pgTodas(),sc:sacSai(),l:[")
rep("if(!p.pgv){p.pgv=1;","sacChega(p,o.sc);if(!p.pgv){p.pgv=1;")
rep("let imJ=0;function certoJ(p,o){","let imJ=0;function certoJ(p,o){if(o.k==='sq'||o.k==='sg'){sacJ(p,o);return}")
rep("function acaoCh(A){","function acaoCh(A){acaoSac(A);")
rep("!S.chp&&!CHF.length?acoes()","!S.chp&&!CHF.length&&!SACM.size?acoes()")
# armazém vende bolsa, até existir a loja de roupas
rep("if(painel==='armeiro')h+=painelW();","if(painel==='arm')h+=`<div class=\"sep\">${ic('saco')}Bolsas</div><div class=\"gr\">${Object.keys(BOLS).filter(k=>BOLS[k].$).map(k=>btV('bol_'+k,'saco',BOLS[k].n,bolRuim(k)?'já tem':'$'+BOLS[k].$,bolRuim(k)||S.din<BOLS[k].$,`<span class=\"nota\">cabem ${BOLS[k].v}</span>`)).join('')}</div>`;if(painel==='armeiro')h+=painelW();")
rep("else if(a==='q'){const [p,n]=b.split(':');","else if(a==='bol'){if(!BOLS[b]||bolRuim(b)||S.din<BOLS[b].$)return;S.din-=BOLS[b].$;novaBol(b)}else if(a==='q'){const [p,n]=b.split(':');")
rep("Rasgar um pano da roupa","Rasgar um pano")
rep("mat:{n:'Materiais',i:'tecido',l:()=>[","mat:{n:'Materiais',i:'tecido',l:()=>[DEF('mochImp'),")
rep("k==='fogueira'?naoFg():","k==='fogueira'?naoFg():k==='mochImp'?bolRuim(k)?'já tem':'':")
# a moldura
rep("function desenha(){const T=","function desenha(){if(MNS[painel])return desMN();$('pn').classList.remove('mq');const T=")
rep("VC=-1;BAUM=0;ABA=0;","VC=-1;BAUM=0;ABA=0;MNA=0;MNK=null;MNQ=1;")
rep("if(!b)return;const D=b.dataset;\n  if(D.r!=null)","if(!b)return;let D=b.dataset;if(MNS[painel]){D=clicaMN(D);if(!Object.keys(D).length)return}\n  if(D.r!=null)")
rep("if((vivoT-=dt)>0)return;vivoT=.25;const F=","if((vivoT-=dt)>0)return;vivoT=.25;if(MNS[p])return vivoMN(p);const F=")
rep("no alforje, em Criar.","na mochila, em Fazer.",2)
rep("ou faça a sua no alforje.","ou faça a sua na mochila.")
rep("Do seu alforje","Da sua mochila");rep("Seu alforje</h3>","Sua mochila</h3>")
rep("['B','alforje']","['B','mochila']")
rep("estragaram no alforje","estragaram na mochila");rep("estragou no alforje","estragou na mochila")
# ===== chão firme (31/12/2026): pedra pelo formato, parede é parede, alicerces, farol no plano, mesmo mundo no PC e no celular =====
rep("function bate(o,r){if(PU","function bate(o,r){if(o===S.eu&&!S.mont&&!SL&&!S.bordo&&PRONTO_E){bateEu(o,r);return}if(PU")
rep("D=k(-w/2,p/2);return[[A,B],[B,C],[D,A],...(frente?[[C,D]]:[])]}","D=k(-w/2,p/2),L=[[A,B],[B,C],[D,A],...(frente?[[C,D]]:[])];L.forEach(s=>s.m=1);return L}")
rep("function cerca(o,r){for(const s of SEG){const [a,b]=s;","function cerca(o,r,so){for(const s of SEG){if(so&&!s.m)continue;const [a,b]=s;")
rep("carregaMov();\nconst TAPA=",open(P+'firme.js').read()+"alicerce(TRA);alicerce(ARMZ,{sobe:.1,min_:9});\n"+"carregaMov();\nconst TAPA=")
rep(",2.55,6.4,1.1);OBS.push({x:c[0]",",2.55,6.4,1.1);scene.children[scene.children.length-1].userData.sobe=1;OBS.push({x:c[0]")
rep("OBS.push({x,z,r:i%2?1:1.5});return m});","if(i%2===0)m.userData.sobe=1;deitaE(m);OBS.push({x,z,r:i%2?1:1.5});return m});")
rep("b.rotation.y=.7;OBS.push({x:cx+8","b.rotation.y=.7;b.userData.sobe=1;OBS.push({x:cx+8")
rep("espalha('pedra',TOQUE?60:110,[.35,.8],true,(x,z)=>!perto(x,z));","espalha('pedra',TOQUE?60:110,[.35,.8],true,(x,z)=>!perto(x,z));\n// o PC ganha mais capim e flor DEPOIS de tudo que barra: o sorteio até aqui é igual nos dois\nif(!TOQUE){const f=(x,z)=>riaD(x,z)>4;espalha('capim',1700,[.75,1],false,f,MATF);espalha('flor',260,[.8,.7],false,f,MATF);espalha('florzinha',260,[.8,.8],false,f,MATF)}")
rep("obra('armazem',L.arm,PI/2-.35)","const ARMZ=obra('armazem',L.arm,PI/2-.35)")
# farol: um plano no alto do morro, com o declive começando depois da casinha
rep("{const d=jqD(x,z);if(d<20)h=","{const d=hypot(x+118,z-262);if(d<27)h=lerp(12.4,h,sm(11.5,27,d))}{const d=jqD(x,z);if(d<20)h=")
rep("N=TOQUE?130:170,","N=130,");rep("ARV.length<(TOQUE?500:800)","ARV.length<500")
for a_,b_ in (("'capim',TOQUE?900:2600","'capim',900"),("'flor',TOQUE?260:520","'flor',260"),("'florzinha',TOQUE?260:520","'florzinha',260"),("'junco',TOQUE?240:420","'junco',240"),("'samambaia',TOQUE?230:420","'samambaia',230"),("'seixos',TOQUE?230:380","'seixos',230"),("'arbusto',TOQUE?200:360","'arbusto',200"),("'pedra',TOQUE?60:110","'pedra',60")):rep(a_,b_)
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,ROK,topoR,chE,fundaE,muroE,bateEu,dentroE,achaMN,REC,abaFaz,capT(v){CAPT=v},BOLS,capM,cheioM,cabemM,pesM,entra_,ganha,gastaBol,novaBol,poeBol,estB,poeSac,todosSac,SACM,largaM,MNS,bolCri,")
# ===== cavalo só de quem comprou (31/12/2026) =====
rep("carregaMov();\nconst TAPA=",open(P+'semcav.js').read()+"carregaMov();\nconst TAPA=")
rep("terra:[0],bol:0,","terra:[0],bol:0,cvo:0,")
rep("S.bol={k:'mochila',d:100};temSave=true","S.bol={k:'mochila',d:100};if(!S.cvo)S.mont=false;temSave=true")
rep("function montar(){if(S.bordo||","function montar(){if(!temCv()||S.bordo||")
rep("function assobio(){if(S.bordo||","function assobio(){if(!temCv()||S.bordo||")
rep("if(!S.mont&&H<2.4&&hypot(rp.x-S.cav.x","if(!S.mont&&S.cvo&&H<2.4&&hypot(rp.x-S.cav.x")
rep("if(!m){const c=S.cav,D=","if(!m&&S.cvo){const c=S.cav,D=")
rep("...(S.mont?[]:[{x:S.cav.x","...(S.mont||!S.cvo?[]:[{x:S.cav.x")
rep("juntoT(dt);pegadaT(dt);","juntoT(dt);semCvT();pegadaT(dt);")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,temCv,ganhaCv,tiraCv,cv,")
# ===== gravações escolhidas pelo dono (sfx.js e sons.json) no lugar dos apitos, 31/12/2026 =====
rep("carregaMov();\nconst TAPA=",open(P+'sfx.js').read()+"carregaMov();\nconst TAPA=")
rep("juntoT(dt);semCvT();","juntoT(dt);sfxT(dt);semCvT();")
for a_,b_,n_ in [
 ("som(1250,.09,'sine',.07,1900)","sfx('moeda')",1),
 ("som(90,.14,'square',.16,45)","sfxJ('dor')",1),
 ('COM_=1;SOM.ok()',"COM_=1;sfx('come')",1),
 ("clique(1700);som(1900,.16,'triangle',.09,800)","sfxJ('bloqueio')",1),
 ("som(900,.08,'sine',.05,1500)","sfx('passou')",1),
 ("som(130,.22,'sawtooth',.06,70)","sfx('caiu',1,n.x,n.z)",1),
 ("estouro(k==='revolver'?.3:.42,k==='espingarda'?.65:k==='carabina'?1.15:1,k==='revolver'?.28:.42);","if(k==='espingarda')estouro(.42,.65,.42);else sfx(k==='revolver'?'revolver':'carabina');",1),
 ('estouro(.5,.8,.6);setTimeout(()=>estouro(.09,.35,.9),330);setTimeout(()=>clique(520,.06),620);setTimeout(()=>clique(840,.06),900)',"sfx('sniper')",1),
 ("estouro(cl(.26-D*.004,.05,.26),n.arma==='revolver'?.9:.6)",'tiroL(n.arma,b.x,b.z)',1),
 ('estouro(.24,.7,.5)',"tiroL('precisao',b.x,b.z)",1),
 ("som(2400+random()*900,.14,'sine',.035,900)","sfx('passou')",1),
 ("som(2500,.16,'sine',.04,900)","sfx('passou')",1),
 ('for(let i=0;i<4;i++)setTimeout(()=>clique(600+i*120,.04),180+i*A.rec*190)',"setTimeout(()=>sfxJ('recarga'),A.rec*300)",1),
 ('clique(1200);MI.rec=0','MI.rec=0',1),
 ('clique(300);MI.cd=.4',"sfx('vazia');MI.cd=.4",1),
 ('clique(700);setTimeout(()=>clique(1100),70)',"sfx('saca')",1),
 ('clique(800)',"sfx('saca')",1),
 ('clique(500)',"sfx('guarda')",1),
 ('clique(1300,.03)',"sfx('luneta')",1),
 ("som(260,.1,'triangle',.14,120)","sfx('alvo')",1),
 ("for(const f of [2600,3400,4300])setTimeout(()=>som(f,.09,'triangle',.06),random()*60)","sfx('garrafa')",1),
 ("for(const [f,l,v] of [[523,1.5,.09],[1318,.9,.05],[2093,.6,.03]])som(f,l,'sine',v*(.5+D*.5),f*.985)","sfx('sineta',.5+D*.5)",1),
 ("som(420,.16,'sawtooth',.05,300)",'0',1),
 ("som(420,.16,'sawtooth',.04,300)",'0',1),
 ("som(520,.3,'sawtooth',.06,320)",'0',1),
 ("som(260,.12,'triangle',.1,150)","sfxJ('porta')",1),
 ("som(200,.12,'triangle',.1,130)","sfxJ('portaf')",1),
 ('refazSeg();SOM.bate()',"refazSeg();sfxJ('porteira')",2),
 ("pasT=1.6+random()*4.5;if(S.chuva>0)return;const b=2100+random()*1700,k=1+floor(random()*4),v=.012+random()*.018;for(let i=0;i<k;i++)setTimeout(()=>som(b*(1+random()*.12),.09+random()*.08,'sine',v,b*(random()<.5?1.35:.8)),i*(110+random()*50))",'pasT=1.6',1),
 ('AMB.v.gain.setTargetAtTime(pa*(.03+.085*raj+vel*.004),n,.5);',"const sxv=sxC('vento',pa*(.07+.2*raj+vel*.006)),sxu=sxC('uivo',pa*.2*raj*raj*(S.bordo?1.6:1)),sxh=sxC('chuva',pa*(S.chuva>0?.12+.3*CLV.r:0),.8);AMB.v.gain.setTargetAtTime(sxv?0:pa*(.03+.085*raj+vel*.004),n,.5);",1),
 ('AMB.z.gain.setTargetAtTime(pa*.032*raj','AMB.z.gain.setTargetAtTime((sxTx?0:pa)*.032*raj',1),
 ('AMB.c.gain.setTargetAtTime(pa*(','AMB.c.gain.setTargetAtTime((sxh?0:pa)*(',1),
 ('pa*mar*(.02+.16*on_*on_)','pa*mar*(sxTx&&!S.bordo?.02:.02+.16*on_*on_)',1),
 ('ok:()=>{som(520,.1);setTimeout(()=>som(780,.16),90)}','ok:()=>{}',1),
 ('meta:()=>[523,659,784].forEach((f,i)=>setTimeout(()=>som(f,.22),i*120))','meta:()=>{}',1),
 ("muu:()=>som(150,.7,'sawtooth',.045,95)","muu:()=>sfx('boi')",1),
 ('function aviso(t,s=3.2){',"function aviso(t,s=3.2){if(/^Faltam? /.test(t))sfx('naopode');",1),
 ("flut('vara','escapou');SOM.toque()","flut('vara','escapou');sfx('escapou')",2),
]:rep(a_,b_,n_)
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,sfx,sfxJ,SXV,SXD,SXC,pisoS,silvo,tiroL,get sxTx(){return sxTx},sxPega,")
rep("${tl('martelo','Encher o alforje','','teste','data-t')}","${SRV?'':tl('martelo','Encher o alforje','','teste','data-t')}")   # material de teste: só fora do site dos jogadores
# som: tudo sai por três volumes (som.js)
rep("let AC=null;function som(",open(P+'som.js').read()+"let AC=null;function som(")
s=s.replace('g.connect(AC.destination)}}return','g.connect(@SAI@)}}return').replace('.connect(AC.destination)','.connect(sdS())').replace('@SAI@','AC.destination')
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,SDV,sdA,sdG,poeSd,sdS,")
# ===== menu de 3 tracinhos e lugar dos botões (31/12/2026) =====
rep("carregaMov();\nconst TAPA=",open(P+'botoes.js').read()+"carregaMov();\nconst TAPA=")
rep("giro((e.clientX-r.left-r.width/2)/42,(e.clientY-r.top-r.height/2)/42)","giro((e.clientX-r.left-r.width/2)/(r.width/128*42),(e.clientY-r.top-r.height/2)/(r.width/128*42))")
rep("['J','amigos']","['J','amigos'],['O','menu e ajustes']")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,btMn,get BTO(){return BTO},get EDT(){return EDT},medeB,poeBtn,")
# ===== servidor próprio: conta, sala e mundo do dono (31/12/2026) =====
rep("carregaMov();\nconst TAPA=",open(P+'servidor.js').read()+"carregaMov();\nconst TAPA=")
rep("'@SRV@'",__import__('json').dumps(__import__('json').load(open(P+'servidor.json'))['url']))
rep("const salvar=()=>{S.t=Date.now();","const salvar=()=>{if(window.TRS)return;S.t=Date.now();")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,abreCad:k=>abreF(k),fechaF,religaSv,JJ,JPS,MUND,CTU,CTV,SRV,svP,marSv,mandaSv,raioT,")
rep("  for(let u=max>60?1.5:.8,s=u;s<t;s+=u){const x=o.x+d.x*s","  {const T=tiroMu(o,d,t,min0);if(T)p(T,{ob:{x:o.x+d.x*T,z:o.z+d.z*T,r:0}})}\n  for(let u=max>60?1.5:.8,s=u;s<t;s+=u){const x=o.x+d.x*s")
# ===== mergulho de cabeça (31/12/2026) =====
rep("carregaMov();\nconst TAPA=",open(P+'mergulho.js').read()+"carregaMov();\nconst TAPA=")
rep("mexeP(dt)?0:SBI?","(cabT(),mexeP(dt))?0:SBI?")
rep("function camera(dt){const P=S.eu,y=lerp(eu.position.y,","function camera(dt){const P=S.eu,y=lerp(PU&&PU.k==='mergulho'?max(eu.position.y,supA(P.x,P.z)-.55):eu.position.y,")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,preveM,MOVI,CABM,")
# ===== caminho (31/12/2026): cavalo, moradores, guarda e bandidos contornam tudo e desviam uns dos outros =====
rep("carregaMov();\nconst TAPA=",open(P+'caminho.js').read()+"carregaMov();\nconst TAPA=")
rep("povoP(dt);povoI(dt);","caminhoT(dt);povoP(dt);povoI(dt);")
_a=s.index("  else{vCav=0;const c=S.cav,d=hypot(");_b=s.index("S.vig=min(100,S.vig+dt*4)}",_a);assert _b-_a<600
s=s[:_a]+"  else{cavaloC(dt);"+s[_b:]
rep("function refazSeg(){SEG=","function refazSeg(){zeraC();SEG=")
_a="{const a=va?atan2(n.tx-n.x,n.tz-n.z):n.r;n.x+=sin(a)*n.v*dt;n.z+=cos(a)*n.v*dt;bate(n,.36);"
rep(_a,"{if(va&&!nd){if(andaC(n,n.tx,n.tz,n.v,.34,dt,{tol:1}))n.r=wr(n.r+wr(n.dirC-n.r)*min(1,dt*6));else n.v*=.8;if(n.cam_&&(n.cam_.tr>2||n.cam_.sem&&!n.cam_.P.length)){fimC(n);n.t=0}}else{const a=va?atan2(n.tx-n.x,n.tz-n.z):n.r;n.x+=sin(a)*n.v*dt;n.z+=cos(a)*n.v*dt;bate(n,.36)}")
# boi e bicho: deu de cara com alguma coisa, muda de ideia em vez de ficar empurrando
rep("bate(b,.7);seco(b,x0,z0,o,dt,1)","bate(b,.7);if(o.al&&o.v>.3&&hypot(b.x-x0,b.z-z0)<o.v*dt*.45){o.al=null;o.t=.8}seco(b,x0,z0,o,dt,1)")
rep("if(D<110)bate(b,.45)}if(ca)","if(D<110){bate(b,.45);if(o.al&&o.v>.3&&hypot(b.x-x0,b.z-z0)<o.v*dt*.45){o.al=null;o.t=.8}}}if(ca)")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,rumoC,andaC,livreC,linhaC,folgaC,aguaC,pedeC,filaC,zeraC,donoC,POVC,vezC,GUR,assobio,get chama_(){return chama_},get AGC(){return AGC},get CGR(){return CGR},get FILAC(){return FILAC},SDV,sdA,sdG,poeSd,sdS,")
# ===== tripulação, furos e âncora (31/12/2026) =====
rep("carregaMov();\nconst TAPA=",open(P+'tripula.js').read()+"carregaMov();\nconst TAPA=")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,furosA,vazaA,furoP,comecaF,fimF,ancora,tarefas,C0MJ,erroC,fvmN,zeraBld:()=>{bldT=0},poeAv_:v=>{avT_=v;sgT=0},sgT_:()=>sgT,")
# ===== pirata (31/12/2026) =====
rep("carregaMov();\nconst TAPA=",open(P+'pirata.js').read()+"carregaMov();\nconst TAPA=")
rep("acoesJ(A,ad);if(P.z>205","acoesJ(A,ad);acoesPr(A,ad);piraC(A);if(P.z>205")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,piraC_:piraC,limR_:limR,ILM_:v=>{ILM=v},assinaP,deixaP,trocaRp,visPir,prancha,custoPd,telaBd,minBn,clicaPr,TRNP,HAST,get ILP(){return ILP},set ILP(v){ILP=v},get VOTO(){return VOTO},get VOTA(){return VOTA},")
# ===== pista dos três tambores: SAIU a pedido do dono (01/01/2027). O placar #pista fica, é do jóquei; `naAr` fica só para as árvores não mudarem de lugar =====
def corta(ini,fim,novo=''):
    global s
    assert s.count(ini)==1 and s.count(fim)==1,(s.count(ini),s.count(fim),ini[:60]); i=s.index(ini);j=s.index(fim,i); s=s[:i]+novo+s[j:]
corta("// quadrado da prova dos três tambores","const PV={on:false")
corta("const tmp=t=>t.toFixed(2)","const port=new THREE.Group();port.position.set(PG[0]","function prova(){if(JC.e)return;$('pista').hidden=true;document.body.classList.remove('prova')}\n")
corta(",\n ...[0,1,2,3].flatMap(i=>[AR.x0,AR.x1]","],SPG=[[PG[0],CU.z1]")
rep("if(!DEN)prova(dt);","if(!DEN)prova();")
rep("{x:AR.x,z:AR.z0+5,i:'barril',n:'Pista dos tambores'},","")
rep("||naAr(X,Z,1)||(abs(X+26)","||(abs(X+26)")
rep("||naAr(S1.x,S1.z);pof(",";pof(")
# ===== armas da época (01/01/2027, aprovadas pelo dono): modelos e desenhos em polvora.js, danos em arsenal.js =====
rep("\n// ===================== TERRENO =====================","\n"+open(P+'polvora.js').read()+"\n// ===================== TERRENO =====================")
rep("cartucho:'Cartuchos'","cartucho:'Cargas de chumbo'")
rep("sel:'revolver',p:{revolver:6,espingarda:2,carabina:7}}","sel:'revolver',np:1,p:{revolver:1,espingarda:1,carabina:1}}")
rep("icW=k=>BRANCA[k]?","icW=k=>THUMB['w_'+k]&&!ARMA[k]?.punho?")
rep("const n=min(A.cap-S.arm.p[k],S.inv[A.mun]);carregaM(k,n);S.arm.p[k]+=n;S.inv[A.mun]-=n;MI.rec=0}","const n=min(k==='revolver'?1:9,A.cap-S.arm.p[k],S.inv[A.mun]);carregaM(k,n);S.arm.p[k]+=n;S.inv[A.mun]-=n;MI.rec=0;if(k==='revolver'&&S.arm.p[k]<A.cap&&S.inv[A.mun]>0)recarrega()}")
rep("if(A.br){golpe();return}if(MI.cd>0||MI.rec>0)return;","if(A.br){golpe();return}if(k==='revolver'&&MI.rec>0&&S.arm.p[k]>0&&MI.cd<=0)MI.rec=0;if(MI.cd>0||MI.rec>0)return;")
rep("*(MI.rec>0?.8:1)*","*(MI.rec>0?.7:1)*")
# fumaça de pólvora: grossa e demorada, sai igual para quem atira, para o bandido e para o amigo
rep("function clarao(p,dx,dy,dz,e=1){","function clarao(p,dx,dy,dz,e=1){for(let i=0;i<7;i++)pof(p.x+dx*(.1+i*.13),p.y+dy*(.1+i*.13),p.z+dz*(.1+i*.13),dx*(1.3-i*.12)+(random()-.5)*.6,.2+random()*.3,dz*(1.3-i*.12)+(random()-.5)*.6,1.3+random()*.9,(.15+random()*.11)*e,0xd9d3c6);")
# bandido: um tiro forte, depois se abriga e recarrega
rep("n.ti=n.arma==='revolver'?1+floor(random()*3):1","n.ti=1")
rep("if(n.t<0){n.e='mira';n.t=n.chefe","if(n.t<0&&!(n.rc>0)){n.e='mira';n.t=n.chefe")
rep("n.luta=max(0,n.luta-dt);let va=0","n.rc=max(0,(n.rc||0)-dt);n.luta=max(0,n.luta-dt);let va=0")
rep("tiroB(n,D);n.ti--}","tiroB(n,D);n.ti--;n.rc=n.rl=n.chefe?4:4.5}")
rep("levaTiro(n.arma==='revolver'?9+random()*5:cl(30-D,8,24),n)","levaTiro(n.arma==='revolver'?17+random()*8:cl(42-D*1.5,8,32),n)")
# quem acabou de atirar recarrega de pé: é a hora de acertar. E mira um pouco mais demorado, para dar tempo de ver
rep("ag=n.cb?1:0;","ag=n.cb&&!(n.rc>.8)?1:0;")
rep("n.t=n.chefe?.95:.75+random()*.35","n.t=n.chefe?1.2:1.15+random()*.45")
# textos do estande
rep("aviso('As quatro armas são suas. Mire nas garrafas, ou use a luneta nas chapas lá na serra!',4)","aviso('As quatro armas são suas. Uma longa vai nas costas, as outras ficam no armeiro. Mire nas garrafas!',5)")
rep("Ache cada um pela luneta.","Ache cada um e mire com calma: é um tiro por vez.");rep("[/tiro longo/,'luneta']","[/tiro longo/,'mirar']")
rep("window.__g={get MI(){return MI},naArte,LUG,","window.__g={get MI(){return MI},naArte,LUG,nPis,PISX,compraW_:compraW,poeW_:poeW,retiraW_:retiraW,")
open(R_+'index.html','w').write(s);print('ok',len(s))
m=re.search(r'<script type="module">(.*?)</script>',s,re.S);open('/tmp/chkp.mjs','w').write('\n'*s[:m.start(1)].count('\n')+m[1])
