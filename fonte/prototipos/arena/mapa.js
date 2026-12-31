// A arena é uma planta: uma lista de peças que o modo Deus muda. Medidas em metros; meio da arena em (0,0), aquecimento em (0,60).
import * as THREE from 'three';import {agua} from './giz.js';
const {sin,cos,PI,abs,min,max,round,floor,sqrt}=Math,H0=6.6,HM=15;export let H=H0;// altura das paredes de fora
export const A={x:15,z:21},Q={x:7,z:7,cz:60},NIV=-.12;
export const PIS=[];// piscinas, quantas quiser: meio, meia largura, fundura de cada ponta e para que lado ela afunda
export const piEm=(x,z)=>PIS.find(p=>abs(x-p.cx)<p.x&&abs(z-p.cz)<p.z);
export const TR={on:0,x:0,z:0,r:0,y:1.15,a:-4.5,b:.7,p:-.5,e:2.5,ang:0,v:0};// trampolim, no espaço dele: a ponta é -x
export const SOL=[];// caixas que param gente e bala: x0,x1,y0,y1,z0,z1
const RAM=[],POR=[];// rampas e portas
export let PLANTA=null;export const RT=new Map;
export const naPi=(x,z)=>!!piEm(x,z);
const fundoDe=(p,x,z)=>{const d=p.r%2?(z-p.cz)/p.z:(x-p.cx)/p.x,u=(p.r>1?-d:d)*.5+.5,t=min(1,max(0,(u-.27)/.38));return -(p.ra+(p.rb-p.ra)*t*t*(3-2*t))};
export const fundo=(x,z)=>{const p=piEm(x,z);return p?fundoDe(p,x,z):0};
// desenhos de ladrilho, feitos aqui: cada um devolve recortes [pontos de 0 a 1, cor]. T = três tons da cor escolhida
const CL='#f4efe0',CL2='#e6dcc4',arco=(x,y,r,a,b,n=5)=>Array.from({length:n+1},(_,i)=>[x+cos(a+(b-a)*i/n)*r,y+sin(a+(b-a)*i/n)*r]),quina=f=>[0,1,2,3].flatMap(k=>f((x,y)=>{for(let i=0;i<k;i++)[x,y]=[1-y,x];return[x,y]})),estr=(n,R,r,g=0)=>[[.5,.5],...Array.from({length:n*2+1},(_,i)=>{const a=g+i*PI/n,k=i%2?r:R;return[.5+cos(a)*k,.5+sin(a)*k]})];
export const LAD=[
 ['Liso',(T,i,j)=>[[[[0,0],[1,0],[1,1],[0,1]],T[(i*7+j*3)%3]]]],
 ['Losango',(T,i,j)=>[[[[.5,.12],[.88,.5],[.5,.88],[.12,.5]],T[(i+j)%3]]]],
 ['Estrela',T=>[...quina(g=>[[[g(0,0),g(.3,0),g(0,.3)],T[2]],[[g(.36,0),g(.5,.14),g(.64,0)],T[1]]]),[estr(8,.44,.26,PI/8),T[0]],[arco(.5,.5,.2,0,PI*1.75,7),CL],[[[.5,.4],[.6,.5],[.5,.6],[.4,.5]],T[2]]]],
 ['Flor',T=>[...quina(g=>[[[g(0,0),...arco(0,0,.24,0,PI/2,3).map(p=>g(...p))],T[2]],[[g(.5,.5),g(.36,.27),g(.5,.08),g(.64,.27)],T[0]],[[g(.5,.5),g(.80,.20),g(.58,.34)],T[1]]]),[arco(.5,.5,.1,0,PI*1.667,5),'#e2b84f']]],
 ['Roda',T=>[...quina(g=>[[[g(0,0),...arco(0,0,.5,0,PI/2,7).map(p=>g(...p))],T[0]],[[g(0,0),...arco(0,0,.36,0,PI/2,6).map(p=>g(...p))],CL2],[[g(0,0),...arco(0,0,.17,0,PI/2,4).map(p=>g(...p))],T[2]]]),[[[.5,.34],[.66,.5],[.5,.66],[.34,.5]],T[1]]]],
 ['Trevo',T=>[...quina(g=>[[[g(.5,.5),...arco(.5,.24,.19,PI*.75,PI*2.25,7).map(p=>g(...p))],T[0]],[[g(0,0),g(.22,.08),g(.30,.30),g(.08,.22)],T[1]]]),[[[.5,.38],[.62,.5],[.5,.62],[.38,.5]],CL]]],
 ['Xadrez',T=>[[[[0,0],[.5,0],[.5,.5],[0,.5]],T[0]],[[[.5,.5],[1,.5],[1,1],[.5,1]],T[2]]]],
 ['Onda',(T,i,j)=>{const f=u=>.5+.22*sin((u+i)*PI),o=[];for(let k=0;k<6;k++){const a=k/6,b=(k+1)/6;o.push([[[a,f(a)-.25],[b,f(b)-.25],[b,f(b)+.25],[a,f(a)+.25]],T[0]])}return o}],
 ['Calçada',(T,i,j)=>{const o=[],R=(x,y)=>{const s=sin((i*4+x)*127.1+(j*4+y)*311.7)*43758.5;return s-floor(s)};for(let x=0;x<4;x++)for(let y=0;y<4;y++){const a=x/4+.02,b=y/4+.02,w=.21,k=(x+y+(i+j)*4)%4<2;o.push([[[a+R(x,y)*.03,b],[a+w,b+R(y,x)*.03],[a+w-R(x+1,y)*.03,b+w],[a,b+w-R(x,y+1)*.03]],k?T[(x+y)%3]:CL2])}return o}]];
const loc=(o,x,z)=>{const c=cos(o.r*PI/2),s=sin(o.r*PI/2),a=x-o.x,b=z-o.z;return[a*c-b*s,a*s+b*c]};
export const tabua=u=>TR.y+(u<TR.p?(u-TR.p)*sin(TR.ang):0);
export const naTr=(x,z,y)=>{if(!TR.on||y<=.55)return false;const[u,w]=loc(TR,x,z);return abs(w)<.46&&u>TR.a&&u<TR.b};
export const foraTr=(x,z)=>min(1,max(0,(TR.p-loc(TR,x,z)[0])/4));
// chão sem contar o topo das caixas, e o chão de quem está na altura y (dá para subir em caixa baixa)
export const chaoB=(x,z,y=0)=>{if(z>40)return 0;if(TR.on){const[u,w]=loc(TR,x,z);if(abs(w)<.46){if(y>.55&&u>TR.a&&u<TR.b)return tabua(u);if(u>=TR.b&&u<TR.e)return TR.y*Math.ceil((TR.e-u)/.36)/5}}let g=naPi(x,z)?fundo(x,z):0;for(const r of RAM){const[u,w]=loc(r,x,z);if(abs(u)<r.l/2&&abs(w)<r.p/2)g=max(g,r.b+r.h*(u/r.l+.5))}return g};
export const chao=(x,z,y=0)=>{let g=chaoB(x,z,y);for(const s of SOL)if(s.y1<=y+.4&&s.y1>g&&!s.po&&!s.vz&&x>s.x0&&x<s.x1&&z>s.z0&&z<s.z1)g=s.y1;return g};
// lugar que o adversário não atravessa a pé: 1 bloqueado, 2 água
export const passa=(x,z)=>{if(naPi(x,z))return 2;if(TR.on){const[u,w]=loc(TR,x,z);if(abs(w)<1&&u>-1.5&&u<3.1)return 1}for(const r of RAM){const[u,w]=loc(r,x,z);if(abs(u)<r.l/2+.3&&abs(w)<r.p/2+.3)return 1}return SOL.some(s=>!s.po&&x>s.x0-.36&&x<s.x1+.36&&z>s.z0-.36&&z<s.z1+.36&&s.y1>.4&&s.y0<1.5)?1:0};

// ---------- peças que o modo Deus oferece. n = nome, d = como nasce, m = o que dá para medir: [campo, nome, menor, maior, passo]
const L=(a=1,b=40,n='Comprimento')=>['l',n,a,b,.5],P=(a,b,n='Largura')=>['p',n,a,b,.25],AL=(a,b,p=.25)=>['h','Altura',a,b,p],TA=['e','Tamanho',.5,3,.25],YY=(a,b)=>['y','Altura',a,b,.25];
export const TIPOS={
 salao:{n:'Salão',uni:1},
 dente:{n:'Dente para dentro',d:{l:4,p:4},m:[['l','Comprimento',.5,30,.25],['p','Largura',.5,30,.25]],casco:1},
 anexo:{n:'Dente para fora',d:{l:4,p:4},m:[['l','Comprimento',.5,30,.25],['p','Largura',.5,30,.25]],casco:1},
 janelao:{n:'Janela de fora',d:{l:3.5,h:2.5,y:3},m:[['y','Altura do chão',0,13,.25],['h','Altura',.75,10,.25],['l','Largura',.75,14,.25]]},
 piscina:{n:'Piscina',d:{l:4,p:3,ra:1,rb:1},m:[['ra','Profundidade de um lado',.5,6,.25],['rb','Profundidade do outro',.5,6,.25],['l','Largura',1.5,50,.25],['p','Comprimento',1.5,50,.25]]},
 trampolim:{n:'Trampolim',uni:1,d:{}},
 fora:{n:'Parede de fora',m:[['h','Altura',2,15,.5]]},
 piso:{n:'Pintar o piso',d:{l:6,p:6,c:0,d:2},m:[['l','Comprimento',.5,60,.25],['p','Largura',.5,60,.25]]},
 parede:{n:'Parede',d:{l:6,p:.44,h:H0},m:[AL(.5,HM,.5),L()]},
 madeira:{n:'Parede de madeira',d:{l:4,p:.16,h:3},m:[AL(.5,HM,.5),L()]},
 porta:{n:'Porta',ab:{w:1.2,h:2.4}},passagem:{n:'Passagem',ab:{w:3,h:3.1}},janela:{n:'Janela',ab:{w:1.6,h:1}},
 caixa:{n:'Caixote alto',d:{l:1.3,p:1.3,h:2.25},m:[['l','Comprimento',.5,8,.25],P(.5,8),AL(.25,5)]},
 caixam:{n:'Caixote',d:{l:1.25,p:1.25,h:1.25},m:[['l','Comprimento',.5,8,.25],P(.5,8),AL(.25,5)]},
 caixab:{n:'Caixote baixo',d:{l:1.75,p:1,h:.75},m:[['l','Comprimento',.5,8,.25],P(.5,8),AL(.25,5)]},
 cubo:{n:'Quadradinho',d:{l:.6,p:.6,h:.6},m:[['l','Comprimento',.5,8,.25],P(.5,8),AL(.25,5)]},
 molotov:{n:'Molotov',d:{e:2},m:[],mo:'garrafa'},// quem passa por cima pega
 tablado:{n:'Tablado',d:{l:4,p:3,h:.75},m:[L(1,20),P(1,20),AL(.25,4)]},
 rampa:{n:'Rampa',d:{l:3,p:1.5,h:.75},m:[L(1,12),P(.75,8),AL(.25,4)]},
 escada:{n:'Escada',d:{l:3,p:1.5,h:1.25},m:[L(1,12),P(.75,8),AL(.25,4)]},
 coluna:{n:'Coluna',d:{}},
 barril:{n:'Barril',d:{e:1},m:[TA],mo:'barril',c:[[-.4,.4,0,1,-.4,.4]]},
 banco:{n:'Banco',d:{e:1},m:[TA],mo:'bancoj',c:[[-.9,.9,0,.6,-.3,.3]]},
 tralha:{n:'Tralha',d:{e:1},m:[TA],mo:'tralha',c:[[-1.45,1.15,0,1.1,-.4,.5]]},
 arsenal:{n:'Armário de armas',d:{e:1},m:[TA],mo:'arsenal',c:[[-1.3,1.3,0,2.5,-.5,.5]]},
 bote:{n:'Bote',d:{e:1},m:[TA],mo:'bote',c:[[-.85,.85,0,.9,-2.1,2.1]]},
 pedra:{n:'Pedra',d:{e:.5},m:[['e','Tamanho',.25,2,.25]],mo:'pedrao',c:[[-2.3,2.5,-1,2.1,-1.7,2.1]]},
 coqueiro:{n:'Coqueiro',d:{e:1},m:[TA],mo:'coqueiro',c:[[-.25,.25,0,4.5,-.25,.25]]},
 alvo:{n:'Alvo',d:{e:1},m:[TA],mo:'alvomad',c:[[-.55,.55,0,1.7,-.12,.1]]},
 lampiao:{n:'Lampião',d:{e:1},m:[TA],mo:'lampiao'},
 ancora:{n:'Âncora',d:{e:1,y:1.75},m:[YY(0,14),TA],mo:'ancora'},
 bandeiras:{n:'Bandeirinhas',d:{e:1.5,y:4.5},m:[YY(1.5,14),TA],mo:'bandeiras'},
 proa:{n:'Proa do navio',d:{}},
 // enfeites: os de parede nascem com as costas em z=0 e saem para +z
 timao:{n:'Leme',d:{e:1,y:2.6},m:[YY(0,14),TA],dec:1},
 boia:{n:'Boia',d:{e:1,y:2.2,c:5},m:[YY(0,14),TA],dec:1,cor:1},
 remos:{n:'Remos',d:{e:1,y:2.6},m:[YY(0,14),TA],dec:1},
 rede:{n:'Rede de pesca',d:{e:1,y:2.6},m:[YY(0,14),TA],dec:1},
 cartaz:{n:'Procurado',d:{e:1,y:1.9},m:[YY(0,14),TA],dec:1},
 toalhas:{n:'Toalhas',d:{e:1,y:2.3,c:0},m:[YY(0,14),TA],dec:1,cor:1},
 painel:{n:'Painel de azulejo',d:{e:1,y:2.9,c:0},m:[YY(0,14),TA],dec:1,cor:1},
 lustre:{n:'Lustre',d:{e:1,y:4.4},m:[YY(2,14),TA],dec:1},
 vaso:{n:'Vaso com planta',d:{e:1},m:[TA],dec:1,c:[[-.36,.36,0,.8,-.36,.36]]},
 corda:{n:'Rolo de corda',d:{e:1},m:[TA],dec:1},
 cadeira:{n:'Espreguiçadeira',d:{e:1,c:5},m:[TA],dec:1,cor:1,c:[[-.36,.36,0,.36,-.9,.9]]},
 azul:{n:'Largada de vocês',uni:1,d:{}},vermelha:{n:'Largada deles',uni:1,d:{}}};
// contorno do salão: retângulo, menos os dentes para dentro, mais os para fora. SEG = pedaços de parede; n = para que lado é dentro
export const SEG=[];let VAO=[];
const dentroDe=(o,x,z)=>abs(x-o.x)<o.l/2&&abs(z-o.z)<o.p/2;
export const dentro=(x,z)=>!PLANTA.i.some(i=>i.t==='dente'&&dentroDe(i,x,z))&&(abs(x-PLANTA.ox)<PLANTA.x/2&&abs(z-PLANTA.oz)<PLANTA.z/2||PLANTA.i.some(i=>i.t==='anexo'&&dentroDe(i,x,z)));
function contorno(){const D=PLANTA.i.filter(i=>TIPOS[i.t].casco),X0=PLANTA.x/2,Z0=PLANTA.z/2;const ox=PLANTA.ox,oz=PLANTA.oz;A.x=abs(ox)+X0;A.z=abs(oz)+Z0;for(const i of D)if(i.t==='anexo'){A.x=max(A.x,abs(i.x)+i.l/2);A.z=max(A.z,abs(i.z)+i.p/2)}
 const eix=(a,h,c,m,R,pc,pr)=>[...new Set([-a,a,R-h,R+h,...D.flatMap(i=>[i[c]-i[m]/2,i[c]+i[m]/2]),...PIS.flatMap(p=>[p[pc]-p[pr]-.3,p[pc]+p[pr]+.3])].filter(v=>abs(v)<=a+1e-6).map(v=>round(v*1e3)/1e3))].sort((x,y)=>x-y),xs=eix(A.x,X0,'x','l',ox,'cx','x'),zs=eix(A.z,Z0,'z','p',oz,'cz','z'),I=(a,b)=>a>=0&&b>=0&&a<xs.length-1&&b<zs.length-1&&dentro((xs[a]+xs[a+1])/2,(zs[b]+zs[b+1])/2);SEG.length=0;VAO=[];const piso=[],poe=(ax,k,a,b,nx,nz)=>{const u=SEG.find(s=>s.ax===ax&&s.k===k&&s.nx===nx&&s.nz===nz&&abs(s.b-a)<1e-6);if(u)u.b=b;else SEG.push({ax,k,a,b,nx,nz})};
 for(let a=0;a<xs.length-1;a++)for(let b=0;b<zs.length-1;b++){const[x0,x1,z0,z1]=[xs[a],xs[a+1],zs[b],zs[b+1]];if(I(a,b)){if(!naPi((x0+x1)/2,(z0+z1)/2))piso.push([x0,x1,z0,z1])}else{const u=VAO.find(v=>v.x0===x0&&v.z1===z0);if(u)u.z1=z1;else VAO.push({x0,x1,y0:0,y1:0,z0,z1,vz:1})}}
 for(let a=0;a<xs.length;a++)for(let b=0;b<zs.length-1;b++){const e=I(a-1,b),d=I(a,b);if(e!==d)poe('z',xs[a],zs[b],zs[b+1],d?1:-1,0)}
 for(let b=0;b<zs.length;b++)for(let a=0;a<xs.length-1;a++){const e=I(a,b-1),d=I(a,b);if(e!==d)poe('x',zs[b],xs[a],xs[a+1],0,d?1:-1)}
 // de quem é cada parede (do salão ou de um dente), de que lado e qual pedaço: assim cada uma guarda a sua cor e altura
 for(const s of SEG){const z=s.ax==='z',m=(s.a+s.b)/2,ach=o=>{const c=z?o.x:o.z,h=(z?o.l:o.p)/2,c2=z?o.z:o.x,h2=(z?o.p:o.l)/2;if(abs(m-c2)>h2+.01)return null;return abs(s.k-c-h)<.01?'p':abs(s.k-c+h)<.01?'n':null};s.o=PLANTA;s.l=(z?s.k>ox:s.k>oz)?'p':'n';for(const t of['anexo','dente'])for(const i of D)if(i.t===t){const v=ach(i);if(v){s.o=i;s.l=v}}s.l+=z?'x':'z'}
 for(const s of SEG){const L=SEG.filter(o=>o.o===s.o&&o.l===s.l).sort((a,b)=>a.a-b.a);s.i=L.indexOf(s);s.q=L.length;const w=s.o.w||{},t={...w[s.l],...w[s.l+s.i]};s.c=t.c??PLANTA.c??0;s.d=t.d??1;s.h=min(H,t.h??H);const T=s.b-s.a;s.at=min(s.h,t.at??1.5);s.de=min(t.de??0,T-.25);s.ate=min(t.ate??T,T)}
 return piso}
// guarda um ajuste só daquela parede
export function ajusta(s,k,v){const w=s.o.w||(s.o.w={});if(s.q===1)for(const n in w)if(n.startsWith(s.l)&&n!==s.l)delete w[n];const n=s.q===1?s.l:s.l+s.i;w[n]={...w[n],[k]:v}}
// empurra ou puxa a parede: só aquele lado sai do lugar
export function empurra(s,v){const z=s.ax==='z',p=s.l[0]==='p',o=s.o,hall=o===PLANTA,[C,T]=hall?(z?['ox','x']:['oz','z']):z?['x','l']:['z','p'],op=o[C]+(p?-1:1)*o[T]/2,L=z?38:35.5;v=min(L,max(-L,v));const t=min(hall?60:30,max(hall?10:.5,(v-op)*(p?1:-1)));o[T]=round(t*1e3)/1e3;o[C]=round((op+(p?1:-1)*t/2)*1e3)/1e3;s.k=op+(p?1:-1)*t}
// a janela de fora sempre mora na parede mais perto, e cabe nela
function gruda(o){const i={...o};let m=1e9,q=null,c=0;for(const s of SEG){if(s.b-s.a<1.2)continue;const u=s.ax==='z'?i.z:i.x,k=s.ax==='z'?i.x:i.z,v=min(s.b,max(s.a,u)),d=Math.hypot(k-s.k,u-v)+(i.r===[2,3,0,1][(s.nx?s.nx+1:s.nz)+1]?0:.01);if(d<m){m=d;q=s;c=v}}if(!q)return null;const T=q.b-q.a;const Hs=q.h;i.l=min(i.l,floor((T-.4)*4)/4);c=min(q.b-i.l/2-.2,max(q.a+i.l/2+.2,round(c*4)/4));if(q.ax==='z'){i.x=q.k;i.z=c}else{i.x=c;i.z=q.k}i.r=q.nx>0?1:q.nx<0?3:q.nz>0?0:2;i.h=min(i.h,Hs-.6);i.y=max(0,min(i.y,Hs-.35-i.h));i.s=q;i.c=c;i.m=m+abs((q.ax==='z'?o.z:o.x)-c);return i}
// lugar de verdade de cada janela: não monta uma na outra. O que a pessoa pediu fica guardado na peça, e volta quando couber
function janela(L,pri){const M=new Map,P=[];for(const[o,g]of L.map(o=>[o,gruda(o)]).sort((a,b)=>(a[1]?.m??99)-(b[1]?.m??99))){if(!g)continue;const s=g.s,V=P.filter(p=>p.s===s&&p.y<g.y+g.h+.2&&p.y+p.h+.2>g.y).sort((a,b)=>a.c-b.c),F=[];let a=s.a+.2;for(const v of V){F.push([a,v.c-v.l/2-.3]);a=v.c+v.l/2+.3}F.push([a,s.b-.2]);let b=null;for(const[p,q]of F){const t=q-p;if(t<1.2)continue;const l=t>=g.l?g.l:floor(t*4)/4,c=min(q-l/2,max(p+l/2,g.c)),d=abs(c-g.c)+(g.l-l)*1.5;if(!b||d<b.d)b={l,c,d}}if(!b||b.d>6&&o!==pri){if(o!==pri)continue;b={l:g.l,c:g.c}}g.l=b.l;g.c=b.c;if(s.ax==='z')g.z=b.c;else g.x=b.c;P.push(g);M.set(o,g)}return M}
// janelas do mapa que ainda não tinha janela solta
function janelas(p){const X=p.x/2,Z=p.z/2,n=round(Z/7),w=Z/n,h=p.h||H0;if(w<4||h<5.9)return;for(const s of[-1,1])for(let k=-n;k<n;k++){const z=(k+.5)*w;if(p.i.some(i=>i.t==='proa'&&abs(i.x-s*X)<4&&abs(i.z-z)<4))continue;p.i.push({...novo('janelao',s*X,z,s>0?3:1),y:round((3+(h-H0)/2)*4)/4})}}
// cada face da parede tem a sua cor, até que altura vai o azulejo, onde começa e onde termina
export const face=(i,k)=>{const f=i[k]||{};return{c:f.c??i.c??0,d:f.d??1,at:f.at??1.5,de:min(f.de??0,i.l-.25),ate:min(f.ate??i.l,i.l)}};
export const novo=(t,x,z,r=0)=>({t,x,z,r,...TIPOS[t].d});
export const eParede=i=>i&&(i.t==='parede'||i.t==='madeira');
// o mapa de partida, desenho nosso
export function padrao(){const I=[],p=(t,x,z,r=0,o={})=>I.push({...novo(t,x,z,r),...o}),G=(c,w)=>({k:'passagem',c,w,h:3.1});
 p('piscina',0,0,0,{l:13,p:21,ra:1,rb:3});p('trampolim',7.9,0);p('proa',-15,0);p('azul',0,-17.4,0);p('vermelha',0,17.4,2);
 for(const s of[-1,1])p('parede',0,14*s,0,{l:30,ab:[G(-10.3,3.4),G(0,4),G(10.3,3.4)]});p('parede',-13,0,0,{l:4});p('parede',13.5,0,0,{l:3});
 for(const x of[-9.5,9.5])for(const z of[-8.5,8.5])p('coluna',x,z);
 for(const s of[-1,1]){p('caixa',-13,7.25*s);p('caixa',13,7.25*s);p('caixa',0,13*s);p('caixa',-9,3.25*s);p('barril',-14.25,20.25*s);p('barril',14.25,20.25*s);p('banco',-5.5,20.5*s);p('banco',5.5,20.5*s);p('bandeiras',0,20.75*s,0,{y:5.25});p('lampiao',-10.25,20.5*s);p('lampiao',10.25,20.5*s)}
 p('ancora',14.75,0,1);return{x:30,z:42,h:H0,i:I}}

// cores do azulejo: três tons de cada
export const CORES=[['Azul',['#2f62a8','#3a72b8','#27559a']],['Turquesa',['#1f8f94','#2aa3a6','#187a80']],['Verde',['#3f8a4a','#4c9a55','#33773e']],['Amarelo',['#e0a526','#ecb53a','#cf9319']],['Laranja',['#d9702a','#e5803a','#c6601e']],['Vermelho',['#b9352b','#c84437','#a52a22']],['Rosa',['#cf6f92','#da80a1','#bf5e82']],['Roxo',['#6a4a9c','#7857aa','#5b3d8b']],['Marrom',['#7a4c28','#8a5a32','#6a3f1f']],['Preto',['#33363f','#3e424c','#292c34']],['Branco',['#f4efe0','#fbf7ec','#e9e2cf']],['Cinza',['#a9adb0','#b6babc','#9b9fa3']],['Areia',['#dcbd8c','#e8cfa6','#d6b382']]];
let API=null;
export function monta(cena,GIZ,GEO,poe){let pai=cena;
 let P=[],C=[];const c3=new THREE.Color,V=(...a)=>a,q=(a,b,c,d,cor)=>{c3.set(cor);for(const v of[a,b,c,a,c,d]){P.push(...v);C.push(c3.r,c3.g,c3.b)}},fecha=(s=true)=>{const g=new THREE.BufferGeometry;g.setAttribute('position',new THREE.BufferAttribute(new Float32Array(P),3));g.setAttribute('color',new THREE.BufferAttribute(new Float32Array(C),3));g.computeVertexNormals();P=[];C=[];const m=new THREE.Mesh(g,GIZ);m.receiveShadow=true;m.castShadow=s;pai.add(m);return m};
 const cubo=(x0,x1,y0,y1,z0,z1,cor,top=cor)=>{q(V(x0,y1,z0),V(x0,y1,z1),V(x1,y1,z1),V(x1,y1,z0),top);q(V(x0,y0,z1),V(x1,y0,z1),V(x1,y1,z1),V(x0,y1,z1),cor);q(V(x1,y0,z0),V(x0,y0,z0),V(x0,y1,z0),V(x1,y1,z0),cor);q(V(x1,y0,z1),V(x1,y0,z0),V(x1,y1,z0),V(x1,y1,z1),cor);q(V(x0,y0,z0),V(x0,y0,z1),V(x0,y1,z1),V(x0,y1,z0),cor)};
 const h=(a,b)=>{const s=Math.sin(a*127.1+b*311.7)*43758.5;return s-Math.floor(s)};
 const LAJ=['#e3c79a','#dcbd8c','#e8cfa6','#d6b382'],piso=(x0,x1,z0,z1,y,p=1)=>{for(let x=x0;x<x1-.01;x+=p)for(let z=z0;z<z1-.01;z+=p){const X=Math.min(x1,x+p),Z=Math.min(z1,z+p),Y=typeof y==='function'?y:()=>y;q(V(x,Y(x,z),z),V(x,Y(x,Z),Z),V(X,Y(X,Z),Z),V(X,Y(X,z),z),LAJ[h(x+3,z)*4|0])}};
 const AZ=['#f4efe0','#eee6d2','#f7f3e8'],nada_=0;let AZU=CORES[0][1];let DES=1;const pinta=(c,d)=>{AZU=(CORES[c]||CORES[0])[1];DES=LAD[d]?d:1},recorta=(at,i,j)=>LAD[DES][1](AZU,i,j).forEach(([p,c],k)=>{c3.set(c);for(let a=1;a<p.length-1;a++)for(const v of[p[0],p[a],p[a+1]]){P.push(...at(v[0],v[1],.004+min(k,9)*.0009));C.push(c3.r,c3.g,c3.b)}});
 // azulejo em um plano: o = canto, u e v = lados, n = normal
 const azul=(o,u,v,nu,nv,n)=>{const at=(a,b,e=0)=>o.map((c,i)=>c+u[i]*a/nu+v[i]*b/nv+n[i]*e);for(let i=0;i<nu;i++)for(let j=0;j<nv;j++){const r=h(i*3+o[0],j+o[2]+n[0]*7);q(at(i,j),at(i+1,j),at(i+1,j+1),at(i,j+1),r>.95?'#c9b48c':AZ[r*3|0]);if(r<.93)recorta((a,b,e)=>at(i+a,j+b,e+.004),i,j)}};
 const MAD=['#8a5a32','#7a4c28','#96653a'];
 const parede=(X,Z,cz,H)=>{for(const s of[-1,1]){const n=Z*2/.75|0,m=X*2/.75|0;azul([X*s,0,cz-Z],[0,0,Z*2],[0,1.5,0],n,2,[-s,0,0]);azul([-X,0,cz+Z*s],[X*2,0,0],[0,1.5,0],m,2,[0,0,-s]);const cal=(i)=>['#f0dfc0','#ead6b2','#f3e5ca'][i%3];for(let i=0;i<Z*2/4;i++)q(V(X*s,1.5,cz-Z+i*4),V(X*s,1.5,Math.min(cz+Z,cz-Z+i*4+4)),V(X*s,H,Math.min(cz+Z,cz-Z+i*4+4)),V(X*s,H,cz-Z+i*4),cal(i));for(let i=0;i<X*2/4;i++)q(V(-X+i*4,1.5,cz+Z*s),V(Math.min(X,-X+i*4+4),1.5,cz+Z*s),V(Math.min(X,-X+i*4+4),H,cz+Z*s),V(-X+i*4,H,cz+Z*s),cal(i+1));cubo(s>0?X-.12:-X,s>0?X:-X+.12,1.5,1.66,cz-Z,cz+Z,MAD[0]);cubo(-X,X,1.5,1.66,s>0?cz+Z-.12:cz-Z,s>0?cz+Z:cz-Z+.12,MAD[0]);cubo(s>0?X-.3:-X-.3,s>0?X+.3:-X+.3,H,H+.3,cz-Z-.3,cz+Z+.3,MAD[1]);cubo(-X,X,H,H+.3,cz+Z*s-.3,cz+Z*s+.3,MAD[1])}};

 const risca=(x0,x1,y0,y1,z0,z1,K='#23305e',e=.011)=>{const X=[x0,x1],Y=[y0,y1],Z=[z0,z1];for(const a of X)for(const b of Z)cubo(a-e,a+e,y0,y1,b-e,b+e,K);for(const a of Y){for(const b of Z)cubo(x0,x1,a-e,a+e,b-e,b+e,K);for(const b of X)cubo(b-e,b+e,a-e,a+e,z0,z1,K)}};
 const blocoF=(x0,x1,y0,y1,z0,z1)=>SOL.push({x0,x1,y0,y1,z0,z1});
 // ---- a sala de aquecimento não muda
 const n0=cena.children.length;parede(Q.x,Q.z,Q.cz,4.4);piso(-7,7,53,67,0);fecha();
 for(const[x,z,r]of[[-3.2,53.35,0],[0,53.35,0],[3.2,53.35,0]]){const m=poe('alvomad',x,0,z,0);m.userData.alvo=1;blocoF(x-.55,x+.55,0,1.7,z-.12,z+.1)}
 for(const[x,z]of[[-6.2,54],[6.2,54],[-6.3,66.2]]){poe('barril',x,0,z,x);blocoF(x-.4,x+.4,0,1,z-.4,z+.4)}poe('bancoj',-6.4,0,60,Math.PI/2);blocoF(-6.8,-6,0,.6,59,61);poe('bandeiras',0,3.6,53.2,0,1.5);poe('lampiao',6.4,0,66.3);
 {const porta=['#7a4c28','#8a5a32'];for(let i=0;i<6;i++)cubo(-1.2+i*.4,-.82+i*.4,0,2.7,66.85,66.95,porta[i%2]);cubo(-1.45,1.45,2.7,3,66.8,67,'#5d3719');cubo(-1.45,-1.2,0,2.7,66.8,67,'#5d3719');cubo(1.2,1.45,0,2.7,66.8,67,'#5d3719');cubo(.7,.85,1.2,1.35,66.78,66.85,'#e2b84f');fecha()}

 const SALA=cena.children.slice(n0);let LADO=[],JL=new Map;
 // ---- casca: piso com o buraco da piscina, paredes de fora, telhado
 let CS=[],PS=[];const tA={value:0};const limpa=g=>{g.traverse(m=>m.geometry&&!m.userData.mo&&m.geometry.dispose());g.removeFromParent()};
 let teto=null;
 function casca(){for(const g of CS)limpa(g);const g=pai=new THREE.Group;cena.add(g);CS=[g];const X=PLANTA.x/2,Z=PLANTA.z/2;
  for(const v of VAO){const i=SOL.indexOf(v);if(i>=0)SOL.splice(i,1)}for(const[a,b,c,d]of contorno())piso(a,b,c,d,0);for(const v of VAO){v.y1=H+.3;SOL.push(v)}fecha();LADO=[];
  const JA=PLANTA.i.filter(i=>i.t==='janelao'),pr=PLANTA.i.filter(i=>i.t==='proa');JL=janela(JA,API?.pri);
  for(const s of SEG){const H=s.h;pinta(s.c,s.d);const z=s.ax==='z',n=z?s.nx:s.nz,T=s.b-s.a,V3_=(u,y,f)=>z?V(s.k+f*n,y,u):V(u,y,s.k+f*n),cx_=(a,b,y0,y1,f0,f1,c)=>{const p=s.k+f0*n,q_=s.k+f1*n;z?cubo(min(p,q_),max(p,q_),y0,y1,a,b,c):cubo(a,b,y0,y1,min(p,q_),max(p,q_),c)};
   {const w=s.ate-s.de,t=s.at;if(w>.05&&t>.05){azul(V3_(s.a+s.de,0,.012),z?[0,0,w]:[w,0,0],[0,t,0],max(1,round(w/.75)),max(1,round(t/.75)),[s.nx,0,s.nz]);if(t<H-.25)cx_(s.a+s.de,s.a+s.ate,t,t+.16,0,.12,MAD[0])}}const m=max(1,round(T/4));for(let i=0;i<m;i++)q(V3_(s.a+T*i/m,0,0),V3_(s.a+T*(i+1)/m,0,0),V3_(s.a+T*(i+1)/m,H,0),V3_(s.a+T*i/m,H,0),['#f0dfc0','#ead6b2','#f3e5ca'][(i+(z?0:1))%3]);
   cx_(s.a-.15,s.b+.15,H,H+.3,-.15,.3,MAD[1]);
   if(z&&T>=10){const n=round(T/7);for(let k=1;k<n;k++){const c=s.a+T*k/n;if(pr.some(p=>abs(p.x-s.k)<4&&abs(p.z-c)<4)||[...JL.values()].some(i=>i.s===s&&abs(i.z-c)<i.l/2+.4))continue;cx_(c-.2,c+.2,0,H,0,.34,MAD[1])}}
   const g=fecha();LADO.push([g,s])}
  const jx=X*.453,jz=Z*.524,tab=(x0,x1,z0,z1)=>{for(let x=x0;x<x1-.01;x+=.75)q(V(x,H+.02,z0),V(min(x1,x+.75),H+.02,z0),V(min(x1,x+.75),H+.02,z1),V(x,H+.02,z1),MAD[h(x,z0)*3|0])};tab(-X,-jx,-Z,Z);tab(jx,X,-Z,Z);tab(-jx,jx,-Z,-jz);tab(-jx,jx,jz,Z);for(const i of PLANTA.i)if(i.t==='anexo')tab(i.x-i.l/2-.01-PLANTA.ox,i.x+i.l/2-PLANTA.ox,i.z-i.p/2-PLANTA.oz,i.z+i.p/2-PLANTA.oz);
  for(const z of[-1,-.5,0,.5,1])cubo(-X,X,H-.32,H,z*jz-.15,z*jz+.15,MAD[2]);for(const x of[-jx,0,jx])cubo(x-.12,x+.12,H-.26,H+.04,-jz,jz,MAD[0]);
  if(X>8)for(const[z,x,l,c]of[[-jz,-4,2.2,'#c23a2e'],[-jz,3.6,1.7,'#e9dcc0'],[jz,4,2.2,'#c23a2e'],[jz,-3.6,1.7,'#e9dcc0']])for(let i=0;i<4;i++){const a=x-1.5+i*.75,y=H-.3-l*(.4+.3*h(x,i));q(V(a,H-.3,z),V(a+.75,H-.3,z),V(a+.75,y-.25*h(i,x),z+.12),V(a,y,z+.05),i%2?c:'#f6eeda')}
  const v=teto?teto.visible:true;teto=fecha(false);teto.position.set(PLANTA.ox,0,PLANTA.oz);teto.receiveShadow=false;teto.visible=v;for(const i of JA)if(RT.has(i))faz(i)}
 // ---- piscina
 function piscina(){for(const g of PS)limpa(g);PS=[];for(const Pq of PIS){pinta(Pq.it.c);const g=pai=new THREE.Group;cena.add(g);PS.push(g);g.position.set(Pq.cx,0,Pq.cz);const px=Pq.x,pz=Pq.z,F=(x,z)=>fundoDe(Pq,Pq.cx+x,Pq.cz+z),n=max(2,round(px*2/.65)),m=max(2,round(pz*2/.75)),a=px*2/n,b=pz*2/m,ra=pz>7?[-4.5,0,4.5]:[0];
  for(let i=0;i<n;i++)for(let j=0;j<m;j++){const x=-px+i*a,z=-pz+j*b,X=x+a,Z=z+b,r=h(i,j),f=ra.some(c=>abs(z+b/2-c)<.38),y=[F(x,z),F(x,Z),F(X,Z),F(X,z)];q(V(x,y[0],z),V(x,y[1],Z),V(X,y[2],Z),V(X,y[3],z),f?AZU[1]:AZ[r*3|0]);if(!f&&r<.9){const k=(u,w)=>V(x+a*u,F(x+a*u,z+b*w)+.012,z+b*w);q(k(.5,.18),k(.15,.5),k(.5,.82),k(.85,.5),AZU[(i+j)%3])}}
  for(const s of[-1,1]){for(let i=0;i<n;i++)for(let k=0;k<4;k++){const x=-px+i*a,X=x+a,u=F(x,pz*s*.999),w=F(X,pz*s*.999);q(V(x,u*k/4,pz*s),V(X,w*k/4,pz*s),V(X,w*(k+1)/4,pz*s),V(x,u*(k+1)/4,pz*s),(i+k)%2?AZ[0]:AZU[k%3])}for(let j=0;j<m;j++)for(let k=0;k<4;k++){const z=-pz+j*b,Z=z+b,u=F(px*s*.999,z),w=F(px*s*.999,Z);q(V(px*s,u*k/4,z),V(px*s,w*k/4,Z),V(px*s,w*(k+1)/4,Z),V(px*s,u*(k+1)/4,z),(j+k)%2?AZ[0]:AZU[k%3])}
   cubo(s>0?px:-px-.34,s>0?px+.34:-px,-.02,.06,-pz-.34,pz+.34,'#f4ecd8');cubo(-px,px,-.02,.06,s>0?pz:-pz-.34,s>0?pz+.34:-pz,'#f4ecd8');
   if(px>1)for(const x of px>4?[-px+2,px-2]:[0]){for(const d of[-.24,.24]){const w=.03,z=pz*s;cubo(x+d-w,x+d+w,-.9,.95,z-(s>0?.1:-.04),z-(s>0?.04:-.1),'#5a5f66');cubo(x+d-w,x+d+w,.9,.95,s>0?z-.1:z-.5,s>0?z+.5:z+.1,'#5a5f66');/* desce do outro lado e apoia no piso, com um pezinho */const p=z+s*.47;cubo(x+d-w,x+d+w,0,.95,p-w,p+w,'#5a5f66');cubo(x+d-.07,x+d+.07,0,.035,p-.07,p+.07,'#3e424c')}for(let k=0;k<4;k++)cubo(x-.24,x+.24,-.85+k*.28,-.81+k*.28,s>0?pz-.11:-pz+.03,s>0?pz-.03:-pz+.11,'#5a5f66')}}
  fecha();const w=new THREE.PlaneGeometry(px*2,pz*2);w.rotateX(-PI/2);const ma=agua(tA),cp=Pq.it.c;if(cp)ma.color.lerp(c3.set(CORES[cp][1][1]),.6);ma.side=THREE.DoubleSide;ma.transparent=true;ma.opacity=.72;ma.depthWrite=false;const ag=new THREE.Mesh(w,ma);ag.position.y=NIV;ag.receiveShadow=true;g.add(ag)}}
 const lePi=()=>{PIS.length=0;for(const p of PLANTA.i)if(p.t==='piscina')PIS.push({it:p,cx:p.x,cz:p.z,x:p.l/2,z:p.p/2,ra:p.ra,rb:p.rb,r:p.r})};
 // ---- uma peça: desenha no espaço dela e gira de quarto em quarto
 function tira(it){const o=RT.get(it);if(!o)return;for(const s of o.sol){const i=SOL.indexOf(s);if(i>=0)SOL.splice(i,1)}if(o.ra)RAM.splice(RAM.indexOf(o.ra),1);for(const p of o.por)POR.splice(POR.indexOf(p),1);limpa(o.g);RT.delete(it);if(it.t==='trampolim')TR.on=0}
 function faz(it){tira(it);if(it.t==='piscina')return;const it0=it;if(it.t==='janelao'&&JL.has(it))it=JL.get(it);pinta(it.c,it.t==='piso'?it.d:1);const g=pai=new THREE.Group,o={g,sol:[],por:[]},T=TIPOS[it.t],na=naPi(it.x,it.z),b=it.t==='piso'?0:it.y!==undefined?it.y:na?fundo(it.x,it.z):0,c=round(cos(it.r*PI/2)),s=round(sin(it.r*PI/2));cena.add(g);RT.set(it0,o);g.visible=true;if(it0.t==='janelao'&&!JL.has(it0)&&abs(it0.x)<200)return;g.position.set(it.x,b,it.z);g.rotation.y=it.t==='piso'?0:it.r*PI/2;
  const mundo=(x0,x1,y0,y1,z0,z1,u={})=>{const X=[x0*c+z0*s,x1*c+z1*s],Z=[-x0*s+z0*c,-x1*s+z1*c],k={x0:it.x+min(...X),x1:it.x+max(...X),y0:b+y0,y1:b+y1,z0:it.z+min(...Z),z1:it.z+max(...Z),...u};SOL.push(k);o.sol.push(k);return k};
  const bloco=(x0,x1,y0,y1,z0,z1,f)=>{const k=mundo(x0,x1,y0,y1,z0,z1);if(!f)return k;f();k.m=fecha();if(y1-y0>1.5){risca(x0,x1,y0,y1,z0,z1);k.f=fecha(false);k.f.userData.risco=1;k.f.receiveShadow=false;k.f.visible=false}return k};
  if(T.mo){const e=it.e||1,m=new THREE.Mesh(GEO[T.mo],GIZ);m.userData.mo=1;m.scale.setScalar(e);m.castShadow=m.receiveShadow=true;g.add(m);for(const k of T.c||[])mundo(...k.map(v=>v*e),{im:g});return}
  if(it.t==='janelao'){const w=it.l/2,h=it.h,n=max(1,round(it.l/1.13)),m=max(1,round(h/1.3)),M=MAD[0];q(V(-w,0,.06),V(w,0,.06),V(w,h,.06),V(-w,h,.06),'#a9dcec');for(let i=0;i<=n;i++){const x=-w+it.l*i/n;cubo(x-.06,x+.06,-.05,h+.05,.0,.14,M)}for(let i=0;i<=m;i++){const y=h*i/m;cubo(-w-.06,w+.06,y-.06,y+.06,.0,.14,M)}cubo(-w-.14,w+.14,-.14,-.03,0,.2,MAD[1]);fecha();return}
  if(it.t==='piso'){const x0=it.x-it.l/2,x1=it.x+it.l/2,z0=it.z-it.p/2,z1=it.z+it.p/2,D=[...PLANTA.i.filter(i=>TIPOS[i.t].casco),{x:PLANTA.ox,z:PLANTA.oz,l:PLANTA.x,p:PLANTA.z},...PIS.map(p=>({x:p.cx,z:p.cz,l:p.x*2+.6,p:p.z*2+.6}))],co=(a,b,c,m)=>[...new Set([a,b,...D.flatMap(i=>[i[c]-i[m]/2,i[c]+i[m]/2])].filter(v=>v>=a&&v<=b))].sort((p,q)=>p-q),xs=co(x0,x1,'x','l'),zs=co(z0,z1,'z','p'),Y=.014+min(.04,PLANTA.i.filter(i=>i.t==='piso').indexOf(it0)*.004);let n=0;
   for(let a=0;a<xs.length-1;a++)for(let e=0;e<zs.length-1;e++){const X0=xs[a],X1=xs[a+1],Z0=zs[e],Z1=zs[e+1],mx=(X0+X1)/2,mz=(Z0+Z1)/2;if(X1-X0<.02||Z1-Z0<.02||abs(mx)<200&&(!dentro(mx,mz)||PIS.some(p=>abs(mx-p.cx)<p.x+.3&&abs(mz-p.cz)<p.z+.3)))continue;const nx=max(1,round(X1-X0)),nz=max(1,round(Z1-Z0)),dx=(X1-X0)/nx,dz=(Z1-Z0)/nz;for(let i=0;i<nx;i++)for(let j=0;j<nz;j++){const x=X0+i*dx-it.x,z=Z0+j*dz-it.z;n++;q(V(x,Y,z),V(x,Y,z+dz),V(x+dx,Y,z+dz),V(x+dx,Y,z),AZ[h(round((x+it.x)*4),round((z+it.z)*4))*3|0]);recorta((a,b,e)=>[x+dx*a,Y+e,z+dz*b],round((x+it.x)/dx)+90,round((z+it.z)/dz)+90)}}
   if(!n){const x=it.l/2,z=it.p/2;q(V(-x,-.3,-z),V(-x,-.3,z),V(x,-.3,z),V(x,-.3,-z),AZU[0])}fecha(false);return}
  if(T.casco){const k=it.t==='dente'?'#d8432c':'#4c9a55',x=it.l/2,z=it.p/2;g.position.y=0;cubo(-x,x,.03,.05,-z,z,k);if(it.t==='dente'){cubo(-x,x,0,.9,-z,z,k)}const m=fecha(false);m.userData.casco=m.userData.risco=1;m.visible=API.deus&&it.t==='dente';return}
  const{l,p,h:al}=it;
  if(eParede(it)){const az_=it.t==='parede',fu=min(0,...PIS.filter(q=>abs(it.x-q.cx)<q.x+(s?p:l)/2&&abs(it.z-q.cz)<q.z+(s?l:p)/2).map(q=>-max(q.ra,q.rb))),yb=fu-b,y=v=>v-b,K=p/2,Hh=min(al,H-.02);
   const corpo=(x0,x1,y0,y1)=>{if(x1-x0<.02||y1-y0<.02)return;bloco(x0,x1,y0,y1,-K,K,()=>{const X=x1-x0;if(az_){cubo(x0,x1,y0,y1,-K,K,'#f0dfc0');for(const s of[-1,1]){const f=face(it,s<0?'fa':'fb'),X0=max(x0,f.de-l/2),X1=min(x1,f.ate-l/2),Y0=max(y0,y(0)),Y1=min(y1,y(f.at)),n=v=>max(1,round(v/.75)),z=s*(K+.01);if(X1-X0>.05&&Y1-Y0>.05){pinta(f.c,f.d);azul([X0,Y0,z],[X1-X0,0,0],[0,Y1-Y0,0],n(X1-X0),n(Y1-Y0),[0,0,s]);const a=X0<=x0+.01,b=X1>=x1-.01;if(y(f.at)<y1-.2)cubo(X0-(a?.04:0),X1+(b?.04:0),Y1,Y1+.14,min(s*K*.2,s*(K+.04)),max(s*K*.2,s*(K+.04)),MAD[0]);/* a quina leva a cor dos dois lados, metade de cada */const zz=s<0?-K:0;if(a)azul([x0-.01,Y0,zz],[0,0,K],[0,Y1-Y0,0],1,n(Y1-Y0),[-1,0,0]);if(b)azul([x1+.01,Y0,zz],[0,0,K],[0,Y1-Y0,0],1,n(Y1-Y0),[1,0,0])}}if(y0>y(1))cubo(x0,x1,y0-.02,y0+.16,-K-.05,K+.05,MAD[0]);return}
     const n=max(1,round(X/.36)),t=X/n;for(let i=0;i<n;i++){const v=h(i+x0,3)*.07;cubo(x0+i*t+.008,x0+i*t+t-.008,y0,y1-(y1>=y(Hh)-.01?v:0),-K*.55,K*.55,MAD[h(i,x0+7)*3|0])}for(const e of y1-y0>1.4?[y0+.35,y1-.5]:[y0+(y1-y0)/2-.07])for(const s of[-1,1])cubo(x0,x1,e,e+.15,s>0?K*.5:-K,s>0?K:-K*.5,'#5d3719')})};
   const AB=(it.ab||[]).slice().sort((a,b)=>a.c-b.c);let cur=-l/2;for(const a of AB){const w=a.w/2,x0=max(cur,a.c-w),x1=min(l/2,a.c+w),jan=a.k==='janela',y1=y(jan?1.1+a.h:a.h),top=y(Hh);corpo(cur,x0,yb,top);if(x1>x0){if(jan)corpo(x0,x1,yb,min(top,y(1.1)));if(top-y1>.05)corpo(x0,x1,y1,top);
      const M='#5d3719',d=K+.05,yy=jan?y(1.1):y(0),t=min(top,y1);if(a.k!=='passagem'){for(const x of[x0,x1])cubo(x-.07,x+.07,yy,t,-d,d,M);cubo(x0-.07,x1+.07,t-.05,t+.09,-d,d,M);if(jan){cubo(x0-.12,x1+.12,yy-.1,yy+.03,-d-.05,d+.05,M);cubo((x0+x1)/2-.03,(x0+x1)/2+.03,yy,t,-.03,.03,M)}fecha()}
      if(a.k==='porta'){const W=x1-x0-.14,n=W>1.5?2:1,fo=[];for(let i=0;i<n;i++){const u=W/n,e=i?-1:1,f=new THREE.Group;f.position.set(i?x1-.07:x0+.07,y(0),0);g.add(f);const an=pai;pai=f;for(let k=0;k<3;k++)cubo(min(0,e*u)+k*u/3+.01,min(0,e*u)+(k+1)*u/3-.01,.03,t-y(0)-.06,-.04,.04,MAD[k%3]);for(const v of[.35,t-y(0)-.55])cubo(min(0,e*u)+.03,max(0,e*u)-.03,v,v+.13,-.06,.06,M);cubo(e*u*.82-.04,e*u*.82+.04,1.02,1.1,-.1,.1,'#e2b84f');fecha();pai=an;fo.push([f,e])}
       const k=mundo(x0,x1,y(0),t,-.05,.05,{po:1}),po={s:k,fo,a:0,la:1,x:(k.x0+k.x1)/2,z:(k.z0+k.z1)/2,y0:k.y0,y1:k.y1,it};POR.push(po);o.por.push(po)}
      }cur=max(cur,x1)}corpo(cur,l/2,yb,y(Hh));return}
  if(it.t==='caixa'||it.t==='caixam'||it.t==='caixab'||it.t==='cubo'){const n=al>1.6?round(al/1.15):1,t=al/n,r=min(.11,t*.16);bloco(-l/2,l/2,0,al,-p/2,p/2,()=>{for(let k=0;k<n;k++){const d=k%2?.05:0,y=k*t,x=l/2-d,z=p/2-d;cubo(-x,x,y,y+t,-z,z,'#a8723f','#b98347');for(const e of[0,t-r])cubo(-x-.03,x+.03,y+e,y+e+r,-z-.03,z+.03,'#7a4a28')}});return}
  if(it.t==='tablado'){bloco(-l/2,l/2,0,al,-p/2,p/2,()=>{const n=max(2,round(l/.5)),t=l/n;for(let i=0;i<n;i++)cubo(-l/2+i*t+.01,-l/2+i*t+t-.01,al-.12,al,-p/2,p/2,MAD[(i*2+1)%3],i%2?'#b98347':'#a8723f');cubo(-l/2+.08,l/2-.08,0,al-.12,-p/2+.08,p/2-.08,'#5d3719')});return}
  if(it.t==='rampa'||it.t==='escada'){const n=it.t==='escada'?max(2,round(al/.25)):max(2,round(l/.4)),t=l/n;for(let i=0;i<n;i++){const x=-l/2+i*t,X=x+t,a=al*i/n,B=al*(i+1)/n,co=i%2?'#b98347':'#a8723f';if(it.t==='escada')cubo(x,X,0,B,-p/2,p/2,MAD[i%3],co);else{q(V(x,a,-p/2),V(x,a,p/2),V(X,B,p/2),V(X,B,-p/2),co);for(const z of[-p/2,p/2])q(V(x,0,z),V(X,0,z),V(X,B,z),V(x,a,z),MAD[i%3])}}if(it.t==='rampa')q(V(l/2,0,-p/2),V(l/2,0,p/2),V(l/2,al,p/2),V(l/2,al,-p/2),MAD[1]);fecha();o.ra={x:it.x,z:it.z,r:it.r,l,p,h:al,b};RAM.push(o.ra);return}
  if(T.dec){const M=MAD,T3=(CORES[it.c]||CORES[0])[1],CLA='#f6eedc',FE='#4a4f57',tri=(a,b,c,k)=>q(a,b,c,c,k);if(it.e!==1)g.scale.setScalar(it.e);for(const k of T.c||[])mundo(...k.map(v=>v*it.e),{im:g});
   // anel em pé (de frente para +z), anel deitado e barra inclinada
   const anel=(r0,r1,z0,z1,n,k,x=0,y=0)=>{for(let i=0;i<n;i++){const a=i/n*2*PI,b=(i+1)/n*2*PI,p=(r,t,z)=>V(x+cos(t)*r,y+sin(t)*r,z),c=typeof k==='function'?k(i):k;q(p(r0,a,z1),p(r1,a,z1),p(r1,b,z1),p(r0,b,z1),c);q(p(r1,a,z0),p(r1,b,z0),p(r1,b,z1),p(r1,a,z1),c);if(r0>.01)q(p(r0,b,z0),p(r0,a,z0),p(r0,a,z1),p(r0,b,z1),c)}},
   deit=(r0,r1,y0,y1,n,k,x=0,z=0)=>{for(let i=0;i<n;i++){const a=i/n*2*PI,b=(i+1)/n*2*PI,p=(r,t,y)=>V(x+cos(t)*r,y,z+sin(t)*r),c=typeof k==='function'?k(i):k;for(const y of[y1,y0])q(p(r0,a,y),p(r0,b,y),p(r1,b,y),p(r1,a,y),c);q(p(r1,a,y0),p(r1,a,y1),p(r1,b,y1),p(r1,b,y0),c);if(r0>.01)q(p(r0,a,y0),p(r0,b,y0),p(r0,b,y1),p(r0,a,y1),c)}},
   barra=(x0,y0,x1,y1,w,z0,z1,c,w1=w)=>{const l=Math.hypot(x1-x0,y1-y0),nx=-(y1-y0)/l,ny=(x1-x0)/l,A=(z)=>V(x0+nx*w,y0+ny*w,z),B=z=>V(x1+nx*w1,y1+ny*w1,z),C=z=>V(x1-nx*w1,y1-ny*w1,z),D=z=>V(x0-nx*w,y0-ny*w,z);q(A(z1),B(z1),C(z1),D(z1),c);q(A(z0),A(z1),B(z1),B(z0),c);q(D(z1),D(z0),C(z0),C(z1),c);q(B(z0),B(z1),C(z1),C(z0),c);q(A(z1),A(z0),D(z0),D(z1),c)};
   if(it.t==='timao'){for(let i=0;i<8;i++){const a=i*PI/4+PI/8;barra(cos(a)*.1,sin(a)*.1,cos(a)*.98,sin(a)*.98,.035,.05,.12,M[i%3],.045)}anel(.58,.72,.02,.16,16,i=>M[i%2]);anel(0,.17,.02,.2,8,'#5d3719');anel(0,.07,.2,.23,6,'#e2b84f')}
   else if(it.t==='boia'){anel(.30,.54,.02,.2,20,i=>i%5<2?T3[0]:CLA);for(let i=0;i<4;i++){const a=i*PI/2+.31;barra(cos(a)*.27,sin(a)*.27,cos(a)*.58,sin(a)*.58,.03,.02,.225,'#c9a66b')}}
   else if(it.t==='remos'){for(const s of[-1,1]){const z=s>0?.03:.10;barra(-s*.95,-1.05,s*.72,.80,.035,z,z+.06,s>0?M[0]:M[2]);barra(s*.62,.69,s*1.02,1.13,.07,z+.005,z+.05,'#c23a2e',.15);barra(s*.98,1.085,s*1.14,1.26,.15,z+.005,z+.05,CLA,.10)}anel(0,.11,.02,.2,8,'#c9a66b')}
   else if(it.t==='rede'){const n=9,m=6,W=2.9,HH=1.7,pt=(i,j)=>[(-.5+i/n)*W*(1-.10*j/m),-HH*j/m-(1-((i/n-.5)*2)**2)*(.28+.10*j/m)];for(let i=0;i<=n;i++)for(let j=0;j<m;j++){const a=pt(i,j),b=pt(min(n,i+(j%2?0:1)),j+1),c=pt(max(0,i-(j%2?1:0)),j+1);for(const d of[b,c]){const l=Math.hypot(d[0]-a[0],d[1]-a[1]);if(l<.01)continue;const u=-(d[1]-a[1])/l*.011,v=(d[0]-a[0])/l*.011;q(V(a[0]+u,a[1]+v,.06),V(d[0]+u,d[1]+v,.06),V(d[0]-u,d[1]-v,.06),V(a[0]-u,a[1]-v,.06),'#9c7f4c')}}for(let i=0;i<n;i++){barra(...pt(i,0),...pt(i+1,0),.022,.04,.085,'#8a6a3c');anel(0,.085,.04,.17,7,i%2?'#d8702a':CLA,...pt(i+.5,0))}for(const s of[0,n])anel(0,.05,0,.12,6,FE,...pt(s,0));/* estrela do mar e concha */for(const[x,y,k]of[[-.55,-1.15,'#e07a3a'],[.75,-.85,'#e9b9a0']])for(let i=0;i<5;i++){const a=i*1.2566+.3;barra(x,y,x+cos(a)*.17,y+sin(a)*.17,.055,.07,.11,k,.012)}}
   else if(it.t==='cartaz'){const w=.36,H_=.5;q(V(-w,-H_,.02),V(w,-H_+.03,.03),V(w-.02,H_,.02),V(-w+.01,H_-.02,.03),'#e8cf97');const z=.045,k='#4a3220';cubo(-.27,.27,.32,.40,z,z+.004,k);anel(0,.13,z,z+.004,9,'#b98357',0,.06);q(V(-.23,.13,z+.008),V(.23,.13,z+.008),V(.13,.27,z+.008),V(-.13,.27,z+.008),k);cubo(-.085,-.03,.05,.085,z+.006,z+.01,k);cubo(.02,.10,.035,.10,z+.006,z+.01,k);cubo(-.05,.05,-.03,-.012,z+.006,z+.01,k);q(V(-.2,-.2,z),V(.2,-.2,z),V(.13,-.07,z),V(-.13,-.07,z),k);cubo(-.22,.22,-.32,-.26,z,z+.004,'#a92f25');cubo(-.16,.16,-.41,-.37,z,z+.004,k);anel(0,.025,.03,.07,6,FE,0,.455)}
   else if(it.t==='toalhas'){cubo(-1,1,.0,.09,0,.05,M[1]);for(let i=0;i<3;i++){const x=-.66+i*.66,c=[T3[0],CLA,T3[2]],h_=1.0+h(i,3)*.18;cubo(x-.025,x+.025,.02,.07,.05,.17,FE);for(let k=0;k<6;k++){const y=.05-h_*k/6,Y=.05-h_*(k+1)/6,w=k?.25:.17,W=.25;q(V(x-w,y,.12),V(x+w,y,.10),V(x+W,Y,.09+.03*(k%2)),V(x-W,Y,.13-.03*(k%2)),i===1?(k%2?CLA:T3[1]):(k===4?CLA:c[i]))}}}
   else if(it.t==='painel'){const X=v=>(v-.5)*4.2,Y=v=>(v-.5)*2.5,z=.05,P_=(a,k,e=0)=>{for(let i=1;i<a.length-1;i++)tri(V(X(a[0][0]),Y(a[0][1]),z+e),V(X(a[i][0]),Y(a[i][1]),z+e),V(X(a[i+1][0]),Y(a[i+1][1]),z+e),k)};for(let i=0;i<12;i++)for(let j=0;j<7;j++)q(V(X(i/12),Y(j/7),z),V(X((i+1)/12),Y(j/7),z),V(X((i+1)/12),Y((j+1)/7),z),V(X(i/12),Y((j+1)/7),z),j>5||j<1||i<1||i>10?(i+j)%2?T3[1]:CLA:['#f7f1e2','#efe7d3','#fbf7ec'][h(i,j)*3|0]);
    const E=.006;for(let j=0;j<3;j++)for(let i=0;i<9;i++){const x=.09+i*.091+(j%2)*.02,y=.17+j*.045;P_([[x,y],[x+.045,y+.035],[x+.09,y],[x+.07,y-.02],[x+.02,y-.02]],T3[(i+j)%3],E*(1+j%2))}
    P_([[.24,.36],[.30,.27],[.66,.27],[.76,.40],[.62,.36]],T3[2],E*3);P_([[.24,.36],[.22,.44],[.32,.40],[.34,.355]],T3[2],E*3);P_([[.27,.335],[.70,.335],[.71,.350],[.265,.350]],CLA,E*4);for(const[x,y0,y1]of[[.36,.36,.74],[.50,.36,.82],[.62,.36,.70]])P_([[x-.006,y0],[x+.006,y0],[x+.006,y1],[x-.006,y1]],T3[2],E*3);
    for(const[x,y,w,k]of[[.36,.44,.075,.13],[.36,.59,.055,.10],[.50,.44,.09,.16],[.50,.62,.07,.13],[.62,.44,.065,.12],[.62,.57,.05,.09]])P_([[x-w,y],[x+w*.8,y],[x+w,y+k*.5],[x+w*.7,y+k],[x-w*.75,y+k],[x-w*.55,y+k*.5]],k>.12?T3[1]:T3[0],E*5);P_([[.50,.82],[.57,.80],[.50,.775]],T3[0],E*5);P_([[.76,.40],[.86,.47],[.765,.415]],T3[2],E*4);
    for(let i=0;i<10;i++){const a=i*.628,b=a+.628;P_([[.80,.70],[.80+cos(a)*.045,.70+sin(a)*.075],[.80+cos(b)*.045,.70+sin(b)*.075]],T3[0],E*2)}for(const[x,y]of[[.17,.72],[.23,.64],[.72,.60]]){P_([[x-.03,y+.02],[x,y],[x-.002,y+.014]],T3[2],E*2);P_([[x+.03,y+.02],[x,y],[x+.002,y+.014]],T3[2],E*2)}
    cubo(-2.2,2.2,-1.35,-1.25,0,.12,M[1]);cubo(-2.2,2.2,1.25,1.35,0,.12,M[1]);cubo(-2.2,-2.1,-1.25,1.25,0,.12,M[1]);cubo(2.1,2.2,-1.25,1.25,0,.12,M[1])}
   else if(it.t==='lustre'){const t=max(.4,(H-b)/it.e);deit(.80,.94,0,.12,16,i=>M[i%2]);for(let i=0;i<4;i++){const a=i*PI/4,c=cos(a)*.84,d=sin(a)*.84,w=.04,nx=-sin(a)*w,nz=cos(a)*w;q(V(-c+nx,.07,-d+nz),V(c+nx,.07,d+nz),V(c-nx,.07,d-nz),V(-c-nx,.07,-d-nz),M[2]);q(V(-c+nx,.03,-d+nz),V(c+nx,.03,d+nz),V(c-nx,.03,d-nz),V(-c-nx,.03,-d-nz),M[1])}deit(0,.15,-.03,.16,8,'#5d3719');for(let i=0;i<8;i++){const a=i*PI/4+PI/8,x=cos(a)*.87,z=sin(a)*.87;deit(0,.075,.12,.15,6,FE,x,z);cubo(x-.035,x+.035,.15,.33,z-.035,z+.035,CLA);cubo(x-.018,x+.018,.33,.42,z-.018,z+.018,'#ffcf4a')}for(let i=0;i<4;i++){const a=i*PI/2,x=cos(a)*.86,z=sin(a)*.86,w=.012;for(const[p,u]of[[w,0],[0,w]])q(V(x-p,.12,z-u),V(x+p,.12,z+u),V(p,.75,u),V(-p,.75,-u),FE)}cubo(-.02,.02,.7,t,-.02,.02,FE)}
   else if(it.t==='vaso'){for(let j=0;j<3;j++)deit(0,[.30,.36,.33][j],j*.2,j*.2+.2,10,i=>M[(i+j)%3]);for(const y of[.1,.44])deit(.30,.375,y,y+.05,10,FE);deit(0,.29,.60,.615,10,'#4a3220');for(let i=0;i<11;i++){const a=i*2.4,l=.55+h(i,1)*.35,up=.5+h(i,2)*.6,c=cos(a),d=sin(a),k=['#3f8a4a','#4c9a55','#5fab5e'][i%3],w=.085,P0=V(c*.05,.6,d*.05),m=(t,s)=>V(c*l*t-d*w*s*sin(t*PI*.9+.25),.6+up*(t*1.9-t*t*1.35),d*l*t+c*w*s*sin(t*PI*.9+.25));for(let j=0;j<4;j++){const t=j/4,u=(j+1)/4;q(m(t,-1),m(t,1),m(u,1),m(u,-1),k)}}}
   else if(it.t==='corda'){for(let j=0;j<4;j++)deit(.20+.02*(j%2),.36-.015*j,j*.075,j*.075+.07,12,i=>(i+j)%2?'#c9a66b':'#b89356');cubo(.3,.75,0,.05,.18,.23,'#c9a66b')}
   else if(it.t==='cadeira'){for(const s of[-1,1]){cubo(s*.34-.03,s*.34+.03,.24,.30,-.35,.88,M[0]);for(const z of[-.3,.8])cubo(s*.34-.03,s*.34+.03,0,.26,z-.03,z+.03,M[1]);q(V(s*.34-.03,.27,-.33),V(s*.34+.03,.27,-.33),V(s*.34+.03,.86,-.85),V(s*.34-.03,.86,-.85),M[0])}for(let i=0;i<8;i++){const z=.86-i*.15,Z=z-.15;q(V(-.32,.305,z),V(.32,.305,z),V(.32,.305,Z),V(-.32,.305,Z),i%2?CLA:T3[0])}for(let i=0;i<5;i++){const t=i/5,u=(i+1)/5;q(V(-.32,.31+.55*t,-.34-.5*t),V(.32,.31+.55*t,-.34-.5*t),V(.32,.31+.55*u,-.34-.5*u),V(-.32,.31+.55*u,-.34-.5*u),i%2?CLA:T3[0])}cubo(-.2,.2,.72,.80,-.80,-.68,CLA)}
   fecha();return}
  if(it.t==='coluna'){const T=H-b;bloco(-.45,.45,0,T,-.45,.45,()=>{cubo(-.45,.45,0,.45,-.45,.45,'#3a72b8','#f4ecd8');cubo(-.34,.34,.45,T-.5,-.34,.34,'#f3e7cf');cubo(-.35,.35,1.4,1.6,-.35,.35,'#c23a2e');cubo(-.45,.45,T-.5,T-.02,-.45,.45,'#8a5a32')});return}
  if(it.t==='trampolim'){g.position.y=0;Object.assign(TR,{on:1,x:it.x,z:it.z,r:it.r,ang:0,v:0,d:0});cubo(-.7,.7,na?b:0,TR.y-.1,-.4,.4,'#8a5a32');for(let i=0;i<5;i++)cubo(.7+i*.36,1.06+i*.36,0,TR.y*(5-i)/5,-.46,.46,MAD[i%3],'#e2b84f');for(const s of[-1,1]){for(const x of[-.6,.6])cubo(x,x+.06,TR.y,TR.y+.8,s*.5-.03,s*.5+.03,'#5a5f66');cubo(-.6,.66,TR.y+.76,TR.y+.82,s*.5-.03,s*.5+.03,'#5a5f66')}fecha();const k=mundo(-.7,.7,0,TR.y-.15,-.4,.4);k.y0=0;k.y1=TR.y-.15;for(let i=0;i<10;i++){const a=TR.a+i*.52;cubo(a,a+.52,-.07,0,-.42,.42,'#c23a2e',i%2?'#f4ecd8':'#e9dcc0')}const tr=fecha();g.userData.move=1;TP=tr.geometry.attributes.position;T0=TP.array.slice();enverga();return}
  if(it.t==='proa'){g.position.y=0;const N=8,lar=t=>2.5*sqrt(max(0,1-t**1.7)),bx=t=>t*6.4,yb=t=>3.15+t*t*1.3,yt=t=>5.2+t*.5,pt=(t,k,s)=>[bx(t),yb(t)+(yt(t)-yb(t))*k,s*lar(t)*(.25+.75*sqrt(k))];for(let i=0;i<N;i++){const t=i/N,u=(i+1)/N;for(const s of[-1,1])for(let k=0;k<5;k++)q(pt(t,k/5,s),pt(u,k/5,s),pt(u,(k+1)/5,s),pt(t,(k+1)/5,s),k===4?'#c23a2e':k===3?'#e2b84f':MAD[(k+i%2)%3]);q(pt(t,1,-1),pt(u,1,-1),pt(u,1,1),pt(t,1,1),MAD[2]);q(pt(t,0,-1),pt(u,0,-1),pt(u,0,1),pt(t,0,1),MAD[1])}cubo(5.4,9.8,5.5,5.7,-.1,.1,MAD[0]);for(let i=0;i<9;i++){const a=i/9*6.28;cubo(0,.25,4.2+sin(a)*1.9-.25,4.2+sin(a)*1.9+.35,cos(a)*3-.4,cos(a)*3+.4,'#b7a27c')}cubo(9.4,9.43,4.4,5.5,-.015,.015,'#c9a66b');fecha();return}
  if(it.t==='azul'||it.t==='vermelha'){const K=it.t==='azul'?'#2f6fc0':'#d8432c';for(let i=0;i<12;i++){const a=i/12*2*PI,B=(i+1)/12*2*PI;q(V(0,.09,0),V(sin(a)*1.1,.09,cos(a)*1.1),V(sin(B)*1.1,.09,cos(B)*1.1),V(0,.09,0),K)}q(V(-.55,.12,1),V(.55,.12,1),V(0,.12,2),V(0,.12,2),K);cubo(-.03,.03,0,2.2,-.03,.03,'#5d3719');q(V(0,2.2,0),V(.9,1.95,0),V(0,1.65,0),V(0,2.2,0),K);fecha(false);g.visible=API.deus}}
 let TP=null,T0=null;const enverga=()=>{if(!TR.on||!TP)return;for(let i=0;i<TP.count;i++)TP.setY(i,T0[i*3+1]+tabua(T0[i*3]));TP.needsUpdate=true};
 const refazPi=()=>{lePi();casca();piscina()},tudo=()=>{H=PLANTA.h;const Lx=38-PLANTA.x/2,Lz=35.5-PLANTA.z/2;PLANTA.ox=min(Lx,max(-Lx,PLANTA.ox||0));PLANTA.oz=min(Lz,max(-Lz,PLANTA.oz||0));for(const it of[...RT.keys()])tira(it);lePi();casca();piscina();for(const i of PLANTA.i)faz(i)};
 const carrega=p=>{PLANTA=p;H=p.h||(p.h=H0);if(!p.j){p.j=1;janelas(p)}tudo()};
 // as portas abrem sozinhas para quem chega perto
 const portas=(G,dt)=>{for(const p of POR){const q=G.find(g=>!g.morto&&abs(g.x-p.x)<1.7&&abs(g.z-p.z)<1.7&&abs(g.y-p.y0)<2);if(q&&p.a<.05){const s=round(sin(p.it.r*PI/2)),c=round(cos(p.it.r*PI/2));p.la=(q.x-p.x)*s+(q.z-p.z)*c>0?1:-1}const a=min(1,max(0,p.a+(q?dt*4.5:-dt*2.2)));if(a===p.a)continue;p.a=a;for(const[f,e]of p.fo)f.rotation.y=e*p.la*1.6*a*a*(3-2*a);p.s.y0=a>.35?98:p.y0;p.s.y1=a>.35?99:p.y1}};
 // voando em volta, a parede de fora que ficaria na frente some
 const abreLado=p=>{for(const[m,s]of LADO)m.visible=!p||((s.ax==='z'?(p.x-s.k)*s.nx:(p.z-s.k)*s.nz)>0);for(const[o,g]of JL){const l=LADO.find(l=>l[1]===g.s),v=RT.get(o);if(l&&v)v.g.visible=l[0].visible}};
 // onde a bala bate de verdade: olha o desenho das peças perto do ponto (de t0 a t1 do raio), não a caixa delas
 const RC=new THREE.Raycaster,bx=new THREE.Box3,ro=new THREE.Vector3,re=new THREE.Vector3,nm=new THREE.Matrix3;
 const malha=(o,d,t0,t1,so)=>{ro.set(...o);re.set(...d);RC.set(ro,re);RC.near=max(0,t0);RC.far=t1;let b=null;for(const g of so?[so]:[...RT.values()].map(o=>o.g)){if(!g.visible)continue;if(!g.userData.bx||g.userData.bn!==g.children.length){g.updateMatrixWorld(true);g.userData.bx=new THREE.Box3().setFromObject(g).expandByScalar(.02);g.userData.bn=g.children.length}bx.makeEmpty().expandByPoint(ro.clone().addScaledVector(re,RC.near)).expandByPoint(ro.clone().addScaledVector(re,t1));if(!bx.intersectsBox(g.userData.bx))continue;for(const h of RC.intersectObject(g,true)){let u=h.object;if(u.userData.risco||u.userData.agua||!h.face)continue;if(!b||h.distance<b.t){nm.getNormalMatrix(u.matrixWorld);const n=h.face.normal.clone().applyMatrix3(nm).normalize();if(n.dot(re)>0)n.negate();b={t:h.distance,n:n.toArray(),solto:u.parent!==g||g.userData.move}}break}}return b};
 // que desenho tem a parede de fora ou o piso naquele ponto, para a marca não ficar enterrada
 const relevo=(x,y,z,n)=>{if(n[1]>.5){let Y=.012;for(const i of PLANTA.i)if(i.t==='piso'&&abs(x-i.x)<i.l/2&&abs(z-i.z)<i.p/2)Y=.075;return Y}return .032};
 const deus=v=>{API.deus=v;abreLado();for(const m of SALA)m.visible=!v;for(const[i,o]of RT)if(i.t==='azul'||i.t==='vermelha')o.g.visible=v;else if(i.t==='dente')o.g.children[0].visible=v};
 API={tA,malha,relevo,ladoDe:s=>LADO.find(l=>l[1]===s)?.[0],pri:null,ondeJ:i=>JL.get(i),get teto(){return teto},enverga,carrega,faz,tira,refazPi,tudo,portas,deus_:deus,abreLado,deus:false,fecha,cubo,risca,cena,comPai:(g,f)=>{const a=pai;pai=g;f();pai=a}};carrega(padrao());return API}
