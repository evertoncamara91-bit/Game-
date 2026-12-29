// ===================== PÁREO (29/12/2026, pedido do dono): Seu Galdino cobra a taxa, cada jogador ocupa uma vaga e os cavalos da casa completam as quatro ============
// Quem paga primeiro é o dono do páreo: conta o tempo, corre os cavalos da casa e diz a ordem de chegada. Os outros recebem dele (recado 'p').
// PAR = {meu, dono, st:'i' inscrição|'c' partidor|'r' correndo, t, L:[[id,nome,raia]], F chegadas, eu, pago}
var PAR=null;const PAE=60,taxaPa=()=>JP.custo,premPa=n=>25+10*n,sPar=()=>PAR&&PAR.L.some(l=>l[0]===JJ.id);
{const Y=alt(GALD.x,GALD.z+1.25),x=GALD.x,z=GALD.z+1.25,m=peca([[box(2.1,.1,.75),0xa8693a,[x,Y+.95,z]],[box(1.9,.9,.1),0x3f7f5a,[x,Y+.48,z+.24]],[box(.1,2.6,.1),0xf6f1e4,[x-1.05,Y+1.3,z]],[box(.1,2.6,.1),0xf6f1e4,[x+1.05,Y+1.3,z]],[box(2.5,.1,1.7),0xc8402f,[x,Y+2.65,z-.35],[-.16,0,0]],[box(.5,.1,1.72),0xf6f1e4,[x-.62,Y+2.665,z-.35],[-.16,0,0]],[box(.5,.1,1.72),0xf6f1e4,[x+.62,Y+2.665,z-.35],[-.16,0,0]],[box(.34,.2,.24),0x7a4a26,[x+.6,Y+1.1,z]],[box(.3,.05,.4),0xfdf8ea,[x-.4,Y+1.02,z-.05],[0,.2,0]]]);solido(m.geometry,m.matrixWorld,{sempre:1});const c=document.createElement('canvas');c.width=512;c.height=112;const g=c.getContext('2d');g.fillStyle='#fbf5e6';g.fillRect(0,0,512,112);g.fillStyle='#23305e';g.font='76px GizB,serif';g.textAlign='center';g.fillText('PÁREO $'+JP.custo,256,82);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;const p=new THREE.Mesh(new THREE.PlaneGeometry(1.75,.38),new THREE.MeshBasicMaterial({map:t}));p.position.set(x,Y+.55,z+.3);scene.add(p)}
const cxPA=document.createElement('div');cxPA.id='pareo';cxPA.hidden=true;$('tela').appendChild(cxPA);let paH='';
function abrePa(){if(JC.e)return;if(!(S.h>6&&S.h<20)){aviso('Seu Galdino: O jóquei abre às 6h.',3);return}soltaP();cxPA.hidden=false;paH='';desenhaPa()}
function fechaPa(){if(cxPA.hidden)return;cxPA.hidden=true;voltaP()}
function desenhaPa(){if(cxPA.hidden)return;const eu_=sPar(),n=PAR?PAR.L.length:0,v=Array.from({length:4},(_,i)=>PAR&&PAR.L[i]?`<i class="tem">${PAR.L[i][1]}</i>`:'<i>vaga</i>').join('');
 const h=PAR&&PAR.st!=='i'?`<strong>Páreo em andamento</strong><p>Espere a chegada para se inscrever.</p><div><button data-p="n">Fechar<kbd>⌫</kbd></button></div>`:eu_?`<strong>Você está no páreo</strong><section>${v}</section><p>Larga em ${ceil(PAR.t)} s. Quem faltar, a casa completa.</p><div><button class="s" data-p="l">Largar agora<kbd>Enter</kbd></button><button data-p="d">Desistir<kbd>⌫</kbd></button></div>`:`<strong>Quer correr?</strong><section>${v}</section><p>Taxa de $${taxaPa()}. O campeão leva $${premPa(max(1,n+1))}, o segundo $15.${PAR?` Larga em ${ceil(PAR.t)} s.`:''}</p><div><button class="s" data-p="s" ${n>3?'disabled':''}>${n>3?'Lotado':'Sim, pagar $'+taxaPa()}<kbd>Enter</kbd></button><button data-p="n">Não<kbd>⌫</kbd></button></div>`;if(h!==paH){paH=h;cxPA.innerHTML=h}}
cxPA.addEventListener('click',e=>{const b=e.target.closest('button');if(b&&!b.disabled)tocaPa(b.dataset.p)});
function tocaPa(k){SOM.toque();if(k==='n')fechaPa();else if(k==='d'){saiPa();fechaPa()}else if(k==='l'){if(PAR?.meu)largaPa();else if(PAR)certo(PAR.dono,{k:'P',a:3})}else if(k==='s')entraPa()}
function pagaPa(){if(S.din<taxaPa()){aviso(`Faltam $${taxaPa()-S.din}.`,3);return false}S.din-=taxaPa();flut('moeda','−$'+taxaPa());SOM.ok();return true}
const devolvePa=()=>{S.din+=taxaPa();flut('moeda','+$'+taxaPa())};
function entraPa(){if(JC.e||PAR&&(PAR.st!=='i'||PAR.L.length>3||sPar()||PAR.esp))return;
 // sozinho: larga na hora contra os três da casa
 if(!JPS.size){if(vagasJ()<1||S.din<JP.custo){inscreve();return}fechaPa();guarda();if(!S.mont){S.mont=true;vel=0}inscreve();return}
 if(!pagaPa())return;if(!PAR){PAR={meu:1,dono:null,st:'i',t:PAE,L:[[JJ.id,(S.per&&S.per.nome)||'Marujo',0]],F:[],pago:1,rc:0};for(const p of JPS.values())certo(p,{k:'g',m:1})}else{PAR.pago=1;PAR.esp=performance.now();certo(PAR.dono,{k:'P',a:1})}paH='';desenhaPa()}
function saiPa(){if(!PAR||!PAR.pago)return;if(PAR.st==='i'){devolvePa()}PAR.pago=0;PAR.esp=0;if(PAR.meu)tiraPa(JJ.id);else certo(PAR.dono,{k:'P',a:0})}
function tiraPa(id){PAR.L=PAR.L.filter(l=>l[0]!==id);if(!PAR.L.length)fimPa()}
function fimPa(){if(!PAR)return;if(PAR.meu)for(const p of JPS.values())certo(p,{k:'g',m:0});PAR=null;for(const o of RIV){o.fora_=0;o.v=0}paH='';desenhaPa()}
function largaPa(){if(!PAR?.meu||PAR.st!=='i')return;const L=[0,1,2,3].sort(()=>random()-.5),V=[10.05,10.45,10.85].sort(()=>random()-.5);PAR.L=PAR.L.slice(0,4);PAR.L.forEach(l=>l[2]=L.pop());RIV.forEach((o,i)=>{const r=L.pop();o.fora_=r===undefined?1:0;Object.assign(o,{raia:r??0,r:RAIAS[r??0],r1:RAIAS[r??0],s:r===undefined?-99:-1.2,v:0,vm:V[i]*1.03,fo:random()*6,ch:0});if(o.fora_)o.r=o.r1=99});PAR.st='c';PAR.t=5.2;PAR.F=[];mandaPa()}
function mandaPa(){mandaJJ({k:'p',s:PAR.st,t:f2J(PAR.t),L:PAR.L,R:RIV.map(o=>[f2J(o.s),f2J(o.r),f2J(o.v),o.fora_?1:0])})}
function recebePa(p,o){if(!['i','c','r'].includes(o.s)||!Array.isArray(o.L))return;const L=o.L.slice(0,4).filter(l=>Array.isArray(l)&&typeof l[0]==='string').map(l=>[l[0].slice(0,12),String(l[1]).replace(/[<>&"']/g,'').slice(0,14),cl(nuJ(l[2])|0,0,3)]);
 if(PAR&&PAR.meu){if(PAR.st==='i'&&o.s==='i'&&p.id<JJ.id){const eu_=PAR.pago;for(const l of PAR.L)if(l[0]!==JJ.id&&JPS.has(l[0]))certo(JPS.get(l[0]),{k:'g',m:0});PAR={dono:p,L:[],F:[],pago:eu_};if(eu_){PAR.esp=performance.now();certo(p,{k:'P',a:1})}}else return}
 else if(PAR&&PAR.dono!==p){if(PAR.st!=='i'||p.id>PAR.dono.id)return;if(PAR.pago)devolvePa();PAR=null}
 if(!PAR)PAR={dono:p,F:[],pago:0};PAR.st=o.s;PAR.t=nuJ(o.t,999);PAR.L=L;PAR.ult=performance.now();if(sPar()){PAR.esp=0}
 if(o.s!=='i'&&Array.isArray(o.R))RIV.forEach((r,i)=>{const q=o.R[i];if(!Array.isArray(q))return;r.fora_=q[3]?1:0;const s=nuJ(q[0]),g=nuJ(q[1]);r.sA=s;r.rA=g;r.vA=nuJ(q[2],30);if(abs(s-r.s)>9){r.s=s;r.r=g}if(r.fora_){r.s=-99;r.r=99}});
 if(o.s==='c'&&sPar()&&PAR.pago&&!PAR.foi)partePa();desenhaPa()}
// vai para o partidor, já montado
function partePa(){PAR.foi=1;cxPA.hidden=true;LKP=false;if(S.bordo||DEN||SL||TRO||nadando||CRI){PAR.pago=0;aviso('O páreo largou sem você.',4);if(PAR.meu)tiraPa(JJ.id);else certo(PAR.dono,{k:'P',a:0});return}if(painel)fecha();guarda();const me=PAR.L.find(l=>l[0]===JJ.id)[2];
 breu(()=>{if(!PAR)return;const [x,z,r]=posJ(-1.2,RAIAS[me]);S.mont=true;Object.assign(S.cav,{x,z,r});Object.assign(S.eu,{x,z,r});Object.assign(JC,{e:'conta',t:max(.2,PAR.t),v:0,pos:4,ord:[],fimT:0,ch:0,n:4,tot:-1.2,s0:sJ(x,z)-JL});vel=0;camOk=false;CAM.yaw=-PI/2;CAM.d=min(CAM.d,13)})}
function chegaPa(){JC.ch=1;JC.e='fim';JC.fimT=6.5;JC.msg='chegou!';PAR.fim=1;const t=JC.t;if(PAR.meu)regPa(JJ.id,t);else certo(PAR.dono,{k:'P',a:2,t:+t.toFixed(3)})}
function regPa(id,t){if(!PAR?.meu||PAR.F.some(f=>f.id===id))return;PAR.F.push({id,t});const P_=PAR;setTimeout(()=>{if(PAR!==P_)return;const pos=1+PAR.F.filter(f=>f.t<t).length,l=PAR.L.find(l=>l[0]===id),n=l?l[1]:RIV[+id[1]].n;if(l){const pr=[premPa(PAR.L.length),15,0,0][pos-1]||0;if(id===JJ.id)premiaPa(pos,pr);else if(JPS.has(id))certo(JPS.get(id),{k:'G',p:pos,v:pr})}if(pos===1){for(const p of JPS.values())if(p.id!==id)certo(p,{k:'g',m:2,nm:n});if(id!==JJ.id)aviso(n+' venceu o páreo!',5)}},900)}
function premiaPa(pos,pr){JC.pos=pos;JC.msg=pos===1?'vitória!':pos===2?'segundo lugar':'não deu desta vez';if(pr){S.din+=pr;flut('moeda','+$'+pr)}pos===1?SOM.meta():SOM.ok();if(pos===1)aviso('Você venceu o páreo!',5);if(PAR)PAR.pago=0;salvar()}
function certoPa(p,o){if(o.k==='P'&&PAR?.meu){if(o.a===1){if(PAR.st==='i'&&PAR.L.length<4&&!PAR.L.some(l=>l[0]===p.id)){PAR.L.push([p.id,p.nome,0]);aviso(p.nome+' entrou no páreo.',3);if(PAR.L.length>3)PAR.t=min(PAR.t,4)}mandaPa()}else if(o.a===0)tiraPa(p.id);else if(o.a===2){if(PAR.st==='r'&&PAR.L.some(l=>l[0]===p.id))regPa(p.id,cl(nuJ(o.t),0,PAR.t+1))}else if(o.a===3&&PAR.L.some(l=>l[0]===p.id))largaPa();paH='';desenhaPa()}
 else if(o.k==='G'){if(PAR?.dono===p&&PAR.fim)premiaPa(cl(nuJ(o.p)|0,1,4),cl(nuJ(o.v),0,65))}
 else if(o.k==='g'){if(o.m===1)aviso(p.nome+' abriu um páreo no jóquei. Corra até o Seu Galdino!',6);else if(o.m===2)aviso(String(o.nm||'').replace(/[<>&"']/g,'').slice(0,14)+' venceu o páreo!',5);else if(PAR?.dono===p)somePa()}}
// o dono sumiu ou encerrou
function somePa(){if(!PAR)return;if(PAR.pago&&!PAR.fim){devolvePa();aviso('O páreo foi cancelado. A taxa voltou.',4);if(JC.e)saiJ()}PAR=null;for(const o of RIV){o.fora_=0;o.v=0}paH='';desenhaPa()}
let paU=0,paM=0;function pareoT(dt){const n=performance.now(),d=paU?min(2,(n-paU)/1000):0;paU=n;if(!cxPA.hidden){if(hypot(S.eu.x-GALD.x,S.eu.z-GALD.z)>11&&!sPar()||painel)fechaPa();else desenhaPa()}if(!PAR)return;const P=PAR;
 if(!JJ.on||P.dono&&(JPS.get(P.dono.id)!==P.dono||n-P.ult>5000)){somePa();return}
 if(P.esp&&n-P.esp>5000){P.esp=0;if(P.pago&&!sPar()){P.pago=0;devolvePa();aviso('Não sobrou vaga neste páreo.',3)}}
 P.t+=P.st==='r'?d:-d;if(P.meu){if(P.st==='i'){P.L=P.L.filter(l=>l[0]===JJ.id||JPS.has(l[0]));if(!P.L.length){fimPa();return}if(P.t<=0)largaPa()}if(P.st==='c'){if(!P.foi&&sPar()&&P.pago)partePa();if(PAR!==P)return;if(P.t<=0){P.st='r';P.t=0}}
  if(P.st==='r'){RIV.forEach((o,i)=>{if(!o.fora_&&o.ch)regPa('n'+i,P.t)});if(P.L.every(l=>P.F.some(f=>f.id===l[0])||l[0]!==JJ.id&&!JPS.has(l[0]))){P.ac=(P.ac||0)+d;if(P.ac>4){fimPa();return}}else if(P.t>150){fimPa();return}}
  if((paM-=d)<0){paM=P.st==='i'?.5:.12;mandaPa()}}
 else if(P.st!=='i')for(const o of RIV)if(!o.fora_&&o.sA!==undefined){o.sA+=o.vA*d;o.v+=(o.vA-o.v)*min(1,d*6);o.s+=o.v*d+(o.sA-o.s)*min(1,d*3);o.r+=(o.rA-o.r)*min(1,d*5)}
 if(P.pago){if(JC.e==='conta'&&P.st==='c')JC.t=max(.02,P.t);else if(JC.e==='conta'&&P.st==='r')JC.t=.001;if(JC.e==='corre'){if(abs(JC.t-P.t)>.12&&P.st==='r')JC.t=P.t;if(!JC.ch&&JC.tot>=JL*JV)chegaPa();else JC.pos=1+RIV.filter(o=>!o.fora_&&o.s>JC.tot).length+P.L.filter(l=>l[0]!==JJ.id&&(JPS.get(l[0])?.e?.J??-9)>JC.tot).length}
  if(P.foi&&P.st==='r'&&P.t>3&&!P.fim&&JC.e===''){P.pago=0;if(P.meu)tiraPa(JJ.id);else certo(P.dono,{k:'P',a:0})}}}
const parV=()=>PAR&&PAR.st!=='i',simPa=()=>!PAR||PAR.meu;
// encosta nos cavalos dos outros jogadores
function empurraPa(){if(JC.e!=='corre')return;const P=S.cav;for(const p of JPS.values()){if(!p.e?.m||!p.cv)continue;const c=p.cv.g.position,dx=P.x-c.x,dz=P.z-c.z,d=hypot(dx,dz);if(d<1.2&&d>.01){P.x+=dx/d*(1.2-d)*.6;P.z+=dz/d*(1.2-d)*.6;S.eu.x=P.x;S.eu.z=P.z}}}
