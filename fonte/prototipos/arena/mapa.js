// A arena: uma casa de banho afundada, tomada por piratas. Medidas em metros; meio da arena em (0,0), aquecimento em (0,60).
import * as THREE from 'three';import {agua} from './giz.js';
export const A={x:15,z:20},Q={x:7,z:7,cz:60},FUNDO=-1.1,PISC=[[-10,-2.4],[2.4,10]],PZ=9;
export const SOL=[];// caixas que param gente e bala: x0,x1,y0,y1,z0,z1
const c3=new THREE.Color,V=(...a)=>a;
export const chao=(x,z)=>{if(z>40)return 0;const az=Math.abs(z),ax=Math.abs(x);if(ax<=1.9){if(az<=3.4)return .6;if(az<=5.6)return .6*(5.6-az)/2.2;return 0}if(ax>2.4&&ax<10&&az<PZ)return az>PZ-2.4?FUNDO*(PZ-az)/2.4:FUNDO;return 0};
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
 // ---- piso da arena, com os dois tanques abertos
 piso(-15,-10,-20,20,0);piso(10,15,-20,20,0);piso(-10,10,-20,-9,0);piso(-10,10,9,20,0);piso(-2.4,2.4,-9,9,(x,z)=>0);
 for(const[a,b]of PISC){azul([a,FUNDO,-6.6],[b-a,0,0],[0,0,13.2],10,17,[0,1,0]);for(const s of[-1,1]){const z=9*s,z2=6.6*s;for(let i=0;i<5;i++){const t0=i/5,t1=(i+1)/5,za=z+(z2-z)*t0,zb=z+(z2-z)*t1,y0=FUNDO*t0,y1=FUNDO*t1;q(V(a,y1,za),V(b,y1,za),V(b,y1,zb),V(a,y1,zb),i%2?'#f0e8d6':'#e2d6bd');q(V(a,y0,za),V(b,y0,za),V(b,y1,za),V(a,y1,za),'#3a72b8')}}azul([a,FUNDO,-9],[0,0,18],[0,-FUNDO,0],24,2,[1,0,0]);azul([b,FUNDO,-9],[0,0,18],[0,-FUNDO,0],24,2,[-1,0,0]);for(const x of[a,b])cubo(x-.16,x+.16,0,.07,-9,9,'#f4ecd8')}
 // ilha do meio: um convés velho, um palmo acima de tudo
 for(let i=0;i<13;i++){const x=-1.9+i*3.8/13;cubo(x,x+.27,0,.6,-3.4,3.4,MAD[i%3],MAD[(i+1)%3]);for(const s of[-1,1])q(V(x,.6,3.4*s),V(x+.27,.6,3.4*s),V(x+.27,.02,5.6*s),V(x,.02,5.6*s),MAD[(i+2)%3])}
 // ---- paredes de fora: altas, claras, sem teto. Faixa de azulejo embaixo
 const parede=(X,Z,cz,H)=>{for(const s of[-1,1]){const n=Z*2/.75|0,m=X*2/.75|0;azul([X*s,0,cz-Z],[0,0,Z*2],[0,1.5,0],n,2,[-s,0,0]);azul([-X,0,cz+Z*s],[X*2,0,0],[0,1.5,0],m,2,[0,0,-s]);const cal=(i)=>['#f0dfc0','#ead6b2','#f3e5ca'][i%3];for(let i=0;i<Z*2/4;i++)q(V(X*s,1.5,cz-Z+i*4),V(X*s,1.5,Math.min(cz+Z,cz-Z+i*4+4)),V(X*s,H,Math.min(cz+Z,cz-Z+i*4+4)),V(X*s,H,cz-Z+i*4),cal(i));for(let i=0;i<X*2/4;i++)q(V(-X+i*4,1.5,cz+Z*s),V(Math.min(X,-X+i*4+4),1.5,cz+Z*s),V(Math.min(X,-X+i*4+4),H,cz+Z*s),V(-X+i*4,H,cz+Z*s),cal(i+1));cubo(s>0?X-.12:-X,s>0?X:-X+.12,1.5,1.66,cz-Z,cz+Z,MAD[0]);cubo(-X,X,1.5,1.66,s>0?cz+Z-.12:cz-Z,s>0?cz+Z:cz-Z+.12,MAD[0]);cubo(s>0?X-.3:-X-.3,s>0?X+.3:-X+.3,H,H+.3,cz-Z-.3,cz+Z+.3,MAD[1]);cubo(-X,X,H,H+.3,cz+Z*s-.3,cz+Z*s+.3,MAD[1])}};
 parede(A.x,A.z,0,5.4);parede(Q.x,Q.z,Q.cz,4.4);piso(-7,7,53,67,0);
 for(const z of[-20,-10,0,10,20])for(const s of[-1,1]){if(z===0&&s<0)continue;cubo(s*15-(s>0?.34:0),s*15+(s<0?.34:0),0,5.4,z-.2,z+.2,MAD[1])}
 // vigas e cordas no alto, com pano de vela rasgado: dá teto sem fechar
 for(const z of[-13,13]){cubo(-15,15,5.1,5.42,z-.16,z+.16,MAD[2]);for(const[x,l,c]of[[-9,3.4,'#e9dcc0'],[-3.5,2.6,'#c23a2e'],[3.5,3,'#e9dcc0'],[9,2.4,'#c23a2e']])for(let i=0;i<4;i++){const a=x-1.5+i*.75,y=5.1-l*(.35+.3*h(x,i));q(V(a,5.1,z),V(a+.75,5.1,z),V(a+.75,y-.25*h(i,x),z+.12),V(a,y,z+.05),i%2?c:'#f6eeda')}}
 // proa do navio que furou a parede, passando por cima do corredor
 {const N=8,lar=t=>2.5*Math.sqrt(Math.max(0,1-t**1.7)),bx=t=>-15+t*6.4,yb=t=>2.45+t*t*1.5,yt=t=>4.7+t*.55,pt=(t,k,s)=>[bx(t),yb(t)+(yt(t)-yb(t))*k,s*lar(t)*(.25+.75*Math.sqrt(k))];for(let i=0;i<N;i++){const t=i/N,u=(i+1)/N;for(const s of[-1,1])for(let k=0;k<5;k++)q(pt(t,k/5,s),pt(u,k/5,s),pt(u,(k+1)/5,s),pt(t,(k+1)/5,s),k===4?'#c23a2e':k===3?'#e2b84f':MAD[(k+i%2)%3]);q(pt(t,1,-1),pt(u,1,-1),pt(u,1,1),pt(t,1,1),MAD[2]);q(pt(t,0,-1),pt(u,0,-1),pt(u,0,1),pt(t,0,1),MAD[1])}cubo(-9.6,-5.2,5.0,5.2,-.1,.1,MAD[0]);for(let i=0;i<9;i++){const a=i/9*6.28,b=a+.5;cubo(-15,-14.75,3.6+Math.sin(a)*1.9-.25,3.6+Math.sin(a)*1.9+.35,Math.cos(a)*3-.4,Math.cos(a)*3+.4,'#b7a27c')}cubo(-5.6,-5.57,3.9,5.0,-.015,.015,'#c9a66b')}
 const casa=fecha();
 // ---- coisas que param gente e bala. As altas viram risco de lápis quando ficam entre a câmera e você
 const bloco=(x0,x1,y0,y1,z0,z1,faz)=>{const s={x0,x1,y0,y1,z0,z1};SOL.push(s);if(!faz)return s;faz();s.m=fecha();if(y1-y0>1.5){const e=.011,X=[x0,x1],Y=[y0,y1],Z=[z0,z1],K='#23305e';for(const a of X)for(const b of Z)cubo(a-e,a+e,y0,y1,b-e,b+e,K);for(const a of Y){for(const b of Z)cubo(x0,x1,a-e,a+e,b-e,b+e,K);for(const b of X)cubo(b-e,b+e,a-e,a+e,z0,z1,K)}s.f=fecha(false);s.f.receiveShadow=false;s.f.visible=false}return s};
 const coluna=(x,z)=>bloco(x-.42,x+.42,0,4,z-.42,z+.42,()=>{cubo(x-.42,x+.42,0,.4,z-.42,z+.42,'#3a72b8','#f4ecd8');cubo(x-.3,x+.3,.4,3.5,z-.3,z+.3,'#f3e7cf');cubo(x-.31,x+.31,1.3,1.5,z-.31,z+.31,'#c23a2e');cubo(x-.42,x+.42,3.5,4,z-.42,z+.42,'#8a5a32')});
 for(const x of[-10.7,10.7])for(const z of[-9.6,-3.2,3.2,9.6])coluna(x,z);
 const mureta=(x0,x1,z0,z1,H=1.05)=>bloco(x0,x1,0,H,z0,z1,()=>{cubo(x0,x1,0,H-.12,z0,z1,'#efe0c2');cubo(x0-.05,x1+.05,H-.12,H,z0-.05,z1+.05,'#3a72b8','#4a84c8')});
 // biombos altos perto de cada base: ninguém acerta quem acabou de entrar
 for(const s of[-1,1]){const z=13.2*s;bloco(-5.6,-2,0,2.7,z-.22,z+.22,()=>{for(let i=0;i<9;i++)cubo(-5.6+i*.4,-5.22+i*.4,0,2.45+.25*h(i,s),z-.2,z+.2,MAD[i%3]);cubo(-5.6,-2,1.9,2.05,z-.24,z+.24,'#5d3719')});bloco(2,5.6,0,2.7,z-.22,z+.22,()=>{for(let i=0;i<9;i++)cubo(2+i*.4,2.38+i*.4,0,2.45+.25*h(i,s+3),z-.2,z+.2,MAD[i%3]);cubo(2,5.6,1.9,2.05,z-.24,z+.24,'#5d3719')});mureta(-12.6,-9,15.4*s-.2,15.4*s+.2);mureta(9,12.6,15.4*s-.2,15.4*s+.2);mureta(12.1,13.9,6.2*s-.2,6.2*s+.2);mureta(-13.9,-12.1,6.2*s-.2,6.2*s+.2)}
 mureta(12.4,15,-.2,.2);mureta(-12.6,-11.4,-.2,.2);
 // caixotes
 const caixa=(x,z,y,l,H)=>bloco(x-l/2,x+l/2,y,y+H,z-l/2,z+l/2,()=>{cubo(x-l/2,x+l/2,y,y+H,z-l/2,z+l/2,'#a8723f','#b98347');for(const s of[-1,1]){cubo(x-l/2-.03,x+l/2+.03,y+(s>0?H-.12:0),y+(s>0?H+.01:.12),z-l/2-.03,z+l/2+.03,'#7a4a28')}});
 caixa(0,0,.6,1.1,1.05);caixa(-1.2,2.4,.6,.8,.8);caixa(1.2,-2.4,.6,.8,.8);caixa(0,-7.6,0,1,1);caixa(0,7.6,0,1,1);caixa(-6.2,0,FUNDO,1.2,1.75);caixa(6.2,1.4,FUNDO,1.1,1.7);caixa(-7.4,-4.4,FUNDO,1,1.6);caixa(7.4,-4,FUNDO,1.1,1.7);caixa(-4.6,4.6,FUNDO,1,1.6);
 for(const[x,z]of[[13.6,11.5],[-13.7,-11.6],[12.9,-12.6],[-12.8,12.4],[7.5,-11.4],[-7.6,11.5],[7.6,11.6],[-7.5,-11.6]]){poe('barril',x,0,z,x);bloco(x-.4,x+.4,0,1,z-.4,z+.4)}
 // virado no tanque da direita, um bote serve de cobertura
 {const b=poe('bote',4.6,-.1,4.4,.5);b.rotation.set(Math.PI,.5,0);b.position.y=.0;bloco(3.6,5.6,FUNDO,.05,2.8,6)}
 poe('ancora',14.7,1.75,-6,Math.PI/2);poe('bandeiras',0,4.5,-19.85,0,1.6);poe('bandeiras',0,4.5,19.85,0,1.6);for(const[x,z]of[[-14.2,-18.8],[14.2,-18.8],[-14.2,18.8],[14.2,18.8]]){poe('lampiao',x,0,z);bloco(x-.15,x+.15,0,2.4,z-.15,z+.15)}
 // ---- sala de aquecimento
 for(const[x,z,r]of[[-3.2,53.35,0],[0,53.35,0],[3.2,53.35,0]]){const m=poe('alvomad',x,0,z,0);m.userData.alvo=1;bloco(x-.55,x+.55,0,1.7,z-.12,z+.1)}
 for(const[x,z]of[[-6.2,54],[6.2,54],[-6.3,66.2]]){poe('barril',x,0,z,x);bloco(x-.4,x+.4,0,1,z-.4,z+.4)}mureta(-4.6,-2.2,57.4,57.8);mureta(2.2,4.6,57.4,57.8);poe('bancoj',-6.4,0,60,Math.PI/2);bloco(-6.8,-6,0,.6,59,61);poe('bandeiras',0,3.6,53.2,0,1.5);poe('lampiao',6.4,0,66.3);
 {const porta=['#7a4c28','#8a5a32'];for(let i=0;i<6;i++)cubo(-1.2+i*.4,-.82+i*.4,0,2.7,66.85,66.95,porta[i%2]);cubo(-1.45,1.45,2.7,3,66.8,67,'#5d3719');cubo(-1.45,-1.2,0,2.7,66.8,67,'#5d3719');cubo(1.2,1.45,0,2.7,66.8,67,'#5d3719');cubo(.7,.85,1.2,1.35,66.78,66.85,'#e2b84f');fecha()}
 // rocha em volta, só para não ver o vazio por cima da parede
 for(let i=0;i<14;i++){const a=i/14*6.28;poe('pedrao',Math.sin(a)*32,-1,Math.cos(a)*38,a*2,2.2+h(i,1)*1.4)}for(const[x,z]of[[-20,-12],[20,6],[-19,16],[19,-20]])poe('coqueiro',x,1.6,z,x,1.35);
 const tA={value:0},ag=[],lam=(x0,x1,z0,z1,y)=>{const g=new THREE.PlaneGeometry(x1-x0,z1-z0);g.rotateX(-Math.PI/2);const m=new THREE.Mesh(g,agua(tA));m.position.set((x0+x1)/2,y,(z0+z1)/2);m.receiveShadow=true;cena.add(m);return m};
 for(const[a,b]of PISC)ag.push(lam(a,b,-8.2,8.2,-.38));const cheia=lam(-15,15,-20,20,-.38);cheia.visible=false;return{ag,cheia,tA,casa}}
