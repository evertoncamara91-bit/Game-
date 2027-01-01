// ===================== GIZ: o jogo dentro de um desenho de giz de cera. O mundo começa em papel branco e ganha cor por onde se passa =====================
// Leve de propósito: um grão só (o tNR que já existia), cor chapada, sem reflexo, sem raios e sem desfoque.
GF.giz=false;
{const C=THREE.ShaderChunk,a=C.opaque_fragment;if(!a||!a.includes('gl_FragColor'))throw new Error('giz');
 // cada coisa sai com a cor dela, em dois tons: luz e sombra azul. Capim avisa pelo alfa que não quer contorno
 C.opaque_fragment=`#ifdef GIZ
{vec3 a=diffuseColor.rgb;float ya=dot(a,vec3(.3,.59,.11));a=clamp(ya+(a-ya)*1.3,0.,1.);float am=smoothstep(.10,.34,min(a.r,a.g)-a.b)*smoothstep(.25,.5,a.g)*smoothstep(-.10,.10,a.r-a.g);a=mix(a,ya*vec3(1.62,.98,.34),am*.6);
#if NUM_DIR_LIGHTS>0
vec3 S=directionalLights[0].color;float sm=max(S.r,max(S.g,S.b)),nt=1.-smoothstep(.4,1.3,sm);
#ifdef GIZP
float K=.9;
#else
float K=dot(reflectedLight.directDiffuse,vec3(.333))*3.14159/(max(.004,dot(diffuseColor.rgb,vec3(.333)))*max(sm,1.4*nt));
#endif
float lk=clamp(.5*dot(directionalLights[0].direction,normalize((viewMatrix*vec4(0.,1.,0.,0.)).xyz)),.05,.20);vec3 tS=mix(vec3(1.),S/max(sm,.01),.65*(1.-nt));
#ifdef GIZA
{vec2 p=vOP.xz;float n=texture2D(nr,vec2(p.x*.021+ta*.004,p.y*.062-ta*.003)).a,m=texture2D(nr,vec2(p.x*.0071-ta*.002,p.y*.017)).a;a=mix(a,a*vec3(.62,.80,.95),smoothstep(.50,.53,m)*.55);a=mix(a,vec3(.62,.90,.98),smoothstep(.70,.73,n)*.6);}
outgoingLight=a*tS*mix(1.,.17,nt)*mix(vec3(1.),vec3(.8,.9,1.5),nt);
#else
vec3 som=a*mix(vec3(.36,.42,.78),vec3(.17,.21,.46),nt)+mix(vec3(.010,.018,.065),vec3(.004,.008,.03),nt);
float prt=1.-smoothstep(.0105,.0165,max(a.r,max(a.g,a.b)));som=mix(som,a*.42+vec3(.0022),prt);
outgoingLight=mix(som,a*mix(tS*(1.+.14*smoothstep(.62,.68,K)),vec3(1.1,.74,.40),nt),smoothstep(lk,lk+.07,K));
#endif
#else
outgoingLight=a;
#endif
outgoingLight+=totalEmissiveRadiance*.5;}
#endif
`+a+`
#ifdef GIZN
gl_FragColor.a=.984;
#endif
#ifdef GIZG
gl_FragColor.a=.5;
#endif
#ifdef GIZC
gl_FragColor.a=.8;
#endif
#ifdef GIZH
gl_FragColor.a=.92;
#endif
`}
// liga e desliga nos materiais (o que nasce depois é pego na passada seguinte)
// embarcação avisa pelo alfa (GIZN): os riscos do papel, iguais aos do mar, não passam por cima dela. Material repartido com a terra ganha um gêmeo
const gzNM=new Map();function gemeoN(m){let c=gzNM.get(m);if(!c){c=m.clone();c.onBeforeCompile=m.onBeforeCompile;c.customProgramCacheKey=m.customProgramCacheKey;c.defines={...m.defines,GIZN:''};c.userData.nauG=1;if(GF.mats.includes(m))GF.mats.push(c);gzNM.set(m,c)}return c}
function marcaNau(o){const m=o.material;if(!m||o.isSkinnedMesh||!m.isMeshLambertMaterial||m.userData.nauG)return;if(m===MAT||m===MAT2||m===MATE||m===MAT2E)o.material=gemeoN(m);else{m.userData.nauG=1;m.defines={...m.defines,GIZN:''};m.needsUpdate=true}}
let gzT=0;function marcaGiz(){if(GF.giz){nv.traverse(marcaNau);nE.traverse(marcaNau);for(const p of JPS.values())if(p.nv)p.nv.traverse(marcaNau)}for(const c of [scene,casa,criaC])c.traverse(o=>{const m=o.material;if(!m||!m.isMeshLambertMaterial&&!m.isMeshPhongMaterial)return;const D=m.defines||={};if(GF.giz===('GIZ' in D))return;if(GF.giz){D.GIZ='';if(m===MATG)D.GIZG='';if(m===MATC)D.GIZC='';if(o.isSkinnedMesh)D.GIZH='';if(m.isMeshPhongMaterial)D[GF.mats.includes(m)?'GIZA':'GIZP']=''}else for(const k of ['GIZ','GIZG','GIZC','GIZH','GIZA','GIZP'])delete D[k];m.needsUpdate=true})}
// ---- papel e cor: um quadradinho de 4 m para cada pedaço do mundo; só isto é salvo
const GW=100,GH=160,gzM=new Uint8Array(GW*GH),gzX=new THREE.DataTexture(gzM,GW,GH,THREE.RedFormat);gzX.minFilter=gzX.magFilter=THREE.LinearFilter;gzX.unpackAlignment=1;gzX.needsUpdate=true;
let gzS=null,gzR=0,gzG=0,gzP=0,gzV=.3,gzA=0;
function leGiz(){if(gzS===S)return;gzS=S;gzR=0;gzM.fill(0);if(S.gz)try{const b=b64(S.gz);for(let i=0;i<gzM.length;i++)gzM[i]=b[i>>3]>>(i&7)&1?255:0}catch(e){}contaGiz();gzX.needsUpdate=true}
function contaGiz(){let n=0;for(let i=0;i<gzM.length;i++)n+=gzM[i]>200;gzP=n/gzM.length}
function andaGiz(dt){leGiz();if(!rodando||DEN||CRI)return;const P=S.eu,R0=S.bordo?52:S.mont?25:19;gzR+=(R0-gzR)*min(1,dt*.55);const r=gzR,ci=(P.x+200)/4-.5,cj=(P.z+200)/4-.5,q=r/4;let mu=false;
 for(let j=max(0,floor(cj-q));j<=min(GH-1,ceil(cj+q));j++)for(let i=max(0,floor(ci-q));i<=min(GW-1,ceil(ci+q));i++){const d=hypot(i-ci,j-cj)*4,k=j*GW+i,al=255*sm(r,r*.55,d);if(al>gzM[k]){gzM[k]=min(al,gzM[k]+dt*620+1);mu=true}}
 if(mu)gzX.needsUpdate=true;if((gzG-=dt)<0){gzG=2;contaGiz();const b=new Uint8Array(GW*GH/8);for(let i=0;i<gzM.length;i++)if(gzM[i]>200)b[i>>3]|=1<<(i&7);let s='';for(const v of b)s+=String.fromCharCode(v);S.gz=btoa(s)}}
// ---- nuvens de giz: desenhadas uma vez, em bolas; vermelho = onde tem nuvem, verde = sombra dela
const gzN=(()=>{const W=1536,H=384,c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d');g.fillStyle='#000';g.fillRect(0,0,W,H);let s=11;const r=()=>(s=s*16807%2147483647)/2147483647,bola=(x,y,q,f)=>{for(const d of [-W,0,W]){g.fillStyle=f;g.beginPath();g.arc(x+d,y,q,0,7);g.fill()}};
 for(let n=0;n<9;n++){const cx=(n+.2+r()*.6)*W/9,cy=H-26-r()*60,t=34+r()*62,B=[];for(let i=0;i<34;i++){const u=r(),v=(r()+r()+r())/1.5-1;B.push([cx+v*t*1.7*(1-.55*u),cy-u*t*1.05,t*(.14+.2*r())*(1.15-.5*u)])}B.sort((a,b)=>a[1]-b[1]);for(const [x,y,q] of B){bola(x,y,q,'#ffff00');bola(x-q*.12,y-q*.2,q*.9,'#ff0000')}}
 const t=new THREE.CanvasTexture(c);t.wrapS=THREE.RepeatWrapping;t.minFilter=THREE.LinearFilter;t.generateMipmaps=false;return t})();
const GZ={c:null,k:'',s:2,n:0},gzU={c:{value:null},d:{value:null},nr:{value:tNR},nu:{value:gzN},mp:{value:gzX},px:{value:new THREE.Vector2()},nf:{value:new THREE.Vector2()},pj:{value:new THREE.Vector2()},of:{value:new THREE.Vector2()},iv:{value:new THREE.Matrix4()},cp:{value:new V3()},eu:{value:new V3()},pc:{value:0},tu:{value:0},t:{value:0},nt:{value:0},ch:{value:0},cb:{value:new THREE.Color()},lw:{value:1},nb:{value:0},ca:{value:0},mo:{value:0},po:{value:0},cr:{value:0},ln:{value:0},nm:{value:new THREE.Matrix4()},nc:{value:new V3()}};
const pGZ=passe(gzU,`uniform sampler2D c,d,nr,nu,mp;uniform vec2 px,nf,pj,of;uniform mat4 iv;uniform vec3 cp,eu,cb;uniform float pc,tu,t,nt,ch,lw,nb,ca,mo,po,cr,ln;float hs1(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}uniform mat4 nm;uniform vec3 nc;
float zv(float d){return nf.x*nf.y/(nf.y-(nf.y-nf.x)*d);}
vec3 srgb(vec3 x){x=clamp(x,0.,1.);return mix(x*12.92,1.055*pow(max(x,vec3(1e-5)),vec3(1./2.4))-.055,step(vec3(.0031308),x));}
void main(){float D=texture2D(d,v).r,z=zv(D);vec4 C=texture2D(c,v);vec3 rd=(iv*vec4((v*2.-1.+of)/pj,-1.,0.)).xyz,W=cp+rd*z;bool ceu=D>.99995;float nau=!ceu&&C.a>.975&&C.a<.992?1.:0.;
// onde o giz risca: chão, parede ou céu, sempre preso no mundo para não escorregar com a câmera
vec2 q;float e;vec3 n=normalize(rd);if(ceu){q=vec2(atan(n.z,n.x),asin(clamp(n.y,-1.,1.)))*.5;e=log2(256.*px.y/pj.y);}
else{vec3 Q=(nb>.5&&(W.y>-.75||nau>.5)&&distance(W.xz,nc.xy)<nc.z)?(nm*vec4(W,1.)).xyz:W;vec3 N=abs(cross(dFdx(Q),dFdy(Q)));q=N.y>N.x*.8&&N.y>N.z*.8?Q.xz:N.x>N.z?Q.zy:Q.xy;e=log2(256.*z*px.y*2./pj.y);}
float f=floor(e),k0=exp2(-f);vec4 g=mix(texture2D(nr,q*k0),texture2D(nr,q*k0*.5),e-f);
vec2 r=vec2(q.x*.82+q.y*.57,q.y*.82-q.x*.57);vec2 rs=vec2(r.x*.6,r.y*6.6);float s=mix(texture2D(nr,rs*k0).a,texture2D(nr,rs*k0*.5).a,e-f);float gf=mix(texture2D(nr,q*k0*2.7+.37).a,texture2D(nr,q*k0*1.35+.37).a,e-f);
vec3 k=C.rgb;float nuv=0.;
if(ceu){float y=dot(k,vec3(.3,.59,.11));k=max(vec3(0.),y+(k-y)*mix(1.6,1.2,nt));k=mix(k,k*vec3(.80,.90,1.16),(1.-nt)*smoothstep(-.05,.12,k.b-k.r));vec2 u=vec2(atan(n.z,n.x)/6.28318+t*.0004,asin(clamp(n.y,-1.,1.))/1.0472);if(u.y>0.&&u.y<1.){vec2 w=(g.rg-.5)*.0016;vec4 m=texture2D(nu,vec2(u.x,u.y)+w);nuv=smoothstep(.42,.58,m.r)*(1.-ch*.4);vec3 br=mix(vec3(1.),cb,.35)*mix(1.,.13,nt);k=mix(k,mix(br,mix(k,br,.62),smoothstep(.45,.6,m.g/max(m.r,.01))),nuv);}}
k=srgb(k);
// contorno: salto de distância e troca de cor, falhado pelo grão
float L=0.;vec2 o=px*lw;vec2 wb=(g.rg-.5)*px*2.2;if(!ceu||n.y<.6){float a=0.,b=0.,mn=z,gr=C.a;vec4 A[4];for(int i=0;i<4;i++){vec2 u=v+wb+vec2(i<2?1.:-1.,i==0||i==2?1.:-1.)*o;float w=zv(texture2D(d,u).r);A[i]=vec4(texture2D(c,u).rgb,w);mn=min(mn,w);gr=min(gr,texture2D(c,u).a);}
float z0=min(z,1500.);a=abs(A[0].w+A[3].w-2.*z0)+abs(A[1].w+A[2].w-2.*z0);L=smoothstep(.045,.11,a/mn);b=length(sqrt(max(A[0].rgb,0.))-sqrt(max(A[3].rgb,0.)))+length(sqrt(max(A[1].rgb,0.))-sqrt(max(A[2].rgb,0.)));if(!ceu)L=max(L,smoothstep(.34,.62,b)*.6*smoothstep(60.,20.,z));L*=step(.7,gr);L*=mix(1.,.45,smoothstep(40.,220.,mn));}
L*=smoothstep(.20,.46,gf);
vec3 pap=vec3(.962,.940,.890)*(1.+(g.a-.5)*.05);pap=mix(pap,vec3(.13,.14,.21)*(1.+(g.a-.5)*.3),nt*.92);
// quanto deste pedaço já foi pintado
float m=ceu?pc:texture2D(mp,(W.xz+200.)/vec2(400.,640.)).r;if(!ceu&&(abs(W.x)>200.||W.z<-200.||W.z>440.))m=pc;
// chuva (31/12/2026, pedido do dono): o pingo bate, escorre fazendo um caminho e leva a cor; o rastro seca devagar e a cor volta. A casa nunca perde a cor toda
if(!ceu&&mo>.001&&C.a>.97&&z<70.){vec3 Wp=W,nn;if(nb>.5&&distance(W.xz,nc.xy)<nc.z)Wp=(nm*vec4(W,1.)).xyz;nn=normalize(cross(dFdx(Wp),dFdy(Wp)));float ny=abs(nn.y);if(ny<.94&&Wp.y>-6.){bool lx=abs(nn.x)*1.09>abs(nn.z);float u=lx?Wp.z:Wp.x+57.,lv=0.;
for(int i=0;i<3;i++){float fi=float(i),lg=i==0?.62:i==1?.37:.23,col=floor(u/lg+fi*.37),h1=hs1(vec2(col,fi*7.+floor((lx?Wp.x:Wp.z)*.22+.13)*.01+(lx?3.:0.))),Hc=2.6+h1*1.6,yy=Wp.y/Hc+h1*9.,cel=floor(yy),h2=hs1(vec2(col*1.7+cel*5.3,h1*31.)),T=15.+h2*13.,fa_=t/T+h2*17.,ci=floor(fa_),pp=fract(fa_)*T,h3=hs1(vec2(col+ci*3.1,cel*2.3+fi));
if(h3>.24+.5*mo)continue;float de=(1.-fract(yy))*Hc,ini=h3*3.2,q1=de-ini;if(q1<-.12)continue;float vel_=.75+.7*h2,cx=(col+.5-fi*.37+(h2-.5)*.45)*lg+sin(Wp.y*3.1+h1*40.)*.012+sin(Wp.y*8.3+h2*20.)*.005+(texture2D(nr,vec2(Wp.y*.21,h1*3.)).a-.5)*.05,ag=pp-max(q1,0.)/vel_,wd=(.0105+.0065*h2)*mix(1.15,.8,smoothstep(0.,5.,ag));
float dx=abs(u-cx),faz=smoothstep(0.,.05,ag)*(1.-smoothstep(3.5,10.5,ag)),fio=smoothstep(wd,wd*.55,dx)*step(0.,q1)*faz,gota=smoothstep(wd*1.75,wd*1.2,length(vec2(u-cx,(q1-pp*vel_)*.55)))*step(pp*vel_,Hc-ini),bat=smoothstep(wd*2.1,wd*1.5,length(vec2(u-cx,q1)))*(1.-smoothstep(1.5,6.,pp))*step(0.05,pp);
lv=max(lv,max(fio,max(gota,bat))*smoothstep(0.,.1,Hc-de));}
lv*=smoothstep(.0,.25,mo)*smoothstep(70.,38.,z)*smoothstep(.94,.80,ny);m*=1.-lv;}}
m=tu<0.?0.:max(m,tu);if(!ceu)m=max(m,smoothstep(2.6,1.6,distance(W,eu)*(tu<0.?1.25:1.)));
float bd=(ceu?texture2D(nr,vec2(r.x*.5,r.y*2.6)).a*.75+texture2D(nr,q*.35).a*.25:texture2D(nr,vec2(r.x*.017,r.y*.15)).a*.6+texture2D(nr,q*.03).a*.25+s*.15),p=m<.004?0.:smoothstep(bd-.03,bd+.05,m*1.1-.05);
// tinta: o papel aparece nas falhas do giz
// chão molhado, poças que crescem com a chuva e secam depois, e as rodinhas de cada pingo
if(!ceu&&po>.002&&C.a<.86&&z<90.&&W.y>-1.0){vec3 nn=normalize(cross(dFdx(W),dFdy(W)));float pl=smoothstep(.72,.90,abs(nn.y)),te=C.a>.72?1.:0.;k*=1.-.15*min(1.,po*1.6)*te;
float bz=texture2D(nr,W.xz*.019).a*.78+texture2D(nr,W.xz*.060+.3).a*.22,lim=mix(.27,.362,po),pc_=pl*te*smoothstep(lim+.006,lim-.006,bz)*smoothstep(90.,60.,z);
vec3 cp_=mix(vec3(.50,.66,.80),vec3(.16,.22,.40),nt),rf=vec3(texture2D(nr,vec2(W.x*.05+t*.004,W.z*.30)).a);cp_=mix(cp_,mix(vec3(.84,.92,.96),vec3(.30,.36,.56),nt),smoothstep(.54,.60,rf.x)*.75);
float an=0.;if(cr>.05&&z<34.)for(int i=0;i<2;i++){vec2 g2=W.xz/(i==0?.62:.44)+float(i)*.5,id=floor(g2);float h=hs1(id+float(i)*19.),ti=t*(1.25+h*.5)+h*9.,n2=floor(ti),f2=fract(ti),h4=hs1(id+n2*7.7);if(h4>.22+.6*cr)continue;vec2 cc=vec2(.28+.44*hs1(id+n2*3.1),.28+.44*hs1(id-n2*5.7));float dd=length(fract(g2)-cc)*(i==0?.62:.44),ra=mix(.02,.03+.12*max(pc_,.28),f2);an=max(an,smoothstep(.011+z*.0006,.003,abs(dd-ra))*(1.-f2)*mix(.45,1.,pc_));}
k=mix(k,cp_,pc_*.88);k=mix(k,mix(vec3(.97,.99,1.),vec3(.55,.62,.85),nt),an*smoothstep(34.,22.,z)*max(pc_,te*.75));L=max(L*(1.-pc_),pl*te*smoothstep(.011,.002,abs(bz-lim))*.62*step(.05,po)*smoothstep(60.,30.,z)*smoothstep(.2,.5,gf));}
float luz_=dot(k,vec3(.3,.59,.11));float cg=nau>.5?.5+(gf-.5)*.5:s*.5+gf*.5,pe=ceu?1.:smoothstep(1.,1.7,distance(W,eu)),fa=(1.-nau)*smoothstep(.46,.28,cg)*mix(.11,.38,smoothstep(.15,.6,luz_))*pe*(1.-ca*.6);vec3 tin=mix(k*(1.+(cg-.5)*.30*pe),pap,fa*mix(1.,.5,nt)*(1.-nuv*.6));float pt_=smoothstep(.17,.11,luz_)*(1.-smoothstep(.025,.06,max(k.r,max(k.g,k.b))-min(k.r,min(k.g,k.b))));tin=mix(tin,mix(mix(vec3(.10,.12,.30),k*.35,.35),vec3(.33,.325,.33),pt_),L*.86);
// papel: só o lápis, com risquinho onde tem sombra
float hs=smoothstep(.45,.62,abs(fract((r.y)*k0*30.)-.5)*2.)*smoothstep(.50,.30,luz_)*.28*smoothstep(.3,.5,g.a);vec3 lap=mix(pap,mix(vec3(.30,.31,.38),vec3(.62,.64,.74),nt),clamp(L*.8+(ceu?nuv*0.:hs),0.,1.));
// pela luneta, onde ainda não se passou aparece um borrão colorido: dá para ver que há alguém, sem nitidez
if(ln>.5&&!ceu&&p<.99){vec3 bl=vec3(0.);float a=g.a*6.;for(int i=0;i<14;i++){float t=float(i)*2.4+a,q=sqrt((float(i)+.5)/14.)*13.*lw;bl+=texture2D(c,v+vec2(cos(t),sin(t))*px*q).rgb;}bl=srgb(bl/14.);float y=dot(bl,vec3(.3,.59,.11));bl=mix(vec3(y),bl,.72);bl=mix(pap,bl,.80);lap=mix(bl,vec3(.30,.31,.38),L*.16);}
gl_FragColor=vec4(mix(lap,tin,p),1.);}`);
function pintaGiz(dt,cen,cam_=cam){if((gzT-=dt)<0){gzT=.5;marcaGiz()}andaGiz(dt);const v2=gzU.px.value;R.getDrawingBufferSize(v2);const w=v2.x,h=v2.y,k=w+'x'+h;if(GZ.k!==k){GZ.k=k;GZ.c?.depthTexture?.dispose();GZ.c?.dispose();GZ.c=alvoG(w,h,{type:THREE.UnsignedByteType,colorSpace:THREE.SRGBColorSpace,depthBuffer:true,depthTexture:new THREE.DepthTexture(w,h,THREE.UnsignedIntType),samples:GZ.s})}
 nuv.visible=false;estrelas.visible=luz>.05;const hd=domo.material.uniforms.hd;hd.value=0;R.setRenderTarget(GZ.c);R.clear();R.render(cen,cam_);nuv.visible=estrelas.visible=true;const e=cam_.projectionMatrix.elements,u=gzU;u.c.value=GZ.c.texture;u.d.value=GZ.c.depthTexture;v2.set(1/w,1/h);u.nf.value.set(cam_.near,cam_.far);u.pj.value.set(e[0],e[5]);u.of.value.set(e[8],e[9]);u.iv.value.copy(cam_.matrixWorld);u.cp.value.copy(cam_.position);u.eu.value.copy(eu.position).y+=.9;
 u.nb.value=S.bordo?1:0;if(S.bordo){u.nm.value.copy(nv.matrixWorld).invert();u.nc.value.set(S.nav.x,S.nav.z,C.oz*1.35)}gzA=min(1,gzA+dt*.22);u.ca.value=DEN?1:0;u.mo.value=DEN||SL||dnI||CRI||!rodando?0:CLV.mo||0;u.po.value=DEN||SL||dnI||CRI||!rodando?0:CLV.po||0;u.cr.value=CLV.r;u.ln.value=MI.L||LNT.on?1:0;u.tu.value=CRI?-1:DEN?1:!rodando?gzA*gzA*(3-2*gzA):0;gzV+=(cl(.52+gzP*7)-gzV)*min(1,dt*.6);u.pc.value=gzV;u.t.value=aguaU.t.value;u.nt.value=DEN||CRI?0:luz;u.ch.value=S.chuva>0?1:0;u.cb.value.copy(ceuU.b.value);u.lw.value=max(.8,h/620);roda_(pGZ,null);
 // confere uma vez se o aparelho desenhou mesmo; se não, tenta mais simples, e por fim volta para o visual antigo
 if(++GZ.n===4){const x=R.getContext(),b=new Uint8Array(4);let t=0;for(const [a,c] of [[.5,.5],[.2,.8],[.8,.8],[.3,.3],[.7,.2]]){x.readPixels(w*a|0,h*c|0,1,1,x.RGBA,x.UNSIGNED_BYTE,b);t+=b[0]+b[1]+b[2]}if(!t){GZ.n=0;GZ.k='';if(GZ.s)GZ.s=0;else{GF.modo='auto';ligaGiz(0);nivelG(GF.teto);txG()}}}}
// mapa: o que ainda não foi pintado aparece como papel
let gzC=null;function papelMapa(g,ox,oz,W,H,e){if(!gzC){gzC=document.createElement('canvas');gzC.width=GW;gzC.height=GH}const c=gzC.getContext('2d'),I=c.createImageData(GW,GH);for(let i=0;i<gzM.length;i++){I.data[i*4]=251;I.data[i*4+1]=245;I.data[i*4+2]=230;I.data[i*4+3]=(255-gzM[i])*.80}c.putImageData(I,0,0);g.imageSmoothingEnabled=true;const s=e*4;g.drawImage(gzC,W/2-(ox+200)*e,H/2-(oz+200)*e,GW*s,GH*s)}
function ligaGiz(v){v=!!v&&R.capabilities.isWebGL2;if(v===GF.giz)return;GF.giz=v;if(v)nivelG(0);marcaGiz();document.body.classList.toggle('giz',v);nuv.visible=true}
