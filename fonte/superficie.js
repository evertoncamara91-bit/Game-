// ===================== SUPERFÍCIES: mapa de normais, rugosidade, luz que atravessa, sombra suave, ar =====================
// GF.n = nível da imagem: 0 leve, 1 bonito, 2 máximo. Tudo que é caro só existe do 1 para cima (define RICO)
const lsG=(k,v)=>{try{return v===undefined?localStorage.getItem(k):localStorage.setItem(k,v)}catch(e){return null}};
const GF={modo:/debug/.test(location.hash)&&lsG('mare_img2')||'giz',n:0,teto:TOQUE?1:2,mats:[]};
{const x=R.getContext();GF.pode=R.capabilities.isWebGL2&&!!(x.getExtension('EXT_color_buffer_float')||x.getExtension('EXT_color_buffer_half_float'));const a=lsG('mare_imga');GF.n=!GF.pode?0:GF.modo==='giz'?0:GF.modo==='auto'?min(GF.teto,a===null?GF.teto:+a):+GF.modo}
// uma textura só, sem emenda: R e G = inclinação (mapa de normais), B = rugosidade, A = altura
const tNR=(()=>{const n=256,H=new Float32Array(n*n),h=(a,b)=>{const s=sin(a*127.1+b*311.7)*43758.5453;return s-floor(s)},v=(x,y,p)=>{const i=floor(x),j=floor(y),f=x-i,g=y-j,u=f*f*(3-2*f),w=g*g*(3-2*g),q=(a,b)=>h((a%p+p)%p+p*3.1,(b%p+p)%p+7.7);return lerp(lerp(q(i,j),q(i+1,j),u),lerp(q(i,j+1),q(i+1,j+1),u),w)};
  const O=[[8,.46],[16,.26],[33,.16],[67,.12]],B=new Float32Array(n*n);for(let j=0;j<n;j++)for(let i=0;i<n;i++){let s=0;for(const [p,a] of O)s+=v(i/n*p,j/n*p,p)*a;H[j*n+i]=s;B[j*n+i]=v(i/n*11+3,j/n*11,11)*.6+v(i/n*37,j/n*37+5,37)*.4}
  const d=new Uint8Array(n*n*4),at=(i,j)=>H[((j+n)%n)*n+(i+n)%n];for(let j=0;j<n;j++)for(let i=0;i<n;i++){const k=(j*n+i)*4;d[k]=cl(.5+(at(i+1,j)-at(i-1,j))*3.2)*255;d[k+1]=cl(.5+(at(i,j+1)-at(i,j-1))*3.2)*255;d[k+2]=cl(B[j*n+i])*255;d[k+3]=cl((H[j*n+i]-.5)*1.5+.5)*255}
  const t=new THREE.DataTexture(d,n,n);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.magFilter=THREE.LinearFilter;t.minFilter=THREE.LinearMipmapLinearFilter;t.generateMipmaps=true;t.needsUpdate=true;return t})();
const GMAR={value:0},NORMG=`
uniform sampler2D nr;varying vec3 vOP;
vec3 torta(vec3 N,vec2 dH,float fd){vec3 X=dFdx(-vViewPosition),Y=dFdy(-vViewPosition),A=cross(Y,N),B=cross(N,X);float D=dot(X,A)*fd;vec3 M=abs(D)*N-sign(D)*(dH.x*A+dH.y*B);float q=dot(M,M);return q>1e-16&&abs(D)>1e-9&&q<1e12?M*inversesqrt(q):N;}
`;
// o = {e: tamanho do desenho, a: força do relevo, b: brilho, l: luz que atravessa a folha, chao}
function rica(m,o){const k0=m.customProgramCacheKey(),f0=m.onBeforeCompile;m.defines={...m.defines};if(GF.n)m.defines.RICO='';GF.mats.push(m);
  m.onBeforeCompile=(s,r)=>{f0.call(m,s,r);s.uniforms.nr={value:tNR};s.uniforms.gmar=GMAR;const n=v=>(+v).toFixed(4);
    s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\n#ifdef RICO\nvarying vec3 vOP;\n#endif').replace('#include <project_vertex>','#ifdef RICO\nvOP=position;\n#endif\n#include <project_vertex>');
    s.fragmentShader=s.fragmentShader.replace('void main() {',`#ifdef RICO
${NORMG}uniform float gmar;
#endif
void main() {
float rug=.6,molh=0.;`).replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
${o.sn?'':`#ifdef RICO
{vec3 fn=abs(cross(dFdx(vOP),dFdy(vOP)));vec2 q=(fn.y>fn.x&&fn.y>fn.z?vOP.xz:fn.x>fn.z?vOP.zy:vOP.xy)*${n(o.e)};vec2 qx=dFdx(q),qy=dFdy(q);vec4 tx=texture2D(nr,q);float pt=1.-smoothstep(${o.chao?'26.,70.':'14.,40.'},vViewPosition.z);vec2 sl=tx.rg*2.-1.;
if(dot(qx,qx)<.04&&dot(qy,qy)<.04)normal=torta(normal,vec2(dot(sl,qx),dot(sl,qy))*${n(o.a/o.e)}*pt,faceDirection);rug=mix(.6,tx.b,pt);
${o.chao?'molh=smoothstep(.62,.06,vOP.y-gmar)*smoothstep(205.,214.,vOP.z);diffuseColor.rgb*=1.-.34*molh;rug=mix(rug,.05+.3*tx.b,molh);':''}}
#endif`}`).replace('#include <envmap_fragment>',`#if defined(RICO)&&NUM_DIR_LIGHTS>0
{vec3 Lz=directionalLights[0].direction,Vz=normalize(vViewPosition);float li=min(3.,dot(reflectedLight.directDiffuse,vec3(.333))/max(.03,dot(diffuseColor.rgb,vec3(.333))));float ex=mix(90.,6.,rug);
outgoingLight+=directionalLights[0].color*li*pow(max(dot(normal,normalize(Lz+Vz)),0.),ex)*(1.2-rug)*(${n(o.b*.6)}+molh*.1);
${o.l?`outgoingLight+=diffuseColor.rgb*directionalLights[0].color*${n(o.l)}*(pow(max(dot(-Lz,Vz),0.),5.)+.06*max(dot(-Lz,normal),0.));`:''}
// teto suave: nenhuma folha, areia ou parede passa de claro a estourado
float mx=max(outgoingLight.r,max(outgoingLight.g,outgoingLight.b));if(mx>.85)outgoingLight*=(.85+.22*(1.-exp((.85-mx)/.3)))/mx;}
#endif
#include <envmap_fragment>`)};
  m.customProgramCacheKey=()=>'rica'+JSON.stringify(o)+k0;return m}
rica(MAT,{e:.42,a:.05,b:.1});rica(MAT2,{e:.42,a:.04,b:.1});
// ar: a luz do sol se espalha na névoa (só onde há névoa e sol, então casa e provador não mudam)
{const C=THREE.ShaderChunk;const a='gl_FragColor.rgb = mix( gl_FragColor.rgb, fogColor, fogFactor );';if(!C.fog_fragment.includes(a))throw new Error('névoa');
 C.fog_fragment=C.fog_fragment.replace(a,`vec3 corN=fogColor;
#if NUM_DIR_LIGHTS > 0
{float ks=max(dot(normalize(-vViewPosition),directionalLights[0].direction),0.);corN+=directionalLights[0].color*(.035*pow(ks,4.)+.05*pow(ks,24.));fogFactor=clamp(fogFactor+.1*pow(ks,6.)*smoothstep(12.,90.,vFogDepth),0.,1.);}
#endif
gl_FragColor.rgb=mix(gl_FragColor.rgb,corN,fogFactor);`);
 // material sem luz não tem directionalLights: fica com a névoa simples
 for(const k of ['basic','points','sprite','dashed','depth','normal'])if(THREE.ShaderLib[k])THREE.ShaderLib[k].fragmentShader=THREE.ShaderLib[k].fragmentShader.replace('#include <fog_fragment>','#ifdef USE_FOG\nfloat fogFactor=smoothstep(fogNear,fogFar,vFogDepth);gl_FragColor.rgb=mix(gl_FragColor.rgb,fogColor,fogFactor);\n#endif');
 // sombra suave: perto de quem faz a sombra a borda é nítida, longe ela abre
 const p=C.shadowmap_pars_fragment,i=p.indexOf('#elif defined( SHADOWMAP_TYPE_PCF_SOFT )'),j=p.indexOf('#elif defined( SHADOWMAP_TYPE_VSM )',i);if(i<0||j<0)throw new Error('sombra');
 C.shadowmap_pars_fragment=p.slice(0,i)+`#elif defined( SHADOWMAP_TYPE_PCF_SOFT )
vec2 tz=1./shadowMapSize;float gi=6.2832*fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))));float bl=0.,nb=0.;
for(int i=0;i<5;i++){float a=gi+float(i)*2.4,r=sqrt((float(i)+.5)/5.)*5.;float d=unpackRGBAToDepth(texture2D(shadowMap,shadowCoord.xy+vec2(cos(a),sin(a))*r*tz));if(d<shadowCoord.z){bl+=d;nb+=1.;}}
if(nb<.5)shadow=1.;else{float pen=clamp(1.+(shadowCoord.z-bl/nb)*110.,1.1,4.6);shadow=0.;for(int i=0;i<9;i++){float a=gi+float(i)*2.4,r=sqrt((float(i)+.5)/9.)*pen;shadow+=texture2DShadowLerp(shadowMap,shadowMapSize,shadowCoord.xy+vec2(cos(a),sin(a))*r*tz,shadowCoord.z);}shadow/=9.;}
`+p.slice(j);
 C.shadowmap_pars_fragment=C.shadowmap_pars_fragment.replace('float getShadow(',`float texture2DShadowLerp(sampler2D m,vec2 s,vec2 uv,float z){vec2 t=1./s,f=fract(uv*s+.5),c=(floor(uv*s+.5)-.5)*t;float a=texture2DCompare(m,c,z),b=texture2DCompare(m,c+vec2(t.x,0.),z),d=texture2DCompare(m,c+vec2(0.,t.y),z),e=texture2DCompare(m,c+t,z);return mix(mix(a,b,f.x),mix(d,e,f.x),f.y);}
float getShadow(`)}
// água: ondinha fina, brilho e reflexo do que está em volta. RFX vem do imagem.js
const RFX={t:{value:null},m:{value:new THREE.Matrix4()},k:{value:0},ab:{value:new THREE.Color()},ac:{value:new THREE.Color()}};
// o sol na água não pode acender um triângulo inteiro: o brilho tem teto baixo
const CALMA='#include <lights_fragment_end>\nreflectedLight.directSpecular=.09*(1.-exp(-reflectedLight.directSpecular*2.));';
function ricaAgua(m){const k0=m.customProgramCacheKey(),f0=m.onBeforeCompile;m.defines={...m.defines};if(GF.n)m.defines.RICO='';GF.mats.push(m);
  m.onBeforeCompile=(s,r)=>{f0.call(m,s,r);Object.assign(s.uniforms,{nr:{value:tNR},rfT:RFX.t,rfM:RFX.m,rfK:RFX.k,rfA:RFX.ab,rfC:RFX.ac,ta:aguaU.t});
    s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\n#if defined(RICO)||defined(GIZA)\nvarying vec3 vOP;varying vec4 vRf;uniform mat4 rfM;\n#endif').replace('#include <project_vertex>','#if defined(RICO)||defined(GIZA)\nvOP=(modelMatrix*vec4(transformed,1.)).xyz;vRf=rfM*vec4(vOP,1.);\n#endif\n#include <project_vertex>');
    s.fragmentShader=s.fragmentShader.replace('void main() {',`#ifdef RICO
${NORMG}varying vec4 vRf;uniform sampler2D rfT;uniform float rfK,ta;uniform vec3 rfA,rfC;
#endif
#if defined(GIZA)&&!defined(RICO)
varying vec3 vOP;uniform sampler2D nr;uniform float ta;
#endif
void main() {
vec2 ond=vec2(0.);`).replace('#include <normal_fragment_maps>',`#ifdef RICO
{vec2 q=vOP.xz*.055+vec2(ta*.012,ta*.017),w=vOP.zx*.021-vec2(ta*.009,-ta*.007);ond=((texture2D(nr,q).rg*2.-1.)+(texture2D(nr,w).rg*2.-1.))*(1.-smoothstep(40.,190.,vViewPosition.z)*.75);
normal=torta(normal,vec2(dot(ond,dFdx(vOP.xz)),dot(ond,dFdy(vOP.xz)))*.13,faceDirection);}
#endif`).replace('#include <lights_fragment_end>',CALMA).replace('#include <envmap_fragment>',`#ifdef RICO
{vec3 Vz=normalize(vViewPosition),up=normalize((viewMatrix*vec4(0.,1.,0.,0.)).xyz);float nv=max(dot(normalize(mix(up,normal,.45)),Vz),0.),F=.04+.62*pow(1.-nv,4.);
vec3 ceu=mix(rfC,rfA,.35);vec2 uv=vRf.xy/vRf.w+ond*.028;vec4 rf=texture2D(rfT,clamp(uv,.002,.998));vec3 c=mix(ceu,min(rf.rgb,vec3(1.1)),rfK);outgoingLight=mix(outgoingLight,c,F);diffuseColor.a=mix(diffuseColor.a,1.,F);
#if NUM_DIR_LIGHTS>0
outgoingLight+=vec3(.12,.42,.36)*directionalLights[0].color*.1*pow(max(dot(-directionalLights[0].direction,Vz),0.),4.)*max(0.,1.-dot(normal,up))*4.;
#endif
}
#endif
#include <envmap_fragment>`)};
  m.customProgramCacheKey=()=>'ricaA'+k0;return m}
