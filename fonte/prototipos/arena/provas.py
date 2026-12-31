import json
A=[]
A.append("Promise.all([import('./mapa.js'),fetch('_m3d.json').then(r=>r.json())]).then(([m,p])=>{self.M=m;self.P=p});q(1)")
# mapa de provas
A.append("""const n=(t,x,z,r=0,o={})=>({...M.novo(t,x,z,r),...o});const p={x:30,z:30,h:6.6,j:1,i:[n('azul',0,-12),n('vermelha',0,12,2),n('madeira',0,0,0,{l:8,h:3}),n('parede',-10,0,0,{l:6}),n('caixam',8,0),n('barril',11,0),n('porta'===1?0:'parede',0,6,0,{l:10,ab:[{k:'porta',c:0,w:1.25,h:2.4},{k:'janela',c:3,w:1.5,h:1}]}),n('boia',-10,-.22,2,{y:1.4,c:5}),n('vaso',5.8,-6)]};g.MAPA.carrega(p);g.aquece();E.n=2;g.luta();q(2);self.ok=[];self.T=(n,v)=>ok.push((v?'ok ':'FALHOU ')+n);
self.poe=(p,x,z,y=0)=>{Object.assign(p,{x,z,y,vy:0,v:0,nada:0,rol:-1});p.ia&&(p.ia.t=99)};self.quieto=()=>{for(const p of g.G)if(p!==g.eu){p.mo=0;p.cd=99}};
const [eu,b,c,d]=g.G;self.mov=()=>{for(const p of g.G)p.B.passo({dt:.016,v:0,dir:p.r,mira:0,yaw:p.r,pit:0,alvo:[0,1,9],k:p.k,guarda:0,rec:-1,lev:0})};
// 1. nenhuma bala passa parede de madeira, parede e viga: 4000 tiros de todo lado
let pas=0,n0=0;for(let i=0;i<4000;i++){const o=[(Math.random()-.5)*7,.2+Math.random()*2.6,-(.12+Math.random()*3)],a=(Math.random()-.5)*2.6,e=(Math.random()-.5)*.5,v=[Math.sin(a)*Math.cos(e),Math.sin(e),Math.cos(a)*Math.cos(e)],h=g.bala(o,v,40),y=o[1]+v[1]*(-o[2]/v[2]),x=o[0]+v[0]*(-o[2]/v[2]);if(Math.abs(x)<3.9&&y>0&&y<2.95){n0++;if(o[2]+v[2]*h.t>.09)pas++}}T('parede de madeira segura '+n0+' balas',pas===0);
// 2. encostado na parede atirando: inimigo do outro lado nao leva
poe(eu,1,-.45);const ini=g.G.find(p=>p.lado),al=g.G.find(p=>!p.lado&&p!==eu);poe(ini,1,.5);ini.hp=100;mov();for(let i=0;i<300;i++){const a=(i/300-.5)*3;g.dispara(eu,[eu.x,1.42,eu.z],[Math.sin(a),-.02,Math.cos(a)],.02);eu.bal[eu.k]=6}T('encostado na madeira nao fere do outro lado',ini.hp===100);
// 3. inimigo atras de amigo nao leva, amigo nao leva
poe(eu,-6,-8);poe(al,-6,-6);poe(ini,-6,-5);al.hp=ini.hp=100;for(const p of g.G)p.r=0;mov();for(let i=0;i<40;i++){g.dispara(eu,[-6,1.2,-8],[0,0,1],0);eu.bal[eu.k]=6}T('amigo segura a bala e nao perde vida',al.hp===100&&ini.hp===100);
// 4. dois inimigos em fila: so o da frente
const in2=g.G.filter(p=>p.lado)[1];poe(al,9,9);poe(ini,-6,-6);poe(in2,-6,-5);ini.hp=in2.hp=100;mov();g.dispara(eu,[-6,1.2,-8],[0,0,1],0);T('a bala para no primeiro inimigo',ini.hp<100&&in2.hp===100);
// 5. faca nao fere amigo nem passa parede
ini.hp=100;poe(eu,1,-.45);poe(ini,1,.45);eu.bl='espada';g.arma(eu,2);eu.yaw=0;quieto();const gol=(q,z)=>{poe(eu,1,z);poe(q,1,z+1);q.hp=100;eu.gs=0;g.golpeia(eu);for(let i=0;i<60;i++){eu.yaw=E.yaw=0;poe(q,1,z+1);eu.x=1;eu.z=z;g.quadro(.0167)}return q.hp};T('espada nao passa a madeira',gol(ini,-.5)===100);T('espada nao fere amigo',gol(al,-6)===100);T('espada fere inimigo',gol(ini,-6)<100);
self.out=ok.join('\\n')""")
A.append("""ok.length=0;const[eu]=g.G,ini=g.G.find(p=>p.lado),al=g.G.find(p=>!p.lado&&p!==eu),in2=g.G.filter(p=>p.lado)[1];g.arma(eu,1);
// 6. fogo do molotov nao atravessa parede nem fere amigo
ini.hp=al.hp=eu.hp=in2.hp=100;poe(eu,-8,10);poe(in2,13,13);g.quebra({t:'chao',p:[1,0,-.7]},eu);const nf=g.FG[0];T('chama nao nasce do outro lado',nf.P.every(f=>nf.z+f[1]<0));for(let i=0;i<120;i++){poe(ini,1,.6);poe(al,1,-1.4);poe(eu,-8,10);poe(in2,13,13);g.quadro(.0167)}T('fogo nao queima atras da parede',ini.hp===100);T('fogo nao queima amigo',al.hp===100);for(let i=0;i<120;i++){poe(ini,1,-1.2);poe(al,9,9);poe(eu,-8,10);poe(in2,13,13);g.quadro(.0167)}T('fogo queima inimigo na frente',ini.hp<100);
// 7. molotov encostado na parede quebra do lado de ca
poe(eu,1,-.42);eu.yaw=0;const m=g.maoT(eu);T('mao com molotov nao passa a parede',m[2]<0);
// 8. barril: bala que passa ao lado nao para no ar
const h1=g.bala([11.45,.93,-3],[0,0,1],20),h2=g.bala([11,.5,-3],[0,0,1],20);T('bala raspa o barril e segue',h1.t>4);T('bala para no barril',h2.t<3.2&&h2.t>2.4);
// 9. pulo sob a porta e a viga
ini.hp=100;const pul=(x,z,yw,n=70)=>{poe(eu,x,z);E.yaw=yw;E.jy=-1;let mx=0,den=0;for(let i=0;i<n;i++){if(i%8===0)g.pula();poe(ini,13,-13);poe(in2,13,13);poe(al,-13,13);g.quadro(.0167);mx=Math.max(mx,eu.y);if(g.SOL.some(s=>!s.po&&eu.x>s.x0&&eu.x<s.x1&&eu.z>s.z0&&eu.z<s.z1&&eu.y+1.7>s.y0&&eu.y<s.y1-.05))den++}E.jy=0;return[mx,den,eu.z]};const a=pul(0,4.8,0,140),b=pul(8,-1.5,0),c=pul(0,-1.2,0);T('pular na porta nao entra na viga '+a.map(v=>v.toFixed(2)),a[1]===0&&a[2]>6.3);T('nao atravessa a madeira pulando '+c.map(v=>v.toFixed(2)),c[2]<0);T('pulo tem a altura certa',c[0]>.78&&c[0]<.93);
// 10. corpos nao se atravessam
poe(eu,-3,-9);poe(ini,-3,-7.5);E.yaw=0;E.jy=-1;let mn=9;for(let i=0;i<80;i++){ini.ia.t=99;g.quadro(.0167);ini.x=-3;ini.z=-7.5;mn=Math.min(mn,Math.hypot(eu.x-ini.x,eu.z-ini.z));poe(in2,13,13);poe(al,-13,13)}E.jy=0;T('um nao atravessa o outro '+mn.toFixed(2)+' z '+eu.z.toFixed(1),mn>.25);
self.out=ok.join('\\n')""")
A.append("""ok.length=0;const[eu]=g.G;g.aquece();E.n=0;g.luta();poe(eu,-10,-3);E.yaw=0;E.pit=-.05;for(let i=0;i<60;i++)g.quadro(.0167);for(let i=0;i<9;i++){const a=(i-4)*.07;g.dispara(eu,[-10,1.42,-3],[Math.sin(a),(i%3-1)*.12,Math.cos(a)],0);eu.bal[eu.k]=6}q(30)""")
A.append("const[eu]=g.G;poe(eu,1,-3);q(40);eu.fg='espingarda';eu.k='';g.arma(eu,1);q(40);g.dispara(eu,[1,1.42,-3],[0,-.02,1],.05);eu.bal[eu.k]=2;q(30)")
A.append("const[eu]=g.G;poe(eu,1,-.45);q(60)")
json.dump(A,open('/tmp/t1.json','w'))
json.dump(A[:3],open('/tmp/t1.json','w'))
