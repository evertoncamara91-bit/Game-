// A arena: uma casa de banho afundada, tomada por piratas. Medidas em metros; meio da arena em (0,0), aquecimento em (0,60).
import * as THREE from 'three';import {agua} from './giz.js';
export const A={x:15,z:21},Q={x:7,z:7,cz:60},PI_={x:6.5,z:10.5},NIV=-.12,TR={y:1.15,a:3.4,b:8.6,p:7.4,ang:0,v:0};
export const SOL=[];// caixas que param gente e bala: x0,x1,y0,y1,z0,z1
const c3=new THREE.Color,V=(...a)=>a,H=6.6;
export const naPi=(x,z)=>Math.abs(x)<PI_.x&&Math.abs(z)<PI_.z;
// rasa do lado do navio, funda do lado do trampolim: os dois times pegam a mesma água
const fundo=x=>{const t=Math.min(1,Math.max(0,(x+3)/5));return -1.05-1.95*t*t*(3-2*t)};
// tábua do trampolim, que enverga
export const tabua=x=>TR.y+(x<TR.p?(x-TR.p)*Math.sin(TR.ang):0);
export const naTr=(x,z,y)=>Math.abs(z)<.46&&x>TR.a&&x<TR.b&&y>.55;
export const chao=(x,z,y=0)=>{if(z>40)return 0;if(naTr(x,z,y))return tabua(x);if(Math.abs(z)<.46&&x>=TR.b&&x<10.4)return TR.y*Math.ceil((10.4-x)/.36)/5;return naPi(x,z)?fundo(x):0};
export function monta(cena,GIZ,GEO,poe){
 let P=[],C=[];const q=(a,b,c,d,cor)=>{c3.set(cor);for(const v of[a,b,c,a,c,d]){P.push(...v);C.push(c3.r,c3.g,c3.b)}},fecha=(s=true)=>{const g=new THREE.BufferGeometry;g.setAttribute('position',new THREE.BufferAttribute(new Float32Array(P),3));g.setAttribute('color',new THREE.BufferAttribute(new Float32Array(C),3));g.computeVertexNormals();P=[];C=[];const m=new THREE.Mesh(g,GIZ);m.receiveShadow=true;m.castShadow=s;cena.add(m);return m};
 const cubo=(x0,x1,y0,y1,z0,z1,cor,top=cor)=>{q(V(x0,y1,z0),V(x0,y1,z1),V(x1,y1,z1),V(x1,y1,z0),top);q(V(x0,y0,z1),V(x1,y0,z1),V(x1,y1,z1),V(x0,y1,z1),cor);q(V(x1,y0,z0),V(x0,y0,z0),V(x0,y1,z0),V(x1,y1,z0),cor);q(V(x1,y0,z1),V(x1,y0,z0),V(x1,y1,z0),V(x1,y1,z1),cor);q(V(x0,y0,z0),V(x0,y0,z1),V(x0,y1,z1),V(x0,y1,z0),cor)};
 const h=(a,b)=>{const s=Math.sin(a*127.1+b*311.7)*43758.5;return s-Math.floor(s)};
 // piso de lajota gasta e azulejo azul com flor
 const LAJ=['#e3c79a','#dcbd8c','#e8cfa6','#d6b382'],piso=(x0,x1,z0,z1,y,p=1)=>{for(let x=x0;x<x1-.01;x+=p)for(let z=z0;z<z1-.01;z+=p){const X=Math.min(x1,x+p),Z=Math.min(z1,z+p),Y=typeof y==='function'?y:()=>y;q(V(x,Y(x,z),z),V(x,Y(x,Z),Z),V(X,Y(X,Z),Z),V(X,Y(X,z),z),LAJ[h(x+3,z)*4|0])}};
 const AZ=['#f4efe0','#eee6d2','#f7f3e8'],AZU=['#2f62a8','#3a72b8','#27559a'];
 // azulejo em um plano: o = canto, u e v = lados, n = normal
 const azul=(o,u,v,nu,nv,n)=>{const at=(a,b,e=0)=>o.map((c,i)=>c+u[i]*a/nu+v[i]*b/nv+n[i]*e);for(let i=0;i<nu;i++)for(let j=0;j<nv;j++){const r=h(i*3+o[0],j+o[2]+n[0]*7);q(at(i,j),at(i+1,j),at(i+1,j+1),at(i,j+1),r>.95?'#c9b48c':AZ[r*3|0]);if(r<.93)q(at(i+.5,j+.12,.008),at(i+.88,j+.5,.008),at(i+.5,j+.88,.008),at(i+.12,j+.5,.008),AZU[(i+j)%3])}};
 const MAD=['#8a5a32','#7a4c28','#96653a'];
 // ---- piso, com a piscina no meio
 const px=PI_.x,pz=PI_.z;piso(-15,-px-.3,-21,21,0);piso(px+.3,15,-21,21,0);piso(-px-.3,px+.3,-21,-pz-.3,0);piso(-px-.3,px+.3,pz+.3,21,0);
 for(let i=0;i<20;i++){const x0=-px+i*.65,x1=x0+.65,y0=fundo(x0),y1=fundo(x1);for(let j=0;j<28;j++){const z0=-pz+j*.75,r=h(i,j),f=[-4.5,0,4.5].some(c=>Math.abs(z0+.375-c)<.38);q(V(x0,y0,z0),V(x0,y0,z0+.75),V(x1,y1,z0+.75),V(x1,y1,z0),f?AZU[1]:AZ[r*3|0]);if(!f&&r<.9)q(V(x0+.325,(y0+y1)/2+.01,z0+.14),V(x0+.1,y0+.01+(y1-y0)*.15,z0+.375),V(x0+.325,(y0+y1)/2+.01,z0+.61),V(x1-.1,y1+.01-(y1-y0)*.15,z0+.375),AZU[(i+j)%3])}for(const s of[-1,1])for(let k=0;k<4;k++)q(V(x0,y0*k/4,pz*s),V(x1,y1*k/4,pz*s),V(x1,y1*(k+1)/4,pz*s),V(x0,y0*(k+1)/4,pz*s),(i+k)%2?AZ[0]:AZU[k%3])}
 azul([-px,fundo(-px),-pz],[0,0,pz*2],[0,-fundo(-px),0],28,2,[1,0,0]);azul([px,fundo(px),-pz],[0,0,pz*2],[0,-fundo(px),0],28,4,[-1,0,0]);
 for(const s of[-1,1]){cubo(s>0?px:-px-.34,s>0?px+.34:-px,-.02,.06,-pz-.34,pz+.34,'#f4ecd8');cubo(-px,px,-.02,.06,s>0?pz:-pz-.34,s>0?pz+.34:-pz,'#f4ecd8');for(const x of[-4.5,4.5])for(const d of[-.24,.24]){const w=.03,z=pz*s;cubo(x+d-w,x+d+w,-1,.95,z-(s>0?.1:-.04),z-(s>0?.04:-.1),'#5a5f66');cubo(x+d-w,x+d+w,.9,.95,s>0?z-.1:z-.5,s>0?z+.5:z+.1,'#5a5f66')}for(const x of[-4.5,4.5])for(let k=0;k<4;k++)cubo(x-.24,x+.24,-.85+k*.28,-.81+k*.28,pz*s-.11,pz*s-.03,'#5a5f66')}
 // ---- paredes de fora: altas, claras. Faixa de azulejo embaixo
 const parede=(X,Z,cz,H)=>{for(const s of[-1,1]){const n=Z*2/.75|0,m=X*2/.75|0;azul([X*s,0,cz-Z],[0,0,Z*2],[0,1.5,0],n,2,[-s,0,0]);azul([-X,0,cz+Z*s],[X*2,0,0],[0,1.5,0],m,2,[0,0,-s]);const cal=(i)=>['#f0dfc0','#ead6b2','#f3e5ca'][i%3];for(let i=0;i<Z*2/4;i++)q(V(X*s,1.5,cz-Z+i*4),V(X*s,1.5,Math.min(cz+Z,cz-Z+i*4+4)),V(X*s,H,Math.min(cz+Z,cz-Z+i*4+4)),V(X*s,H,cz-Z+i*4),cal(i));for(let i=0;i<X*2/4;i++)q(V(-X+i*4,1.5,cz+Z*s),V(Math.min(X,-X+i*4+4),1.5,cz+Z*s),V(Math.min(X,-X+i*4+4),H,cz+Z*s),V(-X+i*4,H,cz+Z*s),cal(i+1));cubo(s>0?X-.12:-X,s>0?X:-X+.12,1.5,1.66,cz-Z,cz+Z,MAD[0]);cubo(-X,X,1.5,1.66,s>0?cz+Z-.12:cz-Z,s>0?cz+Z:cz-Z+.12,MAD[0]);cubo(s>0?X-.3:-X-.3,s>0?X+.3:-X+.3,H,H+.3,cz-Z-.3,cz+Z+.3,MAD[1]);cubo(-X,X,H,H+.3,cz+Z*s-.3,cz+Z*s+.3,MAD[1])}};
 parede(A.x,A.z,0,H);parede(Q.x,Q.z,Q.cz,4.4);piso(-7,7,53,67,0);
 for(const z of[-14,-7,0,7,14])for(const s of[-1,1]){if(z===0&&s<0)continue;cubo(s*15-(s>0?.34:0),s*15+(s<0?.34:0),0,H,z-.2,z+.2,MAD[1])}
 // janelões altos de tábua e céu
 for(const s of[-1,1])for(const z of[-10.5,-3.5,3.5,10.5]){if(s<0&&Math.abs(z)<4)continue;const x=s*14.94;q(V(x,3,z-1.7),V(x,3,z+1.7),V(x,5.6,z+1.7),V(x,5.6,z-1.7),'#a9dcec');for(const d of[-1.7,-.57,.57,1.7])cubo(x-.07,x+.07,2.95,5.65,z+d-.06,z+d+.06,MAD[0]);for(const y of[2.95,4.25,5.55])cubo(x-.07,x+.07,y,y+.12,z-1.76,z+1.76,MAD[0])}
 // proa do navio que furou a parede
 {const N=8,lar=t=>2.5*Math.sqrt(Math.max(0,1-t**1.7)),bx=t=>-15+t*6.4,yb=t=>3.15+t*t*1.3,yt=t=>5.2+t*.5,pt=(t,k,s)=>[bx(t),yb(t)+(yt(t)-yb(t))*k,s*lar(t)*(.25+.75*Math.sqrt(k))];for(let i=0;i<N;i++){const t=i/N,u=(i+1)/N;for(const s of[-1,1])for(let k=0;k<5;k++)q(pt(t,k/5,s),pt(u,k/5,s),pt(u,(k+1)/5,s),pt(t,(k+1)/5,s),k===4?'#c23a2e':k===3?'#e2b84f':MAD[(k+i%2)%3]);q(pt(t,1,-1),pt(u,1,-1),pt(u,1,1),pt(t,1,1),MAD[2]);q(pt(t,0,-1),pt(u,0,-1),pt(u,0,1),pt(t,0,1),MAD[1])}cubo(-9.6,-5.2,5.5,5.7,-.1,.1,MAD[0]);for(let i=0;i<9;i++){const a=i/9*6.28,b=a+.5;cubo(-15,-14.75,4.2+Math.sin(a)*1.9-.25,4.2+Math.sin(a)*1.9+.35,Math.cos(a)*3-.4,Math.cos(a)*3+.4,'#b7a27c')}cubo(-5.6,-5.57,4.4,5.5,-.015,.015,'#c9a66b')}
 const casa=fecha();
 // ---- telhado com claraboia aberta em cima da piscina
 const tab=(x0,x1,z0,z1)=>{for(let x=x0;x<x1-.01;x+=.75)q(V(x,H+.02,z0),V(Math.min(x1,x+.75),H+.02,z0),V(Math.min(x1,x+.75),H+.02,z1),V(x,H+.02,z1),MAD[h(x,z0)*3|0])};tab(-15,-6.8,-21,21);tab(6.8,15,-21,21);tab(-6.8,6.8,-21,-11);tab(-6.8,6.8,11,21);
 for(const z of[-11,-5.5,0,5.5,11])cubo(-15,15,H-.32,H,z-.15,z+.15,MAD[2]);for(const x of[-6.8,0,6.8])cubo(x-.12,x+.12,H-.26,H+.04,-11,11,MAD[0]);
 for(const[z,x,l,c]of[[-11,-4,2.2,'#c23a2e'],[-11,3.6,1.7,'#e9dcc0'],[11,4,2.2,'#c23a2e'],[11,-3.6,1.7,'#e9dcc0']])for(let i=0;i<4;i++){const a=x-1.5+i*.75,y=H-.3-l*(.4+.3*h(x,i));q(V(a,H-.3,z),V(a+.75,H-.3,z),V(a+.75,y-.25*h(i,x),z+.12),V(a,y,z+.05),i%2?c:'#f6eeda')}
 const teto=fecha(false);teto.receiveShadow=false;
 // ---- coisas que param gente e bala. As altas viram risco de lápis quando ficam entre a câmera e você
 const bloco=(x0,x1,y0,y1,z0,z1,faz)=>{const s={x0,x1,y0,y1,z0,z1};SOL.push(s);if(!faz)return s;faz();s.m=fecha();if(y1-y0>1.5){const e=.011,X=[x0,x1],Y=[y0,y1],Z=[z0,z1],K='#23305e';for(const a of X)for(const b of Z)cubo(a-e,a+e,y0,y1,b-e,b+e,K);for(const a of Y){for(const b of Z)cubo(x0,x1,a-e,a+e,b-e,b+e,K);for(const b of X)cubo(b-e,b+e,a-e,a+e,z0,z1,K)}s.f=fecha(false);s.f.receiveShadow=false;s.f.visible=false}return s};
 const coluna=(x,z)=>bloco(x-.45,x+.45,0,H,z-.45,z+.45,()=>{cubo(x-.45,x+.45,0,.45,z-.45,z+.45,'#3a72b8','#f4ecd8');cubo(x-.34,x+.34,.45,H-.5,z-.34,z+.34,'#f3e7cf');cubo(x-.35,x+.35,1.4,1.6,z-.35,z+.35,'#c23a2e');cubo(x-.45,x+.45,H-.5,H-.02,z-.45,z+.45,'#8a5a32')});
 for(const x of[-9.4,9.4])for(const z of[-8.4,8.4])coluna(x,z);
 // parede inteira, do chão ao teto, com azulejo embaixo
 const muro=(x0,x1,z0,z1,y0=0)=>bloco(x0,x1,y0,H,z0,z1,()=>{if(y0){cubo(x0,x1,y0,H-.02,z0,z1,'#f0dfc0');cubo(x0,x1,y0-.14,y0+.06,z0-.05,z1+.05,MAD[0]);return}cubo(x0,x1,0,H-.02,z0,z1,'#f0dfc0');const X=x1-x0,Z=z1-z0,n=Math.max(1,Math.round(X/.75)),m=Math.max(1,Math.round(Z/.75));azul([x0,0,z0-.01],[X,0,0],[0,1.5,0],n,2,[0,0,-1]);azul([x0,0,z1+.01],[X,0,0],[0,1.5,0],n,2,[0,0,1]);azul([x0-.01,0,z0],[0,0,Z],[0,1.5,0],m,2,[-1,0,0]);azul([x1+.01,0,z0],[0,0,Z],[0,1.5,0],m,2,[1,0,0]);cubo(x0-.04,x1+.04,1.5,1.64,z0-.04,z1+.04,MAD[0])});
 // vestiário de cada time: parede inteira com três passagens largas
 for(const s of[-1,1]){const a=14*s-.22,b=14*s+.22;for(const[x0,x1]of[[-15,-12],[-8.6,-2],[2,8.6],[12,15]])muro(x0,x1,a,b);for(const[x0,x1]of[[-12,-8.6],[-2,2],[8.6,12]])muro(x0,x1,a,b,3.1)}
 // duas paredes nos corredores, para ninguém ver de ponta a ponta
 muro(-15,-11.2,-.22,.22);muro(12.2,15,-.22,.22);
 // pilhas de carga, mais altas que gente
 const caixa=(x,z,l,H)=>bloco(x-l/2,x+l/2,0,H,z-l/2,z+l/2,()=>{for(let y=0,k=0;y<H-.1;y+=H/2,k++){const d=k?.05:0,t=H/2;cubo(x-l/2+d,x+l/2-d,y,y+t,z-l/2+d,z+l/2-d,'#a8723f','#b98347');for(const e of[.0,t-.11])cubo(x-l/2+d-.03,x+l/2-d+.03,y+e,y+e+.11,z-l/2+d-.03,z+l/2-d+.03,'#7a4a28')}});
 caixa(-12.9,7.2,1.3,2.3);caixa(-12.9,-7.2,1.3,2.3);caixa(12.9,7.2,1.3,2.3);caixa(12.9,-7.2,1.3,2.3);caixa(0,12.95,1.2,2.2);caixa(0,-12.95,1.2,2.2);caixa(-8.95,3.2,1.1,2.1);caixa(-8.95,-3.2,1.1,2.1);
 for(const[x,z]of[[-14.2,20.2],[14.2,-20.2],[14.2,20.2],[-14.2,-20.2]]){poe('barril',x,0,z,x);bloco(x-.4,x+.4,0,1,z-.4,z+.4)}
 for(const s of[-1,1]){poe('bancoj',-5.4,0,20.4*s,0);bloco(-6.3,-4.5,0,.6,20.4*s-.3,20.4*s+.3);poe('bancoj',5.4,0,20.4*s,0);bloco(4.5,6.3,0,.6,20.4*s-.3,20.4*s+.3);poe('bandeiras',0,5.2,20.8*s,0,1.6);for(const x of[-10.3,10.3])poe('lampiao',x,0,20.5*s)}
 poe('ancora',14.72,1.9,0,Math.PI/2,1.1);
 // ---- trampolim: base, escada e a tábua que enverga
 cubo(7.2,8.6,0,TR.y-.1,-.4,.4,'#8a5a32');for(let i=0;i<5;i++)cubo(8.6+i*.36,8.96+i*.36,0,TR.y*(5-i)/5,-.46,.46,MAD[i%3],'#e2b84f');for(const s of[-1,1]){cubo(7.3,7.36,TR.y,TR.y+.8,s*.5-.03,s*.5+.03,'#5a5f66');cubo(8.5,8.56,TR.y,TR.y+.8,s*.5-.03,s*.5+.03,'#5a5f66');cubo(7.3,8.56,TR.y+.76,TR.y+.82,s*.5-.03,s*.5+.03,'#5a5f66')}fecha();SOL.push({x0:7.2,x1:8.6,y0:0,y1:TR.y-.15,z0:-.4,z1:.4});
 for(let i=0;i<10;i++){const a=TR.a+i*.52;cubo(a,a+.52,-.07,0,-.42,.42,'#c23a2e',i%2?'#f4ecd8':'#e9dcc0')}const tr=fecha(),tp=tr.geometry.attributes.position,t0=tp.array.slice();
 const enverga=()=>{for(let i=0;i<tp.count;i++){const x=t0[i*3];tp.setY(i,t0[i*3+1]+tabua(x))}tp.needsUpdate=true};enverga();
 // ---- sala de aquecimento
 for(const[x,z,r]of[[-3.2,53.35,0],[0,53.35,0],[3.2,53.35,0]]){const m=poe('alvomad',x,0,z,0);m.userData.alvo=1;bloco(x-.55,x+.55,0,1.7,z-.12,z+.1)}
 for(const[x,z]of[[-6.2,54],[6.2,54],[-6.3,66.2]]){poe('barril',x,0,z,x);bloco(x-.4,x+.4,0,1,z-.4,z+.4)}poe('bancoj',-6.4,0,60,Math.PI/2);bloco(-6.8,-6,0,.6,59,61);poe('bandeiras',0,3.6,53.2,0,1.5);poe('lampiao',6.4,0,66.3);
 {const porta=['#7a4c28','#8a5a32'];for(let i=0;i<6;i++)cubo(-1.2+i*.4,-.82+i*.4,0,2.7,66.85,66.95,porta[i%2]);cubo(-1.45,1.45,2.7,3,66.8,67,'#5d3719');cubo(-1.45,-1.2,0,2.7,66.8,67,'#5d3719');cubo(1.2,1.45,0,2.7,66.8,67,'#5d3719');cubo(.7,.85,1.2,1.35,66.78,66.85,'#e2b84f');fecha()}
 for(let i=0;i<8;i++){const a=i/8*6.28;poe('pedrao',Math.sin(a)*30,-1,60+Math.cos(a)*30,a*2,2+h(i,1))}
 const tA={value:0},g=new THREE.PlaneGeometry(px*2,pz*2);g.rotateX(-Math.PI/2);const ma=agua(tA);ma.side=THREE.DoubleSide;ma.transparent=true;ma.opacity=.72;ma.depthWrite=false;const ag=new THREE.Mesh(g,ma);ag.position.set(0,NIV,0);ag.receiveShadow=true;cena.add(ag);return{ag,tA,casa,teto,enverga}}
