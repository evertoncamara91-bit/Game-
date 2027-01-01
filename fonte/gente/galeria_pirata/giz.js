// Giz de cera do Maré Brava: o MESMO desenho do jogo (tirado de fonte/giz.js por script), para o preview sair igual
import * as THREE from 'three';
const {sin,cos,floor,sqrt}=Math,cl=v=>Math.min(1,Math.max(0,v)),lerp=(a,b,t)=>a+(b-a)*t;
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
outgoingLight=mix(som,a*mix(tS*(1.+.14*smoothstep(.62,.68,K)),vec3(1.1,.74,.40),nt),smoothstep(lk,lk+.07,K));
#endif
#else
outgoingLight=a;
#endif
outgoingLight+=totalEmissiveRadiance*.5;}
#endif
`+a+`
#ifdef GIZG
gl_FragColor.a=.5;
#endif
`}
const tNR=(()=>{const n=256,H=new Float32Array(n*n),h=(a,b)=>{const s=sin(a*127.1+b*311.7)*43758.5453;return s-floor(s)},v=(x,y,p)=>{const i=floor(x),j=floor(y),f=x-i,g=y-j,u=f*f*(3-2*f),w=g*g*(3-2*g),q=(a,b)=>h((a%p+p)%p+p*3.1,(b%p+p)%p+7.7);return lerp(lerp(q(i,j),q(i+1,j),u),lerp(q(i,j+1),q(i+1,j+1),u),w)};
  const O=[[8,.46],[16,.26],[33,.16],[67,.12]],B=new Float32Array(n*n);for(let j=0;j<n;j++)for(let i=0;i<n;i++){let s=0;for(const [p,a] of O)s+=v(i/n*p,j/n*p,p)*a;H[j*n+i]=s;B[j*n+i]=v(i/n*11+3,j/n*11,11)*.6+v(i/n*37,j/n*37+5,37)*.4}
  const d=new Uint8Array(n*n*4),at=(i,j)=>H[((j+n)%n)*n+(i+n)%n];for(let j=0;j<n;j++)for(let i=0;i<n;i++){const k=(j*n+i)*4;d[k]=cl(.5+(at(i+1,j)-at(i-1,j))*3.2)*255;d[k+1]=cl(.5+(at(i,j+1)-at(i,j-1))*3.2)*255;d[k+2]=cl(B[j*n+i])*255;d[k+3]=cl((H[j*n+i]-.5)*1.5+.5)*255}
  const t=new THREE.DataTexture(d,n,n);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.magFilter=THREE.LinearFilter;t.minFilter=THREE.LinearMipmapLinearFilter;t.generateMipmaps=true;t.needsUpdate=true;return t})();
const gzN=(()=>{const W=1536,H=384,c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d');g.fillStyle='#000';g.fillRect(0,0,W,H);let s=11;const r=()=>(s=s*16807%2147483647)/2147483647,bola=(x,y,q,f)=>{for(const d of [-W,0,W]){g.fillStyle=f;g.beginPath();g.arc(x+d,y,q,0,7);g.fill()}};
 for(let n=0;n<9;n++){const cx=(n+.2+r()*.6)*W/9,cy=H-26-r()*60,t=34+r()*62,B=[];for(let i=0;i<34;i++){const u=r(),v=(r()+r()+r())/1.5-1;B.push([cx+v*t*1.7*(1-.55*u),cy-u*t*1.05,t*(.14+.2*r())*(1.15-.5*u)])}B.sort((a,b)=>a[1]-b[1]);for(const [x,y,q] of B){bola(x,y,q,'#ffff00');bola(x-q*.12,y-q*.2,q*.9,'#ff0000')}}
 const t=new THREE.CanvasTexture(c);t.wrapS=THREE.RepeatWrapping;t.minFilter=THREE.LinearFilter;t.generateMipmaps=false;return t})();

const passe=(u,f)=>new THREE.ShaderMaterial({uniforms:u,depthTest:false,depthWrite:false,toneMapped:false,vertexShader:'varying vec2 v;void main(){v=position.xy*.5+.5;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:'varying vec2 v;\n'+f});
const zero=new THREE.DataTexture(new Uint8Array([0]),1,1,THREE.RedFormat);zero.needsUpdate=true;
const U={c:{value:null},d:{value:null},nr:{value:tNR},nu:{value:gzN},mp:{value:zero},px:{value:new THREE.Vector2()},nf:{value:new THREE.Vector2()},pj:{value:new THREE.Vector2()},of:{value:new THREE.Vector2()},iv:{value:new THREE.Matrix4()},cp:{value:new THREE.Vector3()},eu:{value:new THREE.Vector3()},pc:{value:1},tu:{value:1},t:{value:0},nt:{value:0},ch:{value:0},cb:{value:new THREE.Color()},lw:{value:1},nb:{value:0},ca:{value:0},nm:{value:new THREE.Matrix4()},nc:{value:new THREE.Vector3()}};
const pGZ=passe(U,`uniform sampler2D c,d,nr,nu,mp;uniform vec2 px,nf,pj,of;uniform mat4 iv;uniform vec3 cp,eu,cb;uniform float pc,tu,t,nt,ch,lw,nb,ca;uniform mat4 nm;uniform vec3 nc;
float zv(float d){return nf.x*nf.y/(nf.y-(nf.y-nf.x)*d);}
vec3 srgb(vec3 x){x=clamp(x,0.,1.);return mix(x*12.92,1.055*pow(max(x,vec3(1e-5)),vec3(1./2.4))-.055,step(vec3(.0031308),x));}
void main(){float D=texture2D(d,v).r,z=zv(D);vec4 C=texture2D(c,v);vec3 rd=(iv*vec4((v*2.-1.+of)/pj,-1.,0.)).xyz,W=cp+rd*z;bool ceu=D>.99995;
// onde o giz risca: chão, parede ou céu, sempre preso no mundo para não escorregar com a câmera
vec2 q;float e;vec3 n=normalize(rd);if(ceu){q=vec2(atan(n.z,n.x),asin(clamp(n.y,-1.,1.)))*.5;e=log2(256.*px.y/pj.y);}
else{vec3 Q=(nb>.5&&W.y>-.75&&distance(W.xz,nc.xy)<nc.z)?(nm*vec4(W,1.)).xyz:W;vec3 N=abs(cross(dFdx(Q),dFdy(Q)));q=N.y>N.x*.8&&N.y>N.z*.8?Q.xz:N.x>N.z?Q.zy:Q.xy;e=log2(256.*z*px.y*2./pj.y);}
float f=floor(e),k0=exp2(-f);vec4 g=mix(texture2D(nr,q*k0),texture2D(nr,q*k0*.5),e-f);
vec2 r=vec2(q.x*.82+q.y*.57,q.y*.82-q.x*.57);vec2 rs=vec2(r.x*.6,r.y*6.6);float s=mix(texture2D(nr,rs*k0).a,texture2D(nr,rs*k0*.5).a,e-f);float gf=mix(texture2D(nr,q*k0*2.7+.37).a,texture2D(nr,q*k0*1.35+.37).a,e-f);
vec3 k=C.rgb;float nuv=0.;
if(ceu){float y=dot(k,vec3(.3,.59,.11));k=max(vec3(0.),y+(k-y)*mix(1.6,1.2,nt));k=mix(k,k*vec3(.80,.90,1.16),(1.-nt)*smoothstep(-.05,.12,k.b-k.r));vec2 u=vec2(atan(n.z,n.x)/6.28318+t*.0004,asin(clamp(n.y,-1.,1.))/1.0472);if(u.y>0.&&u.y<1.){vec2 w=(g.rg-.5)*.0016;vec4 m=texture2D(nu,vec2(u.x,u.y)+w);nuv=smoothstep(.42,.58,m.r)*(1.-ch*.4);vec3 br=mix(vec3(1.),cb,.35)*mix(1.,.13,nt);k=mix(k,mix(br,mix(k,br,.62),smoothstep(.45,.6,m.g/max(m.r,.01))),nuv);}}
k=srgb(k);
// contorno: salto de distância e troca de cor, falhado pelo grão
float L=0.;vec2 o=px*lw;vec2 wb=(g.rg-.5)*px*2.2;if(!ceu||n.y<.6){float a=0.,b=0.,mn=z,gr=C.a;vec4 A[4];for(int i=0;i<4;i++){vec2 u=v+wb+vec2(i<2?1.:-1.,i==0||i==2?1.:-1.)*o;float w=zv(texture2D(d,u).r);A[i]=vec4(texture2D(c,u).rgb,w);mn=min(mn,w);gr=min(gr,texture2D(c,u).a);}
float z0=min(z,1500.);a=abs(A[0].w+A[3].w-2.*z0)+abs(A[1].w+A[2].w-2.*z0);L=smoothstep(.045,.11,a/mn);b=length(sqrt(max(A[0].rgb,0.))-sqrt(max(A[3].rgb,0.)))+length(sqrt(max(A[1].rgb,0.))-sqrt(max(A[2].rgb,0.)));if(!ceu)L=max(L,smoothstep(.34,.62,b)*.6*smoothstep(60.,20.,z));L*=step(.93,gr);L*=mix(1.,.45,smoothstep(40.,220.,mn));}
L*=smoothstep(.20,.46,gf);
vec3 pap=vec3(.962,.940,.890)*(1.+(g.a-.5)*.05);pap=mix(pap,vec3(.13,.14,.21)*(1.+(g.a-.5)*.3),nt*.92);
// quanto deste pedaço já foi pintado
float m=ceu?pc:texture2D(mp,(W.xz+200.)/vec2(400.,640.)).r;if(!ceu&&(abs(W.x)>200.||W.z<-200.||W.z>440.))m=pc;m=tu<0.?0.:max(m,tu);if(!ceu)m=max(m,smoothstep(2.6,1.6,distance(W,eu)*(tu<0.?1.25:1.)));
float bd=(ceu?texture2D(nr,vec2(r.x*.5,r.y*2.6)).a*.75+texture2D(nr,q*.35).a*.25:texture2D(nr,vec2(r.x*.017,r.y*.15)).a*.6+texture2D(nr,q*.03).a*.25+s*.15),p=m<.004?0.:smoothstep(bd-.03,bd+.05,m*1.1-.05);
// tinta: o papel aparece nas falhas do giz
float luz_=dot(k,vec3(.3,.59,.11));float cg=s*.5+gf*.5,pe=ceu?1.:smoothstep(1.,1.7,distance(W,eu)),fa=smoothstep(.46,.28,cg)*mix(.11,.38,smoothstep(.15,.6,luz_))*pe*(1.-ca*.6);vec3 tin=mix(k*(1.+(cg-.5)*.30*pe),pap,fa*mix(1.,.5,nt)*(1.-nuv*.6));tin=mix(tin,mix(vec3(.10,.12,.30),k*.35,.35),L*.86);
// papel: só o lápis, com risquinho onde tem sombra
float hs=smoothstep(.45,.62,abs(fract((r.y)*k0*30.)-.5)*2.)*smoothstep(.50,.30,luz_)*.28*smoothstep(.3,.5,g.a);vec3 lap=mix(pap,mix(vec3(.30,.31,.38),vec3(.62,.64,.74),nt),clamp(L*.8+(ceu?nuv*0.:hs),0.,1.));
gl_FragColor=vec4(mix(lap,tin,p),1.);}`);
const camP=new THREE.Camera,cenP=new THREE.Scene,tri=new THREE.Mesh(new THREE.BufferGeometry().setAttribute('position',new THREE.BufferAttribute(new Float32Array([-1,-1,0,3,-1,0,-1,3,0]),3)),pGZ);tri.frustumCulled=false;cenP.add(tri);
export const material=(o={})=>{const m=new THREE.MeshLambertMaterial({vertexColors:true,flatShading:true,...o});m.defines={...m.defines,GIZ:''};return m};
export const agua=t=>{const m=new THREE.MeshLambertMaterial({color:'#2f8fb0'});m.defines={GIZ:'',GIZA:''};m.onBeforeCompile=s=>{s.uniforms.nr={value:tNR};s.uniforms.ta=t;s.vertexShader='varying vec3 vOP;\n'+s.vertexShader.replace('#include <project_vertex>','vOP=(modelMatrix*vec4(transformed,1.)).xyz;\n#include <project_vertex>');s.fragmentShader='varying vec3 vOP;uniform sampler2D nr;uniform float ta;\n'+s.fragmentShader};return m};
export const ceu=()=>{const u={a:{value:new THREE.Color('#3d97d6')},b:{value:new THREE.Color('#c4e4ee')},s:{value:new THREE.Vector3(.5,.6,.4).normalize()},sc:{value:new THREE.Color('#fff2c4')}};U.cb.value=u.b.value;const m=new THREE.Mesh(new THREE.SphereGeometry(400,24,14),new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,uniforms:u,vertexShader:'varying vec3 d;void main(){d=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'uniform vec3 a;uniform vec3 b;uniform vec3 s;uniform vec3 sc;varying vec3 d;void main(){vec3 n=normalize(d);vec3 c=mix(b,a,smoothstep(.0,.55,n.y));float k=max(dot(n,s),0.);c+=sc*(smoothstep(.9985,.9992,k)*.9+pow(k,18.)*.22);gl_FragColor=vec4(c,1.);\n#include <colorspace_fragment>\n}'}));m.renderOrder=-1;m.u=u;m.frustumCulled=false;return m};
let alvo=null,ch='';const v2=new THREE.Vector2;
// cor: 1 = mundo pintado; 0 = papel branco, só com cor em volta do personagem
export function desenha(R,cena,cam,eu,cor,t,noite=0){R.getDrawingBufferSize(v2);const w=v2.x,h=v2.y;if(ch!==w+'x'+h){ch=w+'x'+h;alvo?.depthTexture?.dispose();alvo?.dispose();alvo=new THREE.WebGLRenderTarget(w,h,{type:THREE.UnsignedByteType,colorSpace:THREE.SRGBColorSpace,minFilter:THREE.LinearFilter,magFilter:THREE.LinearFilter,depthTexture:new THREE.DepthTexture(w,h,THREE.UnsignedIntType),samples:2})}
 R.setRenderTarget(alvo);R.clear();R.render(cena,cam);const e=cam.projectionMatrix.elements;U.c.value=alvo.texture;U.d.value=alvo.depthTexture;U.px.value.set(1/w,1/h);U.nf.value.set(cam.near,cam.far);U.pj.value.set(e[0],e[5]);U.of.value.set(e[8],e[9]);U.iv.value.copy(cam.matrixWorld);U.cp.value.copy(cam.position);U.eu.value.copy(eu);U.tu.value=cor;U.pc.value=Math.max(.35,cor);U.t.value=t;U.nt.value=noite;U.lw.value=Math.max(.8,h/620);R.setRenderTarget(null);R.render(cenP,camP)}
