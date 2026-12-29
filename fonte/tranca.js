// ===================== TRANCA: fechadura cortada ao meio. O dedo leva a gazua de pino em pino e empurra cada um até a emenda encostar na linha =====================
// serve para qualquer tranca: abreGz(pinos, dureza, aoAbrir). Dureza maior = folga menor e gazua que entorta mais depressa
// pino: k = tamanho da parte de baixo, r = quanto precisa subir; h = quanto está erguido; ok = preso no lugar
const TZ={W:600,H:300,li:148,ba:206,x0:252,x1:540,ganho:.42};let GZN=null;
function abreGz(n,vel,f){const P=[];for(let i=0;i<n;i++){let k;do k=17+random()*25;while(i&&abs(k-P[i-1].k)<4);P.push({x:n>1?lerp(TZ.x0,TZ.x1,i/(n-1)):396,k,r:TZ.ba-TZ.li-k,h:0,ok:0,tr:0})}GZN={n,vel,f,P,fol:2.2/vel,px:TZ.x0-34,h:0,at:-1,ten:0,seg:0,vy:0,dedo:false,t:0,ult:0,treme:0,cai:null,abre:0,dica:!S.fez.gz};abre('gaz')}
const okZ=()=>GZN?GZN.P.filter(p=>p.ok).length:0;
const painelZ=()=>GZN?`<canvas id="gzc" aria-label="Fechadura: arraste para o lado para escolher o pino e para cima para empurrar"></canvas>`:'';
// ---- dedo: o arrasto vale em qualquer lugar do quadro, para a mão não tampar a fechadura
function moveZ(dx,dy){const g=GZN;if(!g||g.cai||g.abre)return;const u=TZ.ganho;
 // erguida, a gazua fica presa ao pino; só anda de lado quando está baixa
 if(g.h<3){g.px=cl(g.px+dx*u*2.1,TZ.x0-34,TZ.x1+22);g.at=g.P.findIndex(p=>abs(p.x-g.px)<17)}
 if(dy<0||g.h>0){const p=g.P[g.at],lim=!p||p.ok?5:p.r+20;g.h=cl(g.h-dy*u,0,lim);g.vy+=-dy*u}}
function soltaZ(){if(GZN)GZN.dedo=false}
{const pn=$('pn');let id=null,x=0,y=0;pn.addEventListener('pointerdown',e=>{if(painel!=='gaz'||!GZN||e.target.closest('button'))return;id=e.pointerId;x=e.clientX;y=e.clientY;GZN.dedo=true;try{pn.setPointerCapture(id)}catch(_){}e.preventDefault()});pn.addEventListener('pointermove',e=>{if(e.pointerId!==id||!GZN)return;const [a,b]=giro(e.clientX-x,e.clientY-y);x=e.clientX;y=e.clientY;moveZ(a,b)});for(const k of ['pointerup','pointercancel'])pn.addEventListener(k,e=>{if(e.pointerId===id){id=null;soltaZ()}})}
// ---- o que acontece a cada instante
function gazT(dt){if(painel!=='gaz'){GZN=null;return}const g=GZN;if(!g)return;g.t+=dt;g.treme=max(0,g.treme-dt*3);for(const p of g.P){p.tr=max(0,p.tr-dt*4);if(p!==g.P[g.at]||p.ok)p.h=max(0,p.h-dt*150)}
 if(g.abre){g.abre+=dt;if(g.abre>.75){const f=g.f;GZN=null;fecha();f();return}desenhaZ(g);return}
 if(g.cai){g.cai.t+=dt;if(g.cai.t>.8){g.cai=null;g.px=TZ.x0-34;g.at=-1;if(S.inv.gazua<1){GZN=null;fecha();aviso('A última gazua quebrou.',3);return}}desenhaZ(g);return}
 if(!g.dedo)g.h=max(0,g.h-dt*170);const p=g.P[g.at],sobe=g.vy/max(dt,.008);g.vy=0;
 if(p&&!p.ok){const h0=p.h;p.h=g.h;const e=p.h-p.r;
  // estalinhos ao subir: mais juntos e mais agudos perto da linha
  if(p.h>2&&abs(p.h-g.ult)>(e>-7?1.4:3.6)){g.ult=p.h;som(e>-7?760+e*24:360,.03,'triangle',.035)}
  if(abs(e)<=g.fol){if(!g.seg){som(1050,.05,'sine',.05)}g.seg+=dt;p.tr=max(p.tr,.45);if(g.seg>.5){p.ok=1;g.seg=0;g.h=0;g.ult=0;g.ten*=.5;S.fez.gz=1;g.dica=false;clique(900,.07);setTimeout(()=>clique(1300,.05),60);if(okZ()>=g.n){g.abre=.01;SOM.madeira();[523,659,784].forEach((f,i)=>setTimeout(()=>som(f,.18,'triangle',.08),160+i*90))}}}else g.seg=0;
  // passou da linha ou empurrou com pressa: a gazua entorta
  if(e>g.fol)g.ten+=dt*(1+(e-g.fol)*.2)*g.vel;g.su=(g.su||0)+(abs(sobe)-(g.su||0))*min(1,dt*14);if(g.su>80&&p.h>4)g.ten+=(g.su-80)*.01*g.vel*dt;if(e>g.fol&&h0-p.r<=g.fol){p.tr=1;som(210,.06,'square',.05,150)}}else g.seg=0;
 if(g.h<2)g.ten=max(0,g.ten-dt*.55);else if(!p||p.h-p.r<=g.fol)g.ten=max(0,g.ten-dt*.1);
 if(g.ten>.55&&(g.rg=(g.rg||0)-dt)<0){g.rg=.16;som(150+g.ten*90,.05,'sawtooth',.03)}
 if(g.ten>=1){S.inv.gazua--;g.cai={t:0,x:g.px,h:g.h};g.ten=0;g.h=0;g.seg=0;g.treme=1;bateM();
  // o susto solta o último pino que estava preso
  const u=g.P.filter(q=>q.ok).pop();if(u){u.ok=0;u.h=u.r;u.tr=1}barulho()}
 desenhaZ(g)}
// ---- desenho: tudo em giz e lápis, com o traço tremendo de leve como desenho à mão
const TINZ='#23305e',PAPZ='#fbf5e6';
function desenhaZ(g){const c=$('gzc');if(!c||!c.clientWidth)return;const D=min(2.5,devicePixelRatio||1),w=Math.round(c.clientWidth*D),h=Math.round(c.clientHeight*D);if(c.width!==w||c.height!==h){c.width=w;c.height=h}const x=c.getContext('2d'),E=min(w/TZ.W,h/TZ.H);x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,w,h);x.setTransform(E,0,0,E,(w-TZ.W*E)/2+(g.treme>0?sin(g.t*70)*4*g.treme*E:0),(h-TZ.H*E)/2);x.lineJoin=x.lineCap='round';
 const fr=floor(g.t*7);let sd=1;const J=a=>(hash(sd++*.731,fr*1.37)-.5)*a,
 // contorno: cada lado vira dois ou três risquinhos
 fio=(P,fe,cor=TINZ,lw=3.2,a=1.5)=>{x.strokeStyle=cor;x.lineWidth=lw;x.beginPath();P.forEach(([u,v],i)=>i?x.lineTo(u+J(a),v+J(a)):x.moveTo(u+J(a),v+J(a)));if(fe)x.closePath();x.stroke()},
 // enche com giz: cor chapada mais riscos claros na diagonal
 giz=(P,cor,op=1,ri=.3,pa=9)=>{x.save();x.beginPath();P.forEach(([u,v],i)=>i?x.lineTo(u,v):x.moveTo(u,v));x.closePath();x.globalAlpha=op;x.fillStyle=cor;x.fill();x.clip();let a=1e9,b=-1e9,m=1e9,n=-1e9;for(const [u,v] of P){a=min(a,u);b=max(b,u);m=min(m,v);n=max(n,v)}x.globalAlpha=ri;x.strokeStyle='#fffdf6';x.lineWidth=1.9;for(let u=a-(n-m);u<b;u+=pa){const o=hash(u|0,7)*pa;x.beginPath();x.moveTo(u+o,n);x.lineTo(u+o+(n-m)*.9,m);x.stroke()}x.restore()},
 cx=(a,b,l,k)=>[[a,b],[a+l,b],[a+l,b+k],[a,b+k]],ov=(a,b,r,s,n=22)=>Array.from({length:n},(_,i)=>[a+cos(i/n*PI*2)*r,b+sin(i/n*PI*2)*s]);
 const L=TZ.li,B=TZ.ba,xa=212,xb=584,ab=g.abre?min(1,g.abre*2.4):0;
 // corpo da tranca e o miolo que gira
 const co=[[xa-6,30],[xb-14,30],[xb+8,50],[xb+8,252],[xb-14,270],[xa-6,270]];giz(co,'#4f86c0',1,.34,10);giz(cx(xa+8,48,xb-xa-18,L-48),'#dfe7ee',1,.5,12);giz(cx(xa+8,L,xb-xa-18,92),ab?'#9cc27a':'#efb552',1,.33,9);giz(cx(xa+8,B-2,xb-xa-18,22),'#3a4670',1,.12,9);fio(co,1,TINZ,4);fio(cx(xa+8,48,xb-xa-18,192),1,TINZ,3);
 // pinos: vermelho em cima, azul embaixo; a emenda é o que interessa
 g.P.forEach((p,i)=>{const at=i===g.at&&!p.ok&&!g.cai,t=p.tr>0?sin(g.t*60+i)*1.5*p.tr:0,X=p.x+t-13,h=p.ok?0:p.h,em=B-p.k-(p.ok?p.r:p.h),topo=em-27,bz=B-h;
  giz(cx(p.x-16,49,32,B-50),at?'#fff3cf':'#f7f1e2',1,0);fio([[p.x-16,49],[p.x-16,B-2]],0,TINZ,2,1);fio([[p.x+16,49],[p.x+16,B-2]],0,TINZ,2,1);
  // mola
  const n=6,m=[];for(let q=0;q<=n*2;q++)m.push([p.x+(q%2?9:-9),lerp(53,topo-1,q/(n*2))]);fio(m,0,'#7f8796',2.6,.8);
  giz(cx(X,topo,26,27),p.ok?'#6fae5c':'#d9533f',1,.35,7);fio(cx(X,topo,26,27),1,TINZ,2.8);const az=[[X,bz-p.k],[X+26,bz-p.k],[X+26,bz-7],[X+17,bz],[X+9,bz],[X,bz-7]];giz(az,p.ok?'#a9cf8f':'#5b9bd5',1,.35,7);fio(az,1,TINZ,2.8);
  if(at&&abs(p.h-p.r)<=g.fol){x.globalAlpha=.9;fio([[X-6,L],[X+32,L]],0,'#f7b500',6,1);x.globalAlpha=1}
  if(p.ok)fio([[p.x-7,L+17],[p.x-2,L+23],[p.x+9,L+10]],0,'#3f7a35',4,.6)});
 // linha da tranca
 x.setLineDash([11,8]);fio([[xa-2,L],[xb+2,L]],0,'#e2452e',3.2,.8);x.setLineDash([]);fio([[xa-16,L-6],[xa-5,L],[xa-16,L+6]],1,'#e2452e',2.6,.6);
 // espelho da fechadura, com a âncora
 const es=ov(150,150,50,122);giz(es,'#e9a53f',1,.32,10);fio(es,1,TINZ,4.4,2);fio(ov(150,150,40,108),1,TINZ,1.8,1.4);for(const v of [46,254]){giz(ov(150,v,8,8,10),'#8d96a0',1,.3,5);fio(ov(150,v,8,8,10),1,TINZ,2.4,.8);fio([[145,v-3],[155,v+3]],0,TINZ,2,.6)}
 fio(ov(150,78,6,6,9),1,TINZ,2.6,.7);fio([[150,84],[150,122]],0,TINZ,3.4,.9);fio([[139,92],[161,92]],0,TINZ,3,.8);fio([[132,106],[137,118],[150,123],[163,118],[168,106]],0,TINZ,3.4,.9);
 x.save();x.translate(150,204);x.rotate(ab*1.1);giz(ov(0,0,22,30),'#c98a2e',1,.3,6);fio(ov(0,0,22,30),1,TINZ,3.2,1);giz([[-5,-12],[5,-12],[4,2],[7,16],[-7,16],[-4,2]],TINZ,1,0);x.restore();
 // gazua: cabo de madeira, haste fina que entorta e a pontinha que empurra
 const pick=(px,h,ten,al=1,q=0)=>{x.save();x.globalAlpha=al;const y0=218,ar=ten*15,pt=[],cor=ten>.7?'#e2452e':ten>.35?'#ef8a2c':'#59657a';x.translate(0,q*46);x.rotate(q*.1);for(let i=0;i<=12;i++){const t=i/12;pt.push([lerp(74,px-3,t),y0-sin(t*PI)*-ar-h*t*t*t])}pt.push([px+1,y0-h-5],[px+1,B-h+1]);fio(pt,0,TINZ,9,.5);fio(pt,0,cor,4.6,.3);const cb=[[6,206],[62,209],[78,214],[78,222],[62,228],[6,231],[0,218]];giz(cb,'#a8652f',1,.35,8);fio(cb,1,TINZ,3.4);fio([[52,209],[52,228]],0,TINZ,2.4,.6);x.restore()};
 if(g.cai){const t=g.cai.t;pick(g.cai.x*.55+60,0,0,max(0,1-t*1.2),t*2);x.save();x.translate(g.cai.x+t*16,B+6+t*t*150);x.rotate(t*5);fio([[-20,0],[10,0],[14,-9]],0,TINZ,8,.6);fio([[-20,0],[10,0],[14,-9]],0,'#59657a',4,.4);x.restore()}else if(!ab)pick(g.px+(g.ten>.4?sin(g.t*55)*g.ten*1.6:0),g.h,g.ten);
 // quantas gazuas restam, e a dica só para quem nunca abriu uma
 x.fillStyle=TINZ;x.textBaseline='middle';x.font='26px GizB,sans-serif';x.textAlign='left';x.fillText('× '+S.inv.gazua,40,40);x.save();x.translate(12,24);x.scale(.055,.055);x.fill(new Path2D(IC.gazua));x.restore();
 if(g.dica){x.textAlign='center';x.font='19px GizT,sans-serif';const p=g.P[g.at],m=!p?'Arraste para o lado até um pino':p.h<p.r-g.fol?'Empurre devagar para cima':p.h<=p.r+g.fol?'Aí! Segure parado':'Passou! Desça um pouco';const W=x.measureText(m).width/2+16;giz(cx(398-W,274,W*2,25),PAPZ,1,0);fio(cx(398-W,274,W*2,25),1,TINZ,2.2,1);x.fillStyle=TINZ;x.fillText(m,398,288)}}
