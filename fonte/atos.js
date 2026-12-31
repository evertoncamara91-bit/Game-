// ===================== ATOS: qual movimento gravado cada pessoa faz agora =====================
const ACM=[[/Encher a panela/,'farm-harvest',1.3],[/^Cortar.*(arbusto|mato|cana)/,'farm-harvest',1.3],[/^Cortar/,'chop-tree',1],[/^Rachar/,'chop-wood',1.25],[/^Minerar|^Quebrar/,'mining',1.3],[/fundação|^Arar|^Capinar|^Cavar/,'shovel-dig',1.7],[/^Regar/,'farm-watering',1.5],[/^Plantar/,'farm-plantseed',1.4],[/^Martelar/,'hammering',1.1],[/^Pescar/,'pesca',1],[/^Rezar|^Confessar/,'pray',1],[/^Dormir|^Cochilar|^Durma/,'sleeping',1],[/porteira/,'push',1.2],[/^Colh|gravetos|esterco|Pegar pedra|chapéu|flor-da-noite|Adub|calcário/,'farm-harvest',1.5],[/mesa|balcão/,'pickup-table',.9],[/^Beber|^Comer|^Tomar/,'consume',.8],[/^Entregar|^Pôr material/,'pickup-table',.8],[/Içar o barril|náufrago/,'rope-pull',1.2],[/^Prosear|^Falar/,'idle-talking',1],[/^Entrar|^Sair|^Porta|^Bater/,'open-door',2.4],[/^Sem |^Falta|^Precisa|vazio$/,'confused',1.3],[/Carinho|Dar milho|Tosar|Ordenhar|baú|Procurar|Revirar|Arrombar|Assar|Cozinhar|fogueira|lenha|móveis|Remendar|Consertar/,'fixing-kneeling',1.2]];
const acaoM=t=>ACM.find(a=>a[0].test(t)),BATE={'chop-tree':.24,'chop-wood':.3,mining:.4,hammering:.4,'shovel-dig':.12},LACO=new Set(['chop-tree','chop-wood','mining','hammering','shovel-dig','farm-watering','fixing-kneeling','pray','sleeping','push','rope-pull','idle-talking']);
// gesto: um movimento curto por cima de tudo; andar cancela
let GES=null;function gesto(id,v=1,de=0,ate=1,o={}){if(MOVI[id])GES={id,t:MOVI[id].d*de,v,f:MOVI[id].d*ate,...o}}
const passoM=(a,id,v,dt,L)=>a.fs=((a.fs||0)+v*dt/L)%1;
// pernas de quem anda: escolhe o passo e devolve o quadro certo para a velocidade
function andaM(o,a,v,dt,op={}){const f=o.per.sx,e=o.g.scale.y||1;v/=e;const era=a.cor,cor=v>(era?1.75:2.15);a.cor=cor;let id=cor?'run':op.id||(f?'walk-female':'walk'),L=cor?lerp(2.1,2.9,cl((v-2)/3.4)):lerp(.95,1.4,cl(v/2));if(op.id&&cor&&op.so){id=op.id;L=op.L||1.7}passoM(a,id,v*(op.re?-1:1),dt,L);return{id,t:a.fs*MOVI[id].d,amp:cor?lerp(.9,1.15,cl((v-2)/3.4)):lerp(1,1.32,cl(v/1.8))}}
const PARADO=['idle-a','idle-a','idle-foldarms','idle-a','idle-listening','idle-a','idle-foldarms'];
function quietoM(o,a,dt,noite){a.it=(a.it??o.p*3)+dt;const s=(floor(a.it/9)+floor(o.p*7))%PARADO.length,id=o.jeito||(S.chuva>0&&!SL&&!o.abrigo&&!DEN?'shiver':PARADO[s]);return{id,t:id==='shiver'?a.it*.6:a.it}}
const umaVez=(g,dt)=>{g.t+=dt*g.v;return g.t<g.f};
// NPC: morto, montado, ato marcado pela cena, gesto, andando, mirando ou parado
function quemA(o,a,dt,D){a.at=(a.at||0)+dt;if(CRI||o===bonM)return{id:'idle-a',t:o===bonM?0:a.at};if(o===EU)return quemEu(a,dt);
 if(o.morto)return{id:'death-a',t:min(4.5,o.morto*2.1),k:9};
 if(o.mm)return{id:null,mao:1,solto:1};
 if(o.gs&&o.gs.hit){if(umaVez(o.gs,dt))return{id:o.gs.id,t:o.gs.t,k:14,fim:o.w&&o.arma==='revolver'?poeArma:null};o.gs=null}
 if(o.nq>.3)return{id:o.mv>.4?'swim-fwd':'swim-idle',t:a.at,solto:1};
 if(o.ato){const t=o.ato;return{id:t.id,t:a.at*(t.v||1)+o.p,solto:t.solto,dz:t.dz,topo:t.topo,mao:t.mao,fim:t.fim}}
 if(o.gs){if(umaVez(o.gs,dt)&&!(o.mv>.3))return{id:o.gs.id,t:o.gs.t,k:8};o.gs=null}
 const v=o.mv||0,noite=S.h>20||S.h<5,arma=o.w&&o.luta>0;
 if(arma){const L=v>.1?andaM(o,a,v,dt,{re:0}):{id:o.mag>.4?'crouch-idle':o.arma==='revolver'?'pistol-idle-aim':'rifle-idle',t:a.at};return{...L,topo:1,mao:1,arma:o.w}}
 if(v>.08)return{...andaM(o,a,v,dt,{id:o.modo}),topo:o.w&&o.arma!=='revolver'?1:0,mao:1,arma:o.w&&o.arma!=='revolver'?o.w:null,fim:o.w&&o.arma==='revolver'?poeArma:null};
 a.fs=0;if(D<6&&!o.oi&&!o.luta&&!o.sent&&D>1&&MOVI.greeting&&!o.w){o.oi=1;if(o.p%1<.6)o.gs={id:'greeting',t:.3,v:1.5,f:3.6}}if(D>25)o.oi=0;
 if(o.w&&o.arma!=='revolver')return{id:'rifle-idle',t:a.at,topo:1,mao:1,arma:o.w};
 return{...(o.fala>0&&(o.fala-=dt)>0?{id:'idle-talking',t:a.at}:D<3&&!o.jeito?{id:'idle-listening',t:a.at}:quietoM(o,a,dt,noite)),fim:o.w?poeArma:null}}
// revólver na mão acompanha a mão gravada
const poeArma=a=>{const o=a.o,W=o===EU?AW[S.arm.sel]:o.w;if(!W)return;gua(a,W);naMao(o,W)};
const gua=(a,W)=>{(a.gd||=[]).push([W,W.position.clone(),W.quaternion.clone()])};
// ---------- o jogador
const PONTA={'chop-tree':[-.3,.78],mining:[.12,.86],hammering:[-.13,.6],'chop-wood':[-.02,.9],'shovel-dig':[.2,.85]},DOISM={mining:-.27,'chop-wood':-.27,'shovel-dig':.42,'fishing-cast':-.24,'fishing-catch':-.24};
// mão esquerda segura o cabo da ferramenta que está na direita
const maoCabo=g=>a=>{const G=a.G,P=a.P,I=IXA,h=I['hand.R'],w=I['hand.L'],p=giraV(G,h*4,.04,-.075,g,v1A),q=giraV(G,w*4,-.04,-.075,0,v2A),T=[P[h*3]+p[0]-q[0],P[h*3+1]+p[1]-q[1],P[h*3+2]+p[2]-q[2]],e=I['forearm.L'],H=G.slice(w*4,w*4+4);dobra2(a,I['upper_arm.L'],e,w,a.M.la,a.M.lb,T,[P[e*3]+.12,P[e*3+1]-.1,P[e*3+2]]);G.set(H,w*4);dedoP(a,'L')};
const GOLPM=[['sword-regular-a',.05,1],['sword-regular-b',.05,1],['dagger-stab',.12,.7],['sword-regular-c',.1,.8]];
let ferV=null,parT=0;
function quemEu(a,dt){const P=S.eu,pu=PU,v=S.mont?0:EU.mv||0;ferV=null;soZ(EU);if(CHZ&&CHZ.z)return trancaM(a,CHZ.z,CHZ.id,CHZ.at);
 if(pu){const d=quemPU(a,dt);if(d)return d}
 if(EU.mm)return EU.mv<.3&&!MI.on?{id:'mount-idle',t:a.at,topo:1,mao:1,solto:1,hip:.935,k:4}:{id:null,mao:1,solto:1,k:4};
 if(ndQ>.45&&!S.bordo)return{id:v>.5?'swim-fwd':'swim-idle',t:v>.5?passoM(a,'swim-fwd',v,dt,1.9)*MOVI['swim-fwd'].d:a.at,solto:1,k:4};
 if(S.bordo&&S.bordo.l)return C.senta?{id:null,mao:1,solto:1}:{id:'idle-a',t:a.at,topo:1,mao:1};
 if(SBI)return prog>0&&atual&&atual.t==='Rezar'?{id:'pray',t:a.at,k:4}:{id:a.at%26>15?'sitting-talking':'sitting-idle',t:a.at,k:4,dz:.27};
 if(CHAO_)return{id:CHAO_,t:a.at,k:4};
 // luta
 if(MI.on){const A=Arm(),k=S.arm.sel,W=AW[k];
  if(FAV&&k==='faca')return{id:'knife-throw',t:FAV.t*1.05,k:14,fim:poeBranca};
  const anL=!(MI.gs>0||k==='punho')?null:MI.lu>0&&v<2.4?andaM(EU,a,2.5,dt):v>.1?ladoM(a,v,dt):null;
  if(k==='punho'){const per=anL&&anL.id?anL:null;if(MI.gs>0){const q=SOCO[MI.gn%3],D=MOVI[q[0]].d,g=MI.gs;return{id:q[0],t:D*(g<.46?lerp(.04,q[3],g/.46):lerp(q[3],.9,(g-.46)/.54)),k:18,per:q[0]==='kick-front'?null:per}}return{id:'punch-jab',t:.03+.025*sin(a.at*3.2),k:9,per}}
  if(A.br){if(MI.gs>0){const [id,d0,ap]=A.duas?['chop-wood',.955,1]:MI.gn%5===0&&(MI.gt||0)<2?['sword-regular-combo',.42,.72]:GOLPM[MI.gt||0],D=MOVI[id].d;return{id,t:A.duas?((d0+MI.gs*.75)%1)*D:D*lerp(d0,ap,MI.gs),k:14,fim:poeBranca,per:anL&&anL.id?anL:null,pos:A.duas?maoCabo(-.2):null}}
   if(v<.1)return MI.k<.95&&!A.duas?{id:'weapon-draw',t:MOVI['weapon-draw'].d*lerp(.35,.95,MI.k),k:14,fim:poeBranca}:{id:'idle-sword',t:a.at,fim:poeBranca,pos:A.duas?maoCabo(-.2):null,k:8};
   return{...ladoM(a,v,dt),topo:1,mao:1,arma:W,k:8}}
  if(MI.rec>0&&k==='revolver'&&v<.1)return{id:'pistol-reload',t:MOVI['pistol-reload'].d*(1-MI.rec/A.rec),fim:poeArma,k:10};
  return{...(v>.1?ladoM(a,v,dt):{id:k==='revolver'?MI.co>.12?'pistol-shoot':'pistol-idle-aim':MI.co>.12?'rifle-fire':'rifle-idle',t:MI.co>.12?.2:a.at}),topo:1,mao:1,arma:W,k:8}}
 if(GES&&v<.7){if(umaVez(GES,dt))return{id:GES.id,t:GES.t,k:GES.k||8,...(GES.d||{})};GES=null}else if(v>=.7)GES=null;
 // trabalho: enquanto o botão está apertado
 const fr=window.__fer||(prog>0&&atual&&atual.fer);
 if((prog>0&&atual||window.__fer)&&!S.mont){const T=window.__ft||(atual?atual.t:''),m=acaoM(T);if(m){let [,id,vv]=m;
   if(id==='pesca'){const p=prog%1,s1=.36,s2=.8;ferV=p>=s1&&p<s2?'varaE':'vara';return p<s1?{id:'fishing-cast',t:p/s1*2.6,fim:poeFer,pos:maoCabo(DOISM['fishing-cast'])}:p<s2?{id:'fishing-reel',t:a.at,fim:poeFer}:{id:'fishing-catch',t:(p-s2)/(1-s2)*1.6,fim:poeFer,pos:maoCabo(DOISM['fishing-catch'])}}
   if(id==='chop-tree'&&!fr)id='farm-harvest';if(id==='chop-tree'&&/grossa|gigante/.test(T))id='chop-wood';
   if(!LACO.has(id)&&(atual?atual.s:1)<=.95&&!window.__ft){if(a.ua!==T){a.ua=T;gesto(id,vv*1.25,id==='open-door'?.35:0,id==='open-door'?.8:1)}}
   else{const M=MOVI[id];a.tf=(a.tm===id?a.tf:0)+dt*vv/M.d;a.tm=id;const b=BATE[id],f0=a.b0??0;if(LACO.has(id)||a.tf<1)a.tf%=1;else a.tf=id==='confused'?.99:a.tf%1;if(b&&fr&&(f0<b&&a.tf>=b))baque(id,a);a.b0=a.tf;ferV=fr==='balde'&&id==='farm-watering'?'regador':fr||null;return{id,t:a.tf*M.d,k:7,fim:poeFer,pos:fr&&DOISM[id]?maoCabo(DOISM[id]):null,h:id==='sleeping'?null:undefined}}}}
 else a.ua=null;if(!(prog>0)){a.tm=null;a.b0=0}
 const carga=S.ent&&!S.mont&&!S.bordo&&!nadando||CXA,lu_=lampOn();
 if(carga){ferV='caixa';return v>.08?{...andaM(EU,a,v,dt,{id:'walk-carry'}),id:'walk-carry',fim:poeCx}:{id:'walk-carry',t:a.fs*MOVI['walk-carry'].d,fim:poeCx}}
 const furt=SL&&!SL.aberta&&SL.vasc&&!abertaD(SL)||dnI&&S.h>21,bebo=(S.beb||0)>0;
 if(v>.08){parT=0;const op=bebo?{id:'drunk-walk'}:S.vida<35||S.ene<6||S.doe>0?{id:'walk-injured'}:furt?{id:v<1.1?'crouch-walk':'walk-stealth',so:1,L:1.3}:{};const d=andaM(EU,a,v,dt,op);if(vrM&&!S.mont){ferV='vara';d.topo=1;d.mao=1}else if(lu_&&d.id!=='run'){ferV='lamp';d.pos=lampB}else if(lu_){ferV='lamp';d.pos=lampB}return d}
 a.fs=0;parT+=dt;if(vrM){ferV='vara';return{id:'idle-a',t:a.at,topo:1,mao:1}}
 if(lu_){ferV='lamp';return{id:'idle-lantern',t:a.at,k:5}}
 if(furt)return{id:'crouch-idle',t:a.at,k:4};
 if(bebo&&parT>3&&S.beb>55)return{id:'tired-hunched',t:a.at*.6,k:2};
 if((S.ene<5||S.fome<3||S.sede<3)&&parT>1)return{id:'tired-hunched',t:a.at,k:3};
 if(S.chuva>0&&!SL&&!DEN&&!dnI&&parT>4)return{id:'shiver',t:a.at*.6,k:3};
 return{id:parT>14&&floor(parT/9)%3===1?'idle-foldarms':'idle-a',t:a.at,k:6}}
const abertaD=s=>!s.vasc||!emCasaC();
// mirando: de lado, de costas ou de frente
function ladoM(a,v,dt){const y=EU.myl||0,r=wr(atan2(mvx,mvz)-S.eu.r);if(S.mont)return{id:null};if(abs(r)>.85&&abs(r)<2.3){const id=r>0?'strafe-left':'strafe-right';return{id,t:passoM(a,id,v,dt,.95)*MOVI[id].d}}return andaM(EU,a,v,dt,{re:abs(r)>=2.3})}
// lampião na mão enquanto anda: só o braço direito do movimento de segurar
const lampB=a=>{const c=MOVI['idle-lantern'];if(!c)return;leMov(c,a.at,a.N);const I=IXA,G=a.G;for(const n of ['shoulder','upper_arm','forearm','hand','dedos','dedos2','polegar']){const i=I[n+'.R'];mulQ(G,i*4,G,PAA[i]*4,a.N,i*4)}const J=a.M.J,P=a.P;for(const n of ['upper_arm','forearm','hand','dedos','dedos2','polegar']){const i=I[n+'.R'],p=PAA[i];giraV(G,p*4,J[i*3]-J[p*3],J[i*3+1]-J[p*3+1],J[i*3+2]-J[p*3+2],v0A);for(let k=0;k<3;k++)P[i*3+k]=P[p*3+k]+v0A[k]}};
// o que está na mão aparece junto com a pose
const poeBranca=a=>{const W=AW[S.arm.sel];if(!W)return;gua(a,W);gN.multiplyMatrices(maoRaiz(EU,EU.bD),EBI);gN.decompose(W.position,W.quaternion,eV)};
const poeFer=a=>{},poeCx=a=>{const h=IXA['hand.R']*3,w=IXA['hand.L']*3,P=a.P;gua(a,CXM);CXM.position.set((P[h]+P[w])/2,(P[h+1]+P[w+1])/2-.02,(P[h+2]+P[w+2])/2+.2);osQ(a,IXA['chest-1'],CXM.quaternion)};
function verFer(){for(const k in mao)mao[k].visible=false;const k=S.mont||nadando?null:ferV;varaE.visible=k==='varaE';CXM.visible=k==='caixa';if(k&&mao[k])mao[k].visible=true}
// batida: som, lasca e tremida no instante em que a ponta encosta
function baque(id,a){SOM.bate();const o=atual,x=o&&o.x!=null?o.x:S.eu.x+sin(S.eu.r)*.9,z=o&&o.z!=null?o.z:S.eu.z+cos(S.eu.r)*.9,d=hypot(x-S.eu.x,z-S.eu.z)||1,R=min(d-.2,o&&o.R||.3),px=x-(x-S.eu.x)/d*R,pz=z-(z-S.eu.z)/d*R,y=eu.position.y+(id==='chop-tree'?1.25:id==='shovel-dig'?.1:.5),c=id==='mining'?[0xb9b4ac,0xd9d2c4]:id==='shovel-dig'?[0x9c6a45,0x7a5236]:[0xd9b77a,0x8d6a46];for(let i=0;i<7;i++)pof(px,y,pz,(random()-.5)*2.2-(x-S.eu.x)/d,1+random()*1.8,(random()-.5)*2.2-(z-S.eu.z)/d,.5,.05+random()*.05,c[i%2]);BAQ={x,z,t:.22,id};navigator.vibrate&&navigator.vibrate(12)}
let BAQ=null;
// vira para o que está fazendo e fica à distância certa da ferramenta
function alinha(dt){if(!(prog>0)||!atual||atual.x==null||S.mont||S.bordo||DEN||SBI)return;const P=S.eu,dx=atual.x-P.x,dz=atual.z-P.z,D=hypot(dx,dz);if(D<.3)return;const m=acaoM(atual.t),id=m&&(m[1]==='chop-tree'&&/grossa|gigante/.test(atual.t)?'chop-wood':m[1]),p=atual.fer&&PONTA[id],k=min(1,dt*9);P.r=wr(P.r+wr(atan2(dx,dz)-(p?atan2(p[0],p[1]):0)-P.r)*k);if(p&&id!=='shovel-dig'){const al=(atual.R??raioAl(atual.x,atual.z))+hypot(p[0],p[1])-.1,q=(al-D)*min(1,dt*6);P.x-=dx/D*q;P.z-=dz/D*q;bate(P,.3)}}
const raioAl=(x,z)=>{let r=.4;for(const q of SOL.get(K8(floor(x/8)+99,floor(z/8)+99))||[])if(hypot(q.x-x,q.z-z)<.6&&q.R>0)r=q.R;for(const o of OBS)if(o.r>r&&abs(o.x-x)<.5&&abs(o.z-z)<.5)r=o.r;return min(r,2.1)};

// ferramenta na mão de quem trabalha
function poeNaMao(o,k){if(o.fk===k)return;o.fk=k;if(o.fm)o.fm.parent.remove(o.fm);o.fm=null;if(!k)return;const m=o.fm=mod(k,o.bD.m);m.position.set(.032,-.078,k==='martelo'?.1:.14);m.rotation.x=PI/2}
