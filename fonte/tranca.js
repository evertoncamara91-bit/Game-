// ===================== TRANCA: fechadura cortada ao meio, com dois dedos. O da esquerda segura a chave de tensão do começo ao fim; o da direita enfia a gazua e empurra os pinos =====================
// abreGz(tipo, dureza, aoAbrir, id): tipo 'cadeado' (baú), 'porta' ou 'cofre'. Sempre 5 pinos. O id guarda o segredo daquela tranca e as gazuas quebradas nela no dia (3 no máximo)
// medidas: li = linha da tranca, ba = ponta do pino solto, te = teto do canal, fu = fundo do canal, ch = começo e fim da chapa da frente, ga = tamanho do ganchinho
const TZ={W:690,H:340,li:150,ba:200,te:188,fu:262,ch:[168,192],fim:604,ga:36,rep:216,x0:250,x1:556,ganho:.62,max:3};let GZN=null;
const cadZ=()=>{const q=S.tz||={};if(q.d!==S.dia){q.d=S.dia;q.k={}}q.k||={};q.s||={};return q},gastaZ=id=>cadZ().k[id]||0,podeZ=id=>TZ.max-gastaZ(id);
// segredo: vem sorteado para cada tranca e não muda depois
// pino: x = lugar, r = quanto sobe até a linha, b = quanto a ponta desce no canal, mo = força da mola, pr = força até ela começar a ceder, fo = folga para acertar
function segZ(id,du){const q=cadZ(),sd=q.s[id]||=1+floor(random()*1e6),R=i=>hash(sd*.137+i*3.71,i*7.13+sd*.011),al=R(90)*9,P=[];for(let i=0;i<5;i++){let r;for(let t=0;t<30;t++){r=9+al+R(i+t*11+20)*18;if(!i||abs(r-P[i-1].r)>3.6)break}P.push({x:lerp(TZ.x0,TZ.x1,i/4)+(R(i+40)-.5)*17,r,b:R(i+50)*7,mo:(.75+R(i+60)*1.05)*(.75+du*.3),pr:4+R(i+70)*15*du,fo:(2.8-R(i+80)*.9)/(.55+du*.45),h:0,ok:0,tr:0})}
 // molas: o jeito de cada uma é embaralhado toda vez que se mexe na tranca, e nunca repete a ordem da vez anterior
 const T=['mole','dura','volta','presa',floor(random()*3)?'media':'dura'],ant=(q.o||={})[id];for(let n=0;n<12;n++){for(let i=4;i>0;i--){const j=floor(random()*(i+1));[T[i],T[j]]=[T[j],T[i]]}if(!ant||T.filter((t,i)=>t===ant[i]).length<2)break}q.o[id]=T.slice();P.forEach((p,i)=>{const M=TMOL[p.tp=T[i]],k=.88+random()*.24;p.mo=M.mo*k*(.8+du*.24);p.pr=M.pr*k*(.7+du*.4);p.vo=M.vo;p.em=M.em;p.fo*=p.tp=='volta'?1.3:1.12});return P}
// mo = força da mola; pr = aperto para começar a ceder; vo = quanto ela empurra de volta enquanto se segura; em = emperrada: só solta com um empurrão a mais
const TMOL={mole:{mo:1,pr:3,vo:.6,em:0},media:{mo:1.3,pr:9,vo:1.4,em:0},dura:{mo:1.75,pr:12,vo:1.8,em:0},volta:{mo:1.25,pr:6,vo:3.1,em:0},presa:{mo:1.15,pr:19,vo:1,em:1}};
function abreGz(tipo,du,f,id='x'){if(podeZ(id)<1){aviso('Esta tranca já quebrou três gazuas. Só amanhã.',3.5);return}
 GZN={tipo,n:5,vel:du,f,id,P:segZ(id,du),px:118,h:44,at:-1,ten:0,seg:0,te:0,tk:0,fo:0,dedo:false,t:0,ult:0,treme:0,cai:null,abre:0,gl:0,gr:0,gv:0,dica:(S.fez.gz2||0)<2};abre('gaz')}
const okZ=()=>GZN?GZN.P.filter(p=>p.ok).length:0,giraN=g=>g.P.every(p=>p.ok);
const painelZ=()=>GZN?`<canvas id="gzc" aria-label="Fechadura: segure a chave de tensão com um dedo e mova a gazua com o outro"></canvas>`:'';
// ---- contas do encaixe. y da ponta = rep - h. A gazua nunca entra em pino, teto, fundo ou chapa
const pontaZ=(p)=>TZ.ba+p.b-(p.ok?0:p.h);
// menor e maior h que cabem com a ponta em x
function cabeZ(g,x){if(x<TZ.ch[0]-7)return[-34,84];let hi=TZ.rep-TZ.te-4;const lo=x<TZ.x0-20?-3:0;for(const p of g.P){const d=abs(x-p.x);if(d<=8)return[lo,p.ok?TZ.rep-TZ.ba-p.b:TZ.rep-TZ.ba-p.b+p.r+13];if(d<20)hi=min(hi,TZ.rep-TZ.ba-p.b-1)}return[lo,hi]}
function andaZ(g,dx){const pa=Math.sign(dx)*2;let q=abs(dx);while(q>0){const nx=cl(g.px+pa*min(1,q/2),84,TZ.x1+24);q-=2;const [lo,hi]=cabeZ(g,nx);if(g.h>hi+5||g.h<lo-5){if(!(g.bt>0)){g.bt=.25;som(g.px<TZ.ch[0]?190:260,.05,'triangle',.05,130)}break}
  // encosta de leve na ponta de um pino: a gazua abaixa e passa raspando
  if(g.h>hi){g.h=hi;if(!(g.rs>0)){g.rs=.09;som(520,.02,'triangle',.025)}}if(g.h<lo)g.h=lo;g.px=nx}}
function moveZ(dx,dy){const g=GZN;if(!g||g.cai||g.abre)return;if(giraN(g)){giraZ(0,dy);return}
 const u=TZ.ganho;if(dx&&abs(dx)>abs(dy)*.6)andaZ(g,dx*u*1.7);g.at=g.P.findIndex(p=>abs(p.x-g.px)<=8);
 // subindo na beirada de uma casa, a ponta escorrega para dentro dela
 if(g.at<0&&dy<0){const p=g.P.find(p=>abs(p.x-g.px)<15);if(p){andaZ(g,cl(p.x-g.px,-1.6,1.6));g.at=g.P.findIndex(p=>abs(p.x-g.px)<=8)}}
 const [lo,hi]=cabeZ(g,g.px),p=g.P[g.at];let q=-dy*u;
 if(p&&!p.ok){const c=TZ.rep-TZ.ba-p.b;if(q>0&&g.h>=c-.01){
    // a mola só cede depois de vencer o aperto dela, e daí em diante cobra conforme a força
    if(g.h<=c+.01&&g.fo<p.pr){const a=min(q,p.pr-g.fo);g.fo+=a;q-=a;if(p.em&&g.fo>=p.pr-.01){p.em=0;p.pr=5;p.tr=1;q=min(q,1.5);clique(420,.08);som(130,.07,'square',.05,90)}else if(p.em&&!(g.rs>0)){g.rs=.12;p.tr=max(p.tr,.35);som(170,.04,'sawtooth',.03,150)}}q/=p.mo}else if(q>0&&g.h+q>c){const s=g.h+q-c;g.h=c;g.fo=min(p.pr,s);q=0}else if(q<0)g.fo=max(0,g.fo+q)}
 const h0=g.h;g.h=cl(g.h+q,lo,hi);if(p&&!p.ok)p.h=cl(g.h-TZ.rep+TZ.ba+p.b,0,p.r+13);g.vy=(g.vy||0)+g.h-h0}
function soltaZ(){if(GZN)GZN.dedo=false}
// ---- dedo da tensão
function apertaZ(on){const g=GZN;if(!g||g.cai||g.abre||giraN(g))return;if(on){if(!g.te){g.te=1;clique(420,.05)}g.lg=0}else if(g.te)g.lg=.001}
function largouZ(g){g.te=0;g.lg=0;const n=okZ(),p=g.P[g.at],em=p&&!p.ok&&p.h>1.5;for(const q of g.P)if(q.ok){q.ok=0;q.h=q.r;q.tr=1}g.gl=g.gr=0;g.seg=0;if(n)for(let i=0;i<n;i++)setTimeout(()=>clique(700-i*70,.06),i*45);if(em&&(n||p.h>4))quebraZ(g)}
// ---- fim (31/12/2026, pedido do dono): duas bolinhas, uma para cada dedo; chegou dentro do círculo, prende. As duas dentro, abre. Aqui nada quebra e pode soltar o dedo
const BOL={x:[165,525],y0:72,y1:246,r:31,R:43};
function giraZ(l,r){const g=GZN;if(!g||g.cai||g.abre||g.jg>0||!giraN(g))return;const L=(BOL.y1-BOL.y0)*(g.esc||1),f=(k,d)=>{if(g[k]>=1||!d)return;g[k]=cl(g[k]+d/L);if(g[k]>.9){g[k]=1;clique(900,.08);navigator.vibrate&&navigator.vibrate(15)}};f('gl',l);f('gr',r)}
function quebraZ(g){S.inv.gazua--;const q=cadZ();q.k[g.id]=gastaZ(g.id)+1;g.cai={t:0,x:g.px,h:g.h};g.ten=0;g.seg=0;g.fo=0;g.treme=1;bateM();for(const p of g.P)if(!p.ok)p.tr=1;
 // o tranco solta o último pino
 {const u=g.P.filter(p=>p.ok).pop();if(u){u.ok=0;u.h=u.r;u.tr=1}}g.gl=g.gr=0;barulho()}
{const pn=$('pn'),D=new Map();
 pn.addEventListener('pointerdown',e=>{if(painel!=='gaz'||!GZN||e.target.closest('button'))return;const [sx]=DEITA?[e.clientY/innerHeight]:[e.clientX/innerWidth],fim=giraN(GZN),esq=fim?sx<.5:e.pointerType!=='mouse'&&sx<.4&&![...D.values()].some(d=>d.k==='te');D.set(e.pointerId,{k:esq?'te':'ga',x:e.clientX,y:e.clientY});if(esq)apertaZ(true);else GZN.dedo=true;try{pn.setPointerCapture(e.pointerId)}catch(_){}e.preventDefault()});
 pn.addEventListener('pointermove',e=>{const d=D.get(e.pointerId);if(!d||!GZN)return;const [a,b]=giro(e.clientX-d.x,e.clientY-d.y);d.x=e.clientX;d.y=e.clientY;if(d.k==='te')giraZ(b,0);else{moveZ(a,b);if(GZN.tcl)giraZ(b,0)}});
 for(const k of ['pointerup','pointercancel'])pn.addEventListener(k,e=>{const d=D.get(e.pointerId);if(!d)return;D.delete(e.pointerId);if(d.k==='te')apertaZ(false);else if(![...D.values()].some(d=>d.k==='ga'))soltaZ()});
 // no computador, a barra de espaço é o dedo da tensão
 addEventListener('keydown',e=>{if(painel==='gaz'&&GZN&&e.code==='Space'){e.preventDefault();if(!e.repeat){GZN.tcl=1;apertaZ(true)}}});addEventListener('keyup',e=>{if(GZN&&e.code==='Space'){e.preventDefault();GZN.tcl=0;apertaZ(false)}})}
// ---- o que acontece a cada instante
function gazT(dt){if(painel!=='gaz'){GZN=null;return}const g=GZN;if(!g)return;g.t+=dt;g.treme=max(0,g.treme-dt*3);g.bt=max(0,(g.bt||0)-dt);g.rs=max(0,(g.rs||0)-dt);g.tk+=((g.te?1:0)-g.tk)*min(1,dt*12);
 for(const p of g.P){p.tr=max(0,p.tr-dt*4);if(p!==g.P[g.at]||p.ok)p.h=max(0,p.h-dt*170*p.mo);if(!p.ok&&abs(p.x-g.px)<20&&!g.cai)p.h=max(p.h,g.h-TZ.rep+TZ.ba+p.b)}
 if(g.abre){g.abre+=dt;if(g.abre>.95){const f=g.f;GZN=null;fecha();f();return}desenhaZ(g);return}
 if(giraN(g))g.lg=0;if(g.lg&&(g.lg+=dt)>.16)largouZ(g);
 if(g.cai){g.cai.t+=dt;if(g.cai.t>.85){g.cai=null;Object.assign(g,{px:118,h:44,at:-1,fo:0});const a=podeZ(g.id)<1;if(a||S.inv.gazua<1){GZN=null;fecha();aviso(a?'Três gazuas quebradas nesta tranca. Só amanhã.':'A última gazua quebrou.',3.5);return}}desenhaZ(g);return}
 // último pino preso: as duas bolinhas
 if(giraN(g)){g.ten=0;g.te=1;if(g.jg>0){g.jg-=dt;g.gl=g.gr=0}g.bo=min(1,(g.bo||0)+dt*4);
  if(g.gl>=1&&g.gr>=1){g.abre=.01;S.fez.gz2=(S.fez.gz2||0)+1;SOM.madeira();[523,659,784].forEach((f,i)=>setTimeout(()=>som(f,.18,'triangle',.08),160+i*90))}desenhaZ(g);return}g.bo=0;
 const p=g.P[g.at],c=p?TZ.rep-TZ.ba-p.b:0;
 if(g.px>TZ.ch[0]-7){if(!g.dedo){g.h=max(0,g.h-dt*190);g.fo=0}else if(p&&!p.ok&&g.h>c)g.h=max(c,g.h-dt*p.mo*(p.vo||1.9))}
 const sobe=(g.vy||0)/max(dt,.008);g.vy=0;
 if(p&&!p.ok){const h0=p.h;p.h=cl(g.h-c,0,p.r+13);const e=p.h-p.r;
  if(p.h>1.5&&abs(p.h-g.ult)>(e>-6?1.3:3.2)){g.ult=p.h;som((e>-6?760+e*24:330)+p.mo*40,.03,'triangle',.035)}
  if(abs(e)<=p.fo&&g.te){if(!g.seg)som(1050,.05,'sine',.05);g.seg+=dt;p.tr=max(p.tr,.45);if(g.seg>.65){p.ok=1;g.seg=0;g.fo=0;g.ult=0;g.ten*=.5;g.h=min(g.h,c);clique(900,.07);setTimeout(()=>clique(1300,.05),60);if(giraN(g)){g.gl=g.gr=0;g.ten=0;g.jg=.35;som(620,.12,'triangle',.07,880)}}}else g.seg=0;
  // passou da linha, empurrou com pressa ou apertou mola dura demais: entorta
  if(e>p.fo)g.ten+=dt*(1.15+(e-p.fo)*.3)*g.vel*(.7+p.mo*.35);g.su=(g.su||0)+(abs(sobe)-(g.su||0))*min(1,dt*14);const lim=86-p.mo*14;if(g.su>lim&&p.h>2)g.ten+=(g.su-lim)*.012*g.vel*dt;if(e>p.fo&&h0-p.r<=p.fo){p.tr=1;som(210,.06,'square',.05,150)}}else g.seg=0;
 if(!p||p.ok||p.h<1)g.ten=max(0,g.ten-dt*.5);else if(p.h-p.r<=p.fo)g.ten=max(0,g.ten-dt*.08);
 if(g.ten>.55&&(g.rg=(g.rg||0)-dt)<0){g.rg=.16;som(150+g.ten*90,.05,'sawtooth',.03)}
 if(g.ten>=1)quebraZ(g);
 desenhaZ(g)}
// caminho da haste: sai da mão, passa pela boca da chapa, corre rente ao fundo do canal e só sobe no ganchinho
function hasteZ(px,h,ten){const T=TZ.rep-h,b=T+TZ.ga,de=px>TZ.ch[0]-7,cx=px-46,P=[],y1=de?TZ.rep+TZ.ga-h*.42:b,am=ten*(de?min(4,TZ.fu-5-y1):9);
 for(let i=0;i<=10;i++){const t=i/10,x=lerp(px-400,cx,t),k=cl((x-(px-190))/144);P.push([x,lerp(TZ.rep+TZ.ga-(de?h*.1:h),y1,k*k)+sin(k*PI)*am+(x<TZ.ch[0]?ten*11*cl((TZ.ch[0]-x)/90):0)])}
 for(let i=1;i<=5;i++){const t=i/5;P.push([lerp(cx,px,t),lerp(y1,b,t*t)])}P.push([px+1.5,b-9],[px,T+3]);return P}
// ---- desenho: tudo em giz e lápis, com o traço tremendo de leve como desenho à mão
const TINZ='#23305e',PAPZ='#fbf5e6';
function desenhaZ(g){const c=$('gzc');if(!c||!c.clientWidth)return;const D=min(2.5,devicePixelRatio||1),w=Math.round(c.clientWidth*D),h=Math.round(c.clientHeight*D);if(c.width!==w||c.height!==h){c.width=w;c.height=h}const x=c.getContext('2d'),E=min(w/TZ.W,h/TZ.H);g.esc=E/D;x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,w,h);x.setTransform(E,0,0,E,(w-TZ.W*E)/2+(g.treme>0?sin(g.t*70)*4*g.treme*E:0),(h-TZ.H*E)/2);x.lineJoin=x.lineCap='round';
 const fr=floor(g.t*7);let sd=1;const J=a=>(hash(sd++*.731,fr*1.37)-.5)*a,
 fio=(P,fe,cor=TINZ,lw=3.2,a=1.5)=>{x.strokeStyle=cor;x.lineWidth=lw;x.beginPath();P.forEach(([u,v],i)=>i?x.lineTo(u+J(a),v+J(a)):x.moveTo(u+J(a),v+J(a)));if(fe)x.closePath();x.stroke()},
 giz=(P,cor,op=1,ri=.3,pa=9)=>{x.save();x.beginPath();P.forEach(([u,v],i)=>i?x.lineTo(u,v):x.moveTo(u,v));x.closePath();x.globalAlpha=op;x.fillStyle=cor;x.fill();x.clip();let a=1e9,b=-1e9,m=1e9,n=-1e9;for(const [u,v] of P){a=min(a,u);b=max(b,u);m=min(m,v);n=max(n,v)}x.globalAlpha=ri;x.strokeStyle='#fffdf6';x.lineWidth=1.9;for(let u=a-(n-m);u<b;u+=pa){const o=hash(u|0,7)*pa;x.beginPath();x.moveTo(u+o,n);x.lineTo(u+o+(n-m)*.9,m);x.stroke()}x.restore()},
 cx=(a,b,l,k)=>[[a,b],[a+l,b],[a+l,b+k],[a,b+k]],ov=(a,b,r,s,n=22)=>Array.from({length:n},(_,i)=>[a+cos(i/n*PI*2)*r,b+sin(i/n*PI*2)*s]);
 const L=TZ.li,B=TZ.ba,F=TZ.fu,Y=TZ.te,[c0,c1]=TZ.ch,xb=TZ.fim,ab=g.abre?min(1,g.abre*2):0,gi=ab?1:min(g.gl,g.gr),cor=g.tipo==='cadeado'?['#d9a03f','#f3dc9a']:g.tipo==='porta'?['#b87b45','#e6d3b4']:['#5f7f9e','#dfe7ee'];
 // arco do cadeado (salta quando abre), madeira da porta ou aço do cofre
 if(g.tipo==='cadeado'){const s=ab*20,a=[[300,48-s]];for(let i=0;i<=14;i++){const t=PI-i/14*PI;a.push([395+cos(t)*95,40-s-sin(t)*30])}a.push([490,48+(ab?-s:0)]);fio(a,0,TINZ,21,1);fio(a,0,'#9aa6b4',14,.8);fio(a,0,'#dfe6ec',4,1)}
 const co=g.tipo==='cadeado'?[[c1,46],[xb+4,46],[xb+18,60],[xb+18,282],[xb+4,296],[c1,296]]:[[c1,44],[xb+18,44],[xb+18,298],[c1,298]];giz(co,cor[0],1,.32,10);
 if(g.tipo==='porta')for(const v of [62,286])fio([[c1+6,v],[xb+12,v+3]],0,'#7a4a28',2,1.4);if(g.tipo==='cofre')for(const u of [214,300,390,480,570])for(const v of [54,288]){giz(ov(u,v,5,5,8),'#c4cfda',1,0);fio(ov(u,v,5,5,8),1,TINZ,1.8,.6)}
 // parte de cima parada, miolo embaixo da linha e o canal vazado onde a gazua corre
 giz(cx(c1,68,xb-c1,L-68),cor[1],1,.45,12);giz(cx(c1,L,xb-c1,F-L+16),gi>0?'#e9bd62':'#efb552',1,.33,9);
 const ca=[[c0-1,Y],[xb-14,Y],[xb-14,F],[c1+42,F],[c1+42,F+13],[c0-1,F+13]];giz(ca,'#39466f',1,.1,9);fio([[c1,Y],[xb-14,Y],[xb-14,F],[c1+42,F],[c1+42,F+13],[c1,F+13]],0,TINZ,2.6,1);
 // cada casa: mola, pino de cima vermelho, pino de baixo azul; a emenda é o que interessa
 g.P.forEach((p,i)=>{const at=i===g.at&&!p.ok&&!g.cai,t=p.tr>0?sin(g.t*60+i)*1.4*p.tr:0,X=p.x+t-13,yb=B+p.b-(p.ok?0:p.h),k=B+p.b-L-p.r,em=p.ok?L:yb-k,topo=em-25,lm=2+p.mo*1.25;
  giz(cx(p.x-16,72,32,Y-72+2),at?'#fff3cf':'#f7f1e2',1,0);fio([[p.x-16,Y],[p.x-16,72],[p.x+16,72],[p.x+16,Y]],0,TINZ,2,1);
  // mola dura = arame mais grosso e mais voltas
  const n=4+Math.round(p.mo*2.4),m=[];for(let q=0;q<=n*2;q++)m.push([p.x+(q%2?9:-9),lerp(75,topo-1,q/(n*2))]);fio(m,0,p.mo>1.35?'#5d6679':'#8791a2',lm,.7);
  giz(cx(X,topo,26,25),p.ok?'#6fae5c':'#d9533f',1,.35,7);fio(cx(X,topo,26,25),1,TINZ,2.6,1);const az=[[X,yb-k],[X+26,yb-k],[X+26,yb-7],[X+18,yb],[X+8,yb],[X,yb-7]];giz(az,p.ok?'#a9cf8f':'#5b9bd5',1,.35,7);fio(az,1,TINZ,2.6,1);
  if(at&&g.te&&abs(p.h-p.r)<=p.fo)fio([[X-6,L],[X+32,L]],0,'#f7b500',6,1);
  if(p.ok)fio([[p.x-7,L+13],[p.x-2,L+19],[p.x+9,L+7]],0,'#3f7a35',3.6,.6)});
 x.setLineDash([11,8]);fio([[c1+2,L],[xb+2,L]],0,'#e2452e',3,.8);x.setLineDash([]);
 // ---- chave de tensão: um L de ferro, com a ponta no fundo do canal e o braço para fora
 {const a=g.tk*.1+gi*.62,K=[[c1+36,F+6],[c0-16,F+6]],ar=[];for(let i=0;i<=6;i++){const t=i/6,l=t*104;ar.push([c0-16-cos(a+.16)*l,F+6+sin(a+.16)*l*(1+.12*t)-0])}const W=[...K,...ar],tc=g.te?'#4f8f3f':'#8d96a0';fio(W,0,TINZ,10.5,.6);fio(W,0,tc,6,.4);const [u,v]=ar.at(-1);giz(ov(u-6,v+1,25,16),g.te?'#a9cf8f':'#fbf5e6',1,.3,6);fio(ov(u-6,v+1,25,16),1,TINZ,3,1);for(const s of [-7,0,7])fio([[u-6+s,v-6],[u-6+s,v+8]],0,TINZ,2,.5);
  if(!g.te&&!g.cai&&!ab){x.globalAlpha=.5+.4*sin(g.t*5);fio(ov(u-6,v+1,33,23),1,'#e2452e',3,1);x.globalAlpha=1}}
 // ---- gazua: haste de aço que entorta e muda de cor, cabo de madeira na mão
 const pick=(px,h,ten,al=1,dy=0)=>{x.save();x.globalAlpha=al;x.translate(0,dy);const P=hasteZ(px,h,ten),co=ten>.7?'#e2452e':ten>.35?'#ef8a2c':'#aab4c4';
  fio(P.slice(0,-1),0,TINZ,8.4,.35);fio([P.at(-2),P.at(-1)],0,TINZ,9,.2);fio(P.slice(0,-1),0,co,4.4,.2);fio([P.at(-2),P.at(-1)],0,co,5,.2);const [u,v]=P[0],[s,r]=P[1];x.translate(u,v);x.rotate(atan2(r-v,s-u));const cb=[[-96,-13],[-14,-11],[6,-6],[6,6],[-14,11],[-96,13],[-104,0]];giz(cb,'#a8652f',1,.35,8);fio(cb,1,TINZ,3.4);fio([[-20,-10],[-20,10]],0,TINZ,2.4,.6);x.restore()};
 if(g.cai){const t=g.cai.t;pick(g.cai.x-60-t*130,g.cai.h*.4-t*4,0,max(0,1-t*1.2));x.save();x.beginPath();x.rect(c1,Y,xb-14-c1,F-Y);if(g.cai.x>c1+20)x.clip();x.translate(g.cai.x-6,min(F-6,TZ.rep-g.cai.h+22+t*t*190));x.rotate(min(.5,t*2));fio([[-22,4],[8,4],[12,-14]],0,TINZ,8,.6);fio([[-22,4],[8,4],[12,-14]],0,'#aab4c4',4,.4);x.restore()}else pick(g.px+(g.ten>.4?sin(g.t*55)*g.ten*1.2:0),g.h,g.ten,1,0);
 // chapa da frente: cortada, com a boca por onde passam a gazua e a chave
 for(const q of [[[c0,40],[c1,40],[c1,Y],[c0+5,Y],[c0,Y-6]],[[c0,F+19],[c0+5,F+13],[c1,F+13],[c1,302],[c0,302]]]){giz(q,'#8d96a0',1,.3,7);fio(q,1,TINZ,3.2,1)}
 fio(co,0,TINZ,4);
 // as duas bolinhas: a fechadura fica clara atrás, e cada bolinha desce pelo pontilhado até o círculo dela
 if(giraN(g)&&!ab){x.globalAlpha=.7*(g.bo||0);x.fillStyle=PAPZ;x.fillRect(-40,-4,TZ.W+80,311);x.globalAlpha=g.bo||0;[g.gl,g.gr].forEach((k,i)=>{const u=BOL.x[i],y=lerp(BOL.y0,BOL.y1,k),ok=k>=1,B=BOL,pu=ok?0:sin(g.t*5)*2.5;
  giz(ov(u,B.y1,B.R+pu,B.R+pu,26),ok?'#a9cf8f':'#fffdf6',1,.25,8);fio(ov(u,B.y1,B.R+pu,B.R+pu,26),1,ok?'#3f7a35':TINZ,5,1);
  if(!ok){x.setLineDash([9,9]);if(B.y1-B.R-y-B.r>8)fio([[u,y+B.r+4],[u,B.y1-B.R-6]],0,TINZ,3.4,.8);x.setLineDash([]);const h=(g.t*46)%30,m=y+B.r+16+h;if(m<B.y1-B.R-8)fio([[u-13,m-12],[u,m],[u+13,m-12]],0,'#e2452e',6,.8)}
  giz(ov(u,y,B.r,B.r,24),ok?'#6fae5c':i?'#5b9bd5':'#efb552',1,.3,7);fio(ov(u,y,B.r,B.r,24),1,TINZ,4.4,1);if(ok)fio([[u-13,y+1],[u-4,y+11],[u+15,y-11]],0,'#fffdf6',6,.6)});x.globalAlpha=1}
 // gazuas que ainda servem nesta tranca
 const re=max(0,min(podeZ(g.id),S.inv.gazua)-(g.cai?0:0));for(let i=0;i<TZ.max;i++){x.save();x.globalAlpha=i<re?1:.2;x.fillStyle=TINZ;x.translate(8+i*36,14);x.scale(.062,.062);x.fill(new Path2D(IC.gazua));x.restore()}
 if((g.dica||giraN(g))&&!g.cai&&!ab){x.fillStyle=TINZ;x.textBaseline='middle';x.textAlign='center';x.font='19px GizT,sans-serif';const p=g.P[g.at],f=!TOQUE,m=giraN(g)?'Arraste as duas bolinhas até os círculos':!g.te?(f?'Segure a barra de espaço: é a chave de tensão':'Segure a chave com o dedo esquerdo, até o fim'):g.px<TZ.ch[0]?g.h>24?'Abaixe a gazua até a boca da fechadura':'Agora enfie para a direita':!p?'Leve até embaixo de um pino':p.ok?'Este já foi. Vá para outro':p.h<p.r-p.fo?'Empurre devagar para cima':p.h<=p.r+p.fo?'Aí! Segure parado':'Passou! Desça um pouco';const W=x.measureText(m).width/2+16;giz(cx(396-W,311,W*2,26),PAPZ,1,0);fio(cx(396-W,311,W*2,26),1,TINZ,2.2,1);x.fillStyle=TINZ;x.fillText(m,396,325)}}
