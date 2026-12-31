
// ===================== FROTA: embarcações do jogador, carga, avaria, água, balas e estaleiro =====================
// S.fr = {l:[embarcação], at: qual está no mar (-1 = nenhuma)}. Embarcação: k classe, c casco, v velas, vt tipo de vela, m mastros, a água (tudo 0 a 100),
// p porão, b baú do comandante, n canhões, bp/bi balas, mu bala escolhida, sg seguro, st 'mar' | 'doca' | 'fundo'
Object.assign(IC,{navio:'M54 338h404l-50 96H112z M242 52h28v262h-28z M286 82c74 46 124 122 136 212H286z M226 110v184H92c16-78 68-142 134-184z',casco:'M44 214h424l-54 176c-94 42-222 42-316 0z M236 90h40v104h-40z',vela:'M250 46c120 92 172 194 182 334H250z M226 118v262H92c12-114 62-196 134-262z M56 410h400v36H56z',mastro:'M238 36h36v440h-36z M112 104h288v28H112z M146 228h220v28H146z M176 452h160v24H176z',corda:'M256 84a166 166 0 1 0 .1 0z M256 168a82 82 0 1 1 -.1 0z M356 380l92 66-24 32-98-70z',lona:'M88 132h336v64H88z M88 216h336v64H88z M88 300h336v72c-112 44-224 44-336 0z',bomba:'M208 56h96v44h-30v56h72v252H166V156h72v-56h-30z M366 226h82v130h-42v-86h-40z',especiaria:'M168 74h176v54H168z M148 148h216l22 62v186c0 32-24 54-52 54H178c-28 0-52-22-52-54V210z',balap:'M256 34c74 84 96 166 96 268v140H160V302c0-102 22-184 96-268z',balai:'M256 92a164 164 0 1 0 .1 0z',seguro:'M256 36l186 62c0 174-52 300-186 384C122 398 70 272 70 98z',seta:'M300 90v110h140v112H300v110L90 256z'});
IC.acucar='M196 60c40 20 80 20 120 0l-22 74h-76z M212 150h88c74 50 122 130 122 210 0 66-60 96-166 96S90 426 90 360c0-80 48-160 122-210z';IC.rum=IC.garrafa;IC.tecido=IC.lona;
Object.assign(NOME,{corda:'Corda',lona:'Lona',bomba:'Bomba manual',acucar:'Açúcar',rum:'Rum',tecido:'Tecido',especiaria:'Especiaria'});Object.assign(VENDE,{acucar:3,rum:5,tecido:8,especiaria:14});
const VTIPO=[{n:'Remendada',v:.9,d:3,$:20},{n:'Algodão',v:1,d:8,$:60},{n:'Linho grosso',v:1.05,d:15,$:140},{n:'Lona de corsário',v:1.1,d:10,$:260}];
const PROF={carp:{n:'Carpinteiro naval',i:'serra',$:150,d:'conserta melhor em alto-mar'},canhao:{n:'Artilheiro',i:'canhao',$:120,d:'recarrega mais rápido'},velas:{n:'Mestre de velas',i:'vela',$:100,d:'manobra e poupa a vela'},vigia:{n:'Vigia',i:'luneta',$:80,d:'vê a carga no mapa'}};
function novaNau(k,n=0){const c=CLS[k];return{k,c:100,v:100,vt:1,m:Array(c.mast).fill(100),a:0,p:{},b:{},n:n||({medio:6,explora:2,combate:6,corvo:6,carrasco:14}[k]||0),bp:k==='bote'?0:20,bi:k==='bote'?0:10,mu:'p',sg:0,st:'doca'}}
if(!S.fr){S.fr={l:[Object.assign(novaNau('medio'),{st:'mar'})],at:0};S.meta+=2}S.prof||={};
if(S.fr.at>=0&&S.fr.l[S.fr.at]?.st==='fundo')S.fr.at=-1;if(S.bordo&&!(S.fr.at>=0))S.bordo=null;
function nauA(){return S.fr&&S.fr.at>=0?S.fr.l[S.fr.at]:undefined}
const noPorto=()=>{const A=nauA();return A&&hypot(S.nav.x-6,S.nav.z-268)<48},soma=o=>Object.values(o).reduce((a,n)=>a+ceil(n/10),0),mastA=A=>A.m.length?min(...A.m):100;
// ---------- quanto a embarcação rende com o que tem hoje
function efN(A){const c=CLS[A.k];let s=1;if(!c.remos){const v=A.v;s=(v>60?1:v>30?lerp(.5,1,(v-30)/30):v>0?.5:0)*VTIPO[A.vt].v;s*=c.mw.reduce((q,w,i)=>q+(A.m[i]>0?w:0),0)}return s*(1-.45*A.a/100)*(1-.15*min(1,soma(A.p)/c.porao))}
function danoN(p,tp,on){const A=nauA();if(!A||p<=0)return;const a=A.c;A.c=max(0,A.c-p);if(on)novoFuro(A.fu||=[],on[0],on[1],on[2],(C.oz>5?.95:.42)*(tp==='i'?.7:1));if(on&&(fgA||0)<performance.now()&&vazaA(A,NAU.F,C)>0){fgA=performance.now()+25000;aviso('O casco furou. Está entrando água.',4)}else if(a>0&&A.c<=0)aviso('O casco se foi. Abandone o navio!',5);else if(a>30&&A.c<=30)aviso('Casco muito avariado! Conserte ou volte ao porto.',4.5);NAU.roll+=(random()-.5)*.06;hudT_=0}
let hudT_=0,avG=0;
// com amigo na sala o mar não para por causa de uma tela aberta: é o mesmo mundo
const mareP=()=>!painel||JJ.on&&JPS.size>0;
function avariaN(dt,A,f){if(!S.bordo){return}const c=CLS[A.k];NAU.rc=max(0,NAU.rc-dt);
  if(rodando&&mareP()){if(!c.remos&&NAU.ve&&NAU.v>1){const a=A.v;A.v=max(0,A.v-dt/(VTIPO[A.vt].d*600)*100*(.6+.8*VTO.f*VTO.f)*(S.prof.velas?.7:1));if(a>30&&A.v<=30)aviso('As velas estão rasgando. Troque no estaleiro.',4)}
    for(let i=0;i<A.m.length;i++)if(A.m[i]>0&&A.m[i]<30&&VTO.f>.8&&NAU.v>5&&random()<dt*.015)quebraM(A,i);
    const vz=vazaA(A,NAU.F,C);if(vz>0){A.a=min(100,A.a+dt*vz);avG-=dt;if(A.a>45&&avG<0){avG=20;aviso(A.a>75?'Está quase afundando! Tire a água.':'Tem muita água a bordo.',3.5)}if(A.a>=100){afundaN(A);return}}}
  hudT_-=dt;if(hudT_<0){hudT_=.2;hudN()}
  // onda que passa por cima da borda entra no barco: carregado e com mar forte, molha
  if(rodando&&mareP()&&NAU.F?.ok&&!NAU.nf){const F=NAU.F,T=aguaU.t.value;let e=0,X,Z;for(const [x,z] of [[-1,0],[1,0],[-.8,.6],[.8,.6],[-.9,-.7],[.9,-.7],[0,1.12]]){const b=z*C.oz,B_=bdN(C,b),a=x*B_[1],[u,v]=nvM(a,b),h=onda(u,v,T)-(F.y+a*F.q-b*F.p+B_[2]);if(h>e){e=h;X=u;Z=v}}if(e>.02&&A.a<96){A.a=min(98,A.a+dt*min(e,.5)*(C.oz>5?14:34));if(random()<dt*16)pof(X,AG+onda(X,Z,T)+.15,Z,(random()-.5)*2,1+random()*2,(random()-.5)*2,.9,.14+random()*.1,0xf4fffb);if((NAU.ag=(NAU.ag||0)-dt)<0&&A.a>6){NAU.ag=25;aviso('Está entrando água pela borda.',3)}}}}
function quebraM(A,i){A.m[i]=0;sfx('mastro');aviso('Um mastro caiu e levou as velas dele!',4);NAU.roll+=.12;for(let k=0;k<14;k++){const [x,z]=nvM((random()-.5)*3,random()*5-2);pof(x,AG+4+random()*5,z,(random()-.5)*4,random()*3,(random()-.5)*4,1.2,.12+random()*.1,k%3?0xa9713d:0xf1e2c0)}hudT_=0}
function afundaN(A){if(TRO||A.st==='fundo')return;const n=CLS[A.k].n,sg=A.sg;A.st='fundo';som(120,1.2,'sawtooth',.08,40);for(let k=0;k<26;k++){const [x,z]=nvM((random()-.5)*C.ox*2,(random()-.5)*C.oz*2);pof(x,AG+.2,z,(random()-.5)*3,1.5+random()*4,(random()-.5)*3,1.8,.2+random()*.3,0xf4fffb)}
  // sobra coisa boiando, para quem quiser voltar e recolher
  for(let i=0;i<4;i++){const a=i*1.57+random(),m=mod(i%2?'barril':'tralha');m.scale.setScalar(i%2?1.3:.8);const [x,z]=nvM(cos(a)*(C.ox+2+random()*3),sin(a)*(C.oz*.7+random()*2));CXS.push({x,z,k:'madeira',n:2,m,t:0})}
  NAU.nf=.01;NAU.v*=.3;setTimeout(()=>breu(()=>{NAU.nf=0;S.bordo=null;NAU.v=NAU.w=0;for(const k in A.p)A.p[k]=sg?floor(A.p[k]/2):0;A.sg=0;A.c=0;A.a=0;S.fr.at=-1;Object.assign(S.eu,{x:-3,z:222,r:PI});S.mont=false;vel=0;camOk=false;CAM.d=15;TP.k=null;modoB();salvar();aviso(n+' afundou. '+(sg?'O seguro salvou metade da carga. ':'')+'O estaleiro faz o reboque.',7)}),2300)}
// ---------- carga
const cabeP=(A,k,n)=>{const c=CLS[A.k],h=A.p[k]||0;return cl(n,0,ceil(h/10)*10-h+(c.porao-soma(A.p))*10)};
function carga(k,n){const A=nauA();if(!A)return 0;const q=cabeP(A,k,n);if(q>0){A.p[k]=(A.p[k]||0)+q;flut(k,'+'+q);SOM.ok()}if(q<n)aviso('O porão encheu.',2.5);return q}
function saqueB(){const r=random(),k=r<.4?'acucar':r<.7?'rum':r<.9?'tecido':'especiaria';carga(k,k==='especiaria'?2+floor(random()*3):4+floor(random()*5));if(random()<.5)setTimeout(()=>carga(random()<.5?'corda':'lona',1+floor(random()*2)),500)}
// ---------- sentado: remando no botinho ou com a cana do leme no barco
const hB_=new V3(),oB_=new V3();
function sentaB(B){const y0=C.senta+.1-.95;nv.localToWorld(eu.position.set(0,y0,B.z));eu.quaternion.copy(nv.quaternion).multiply(qB.setFromEuler(eB.set(0,0,0)));const o=EU;if(o.saia)o.saia.visible=false;P1(o.pE,-1.42,0,.1,1.25);P1(o.pD,-1.42,0,-.1,1.25);o.q.rotation.set(0,0,0);o.q.position.y=o.b.position.y=.95;const l=C.remos?sin(NAU.rm||0)*.2*(NAU.ri||0):0;o.b.rotation.set(.08+l,0,0);o.c.rotation.set(-.05-l,0,0);
  if(C.remos)for(const m of C.remos){hB_.set(-.58,0,0).applyEuler(m.rotation).add(m.position);const h=pega(hB_.x,hB_.y-y0,hB_.z-B.z,[0,.6,.8],[m.s*-.3,-.5,.8],m.s>0?-1:1);alcanca(o,m.s>0?o.bE:o.bD,h,1,m.s*.6,-1,-.2)}
  else{const L=C.leme,q=sin(L.rotation.y),w=cos(L.rotation.y);alcanca(o,o.bD,pega(q*1.0-.04,1.25+.3-y0,-3.85+w*1.02-B.z,[0,.4,.9],[.2,-.6,.7],1),1,-.6,-1,-.2);P1(o.bE,-.75,0,.15,-.7)}}
// a pá entra, empurra a água para trás e sai: o bote ganha um tranco por remada e desliza entre uma e outra.
// para virar, o remo de fora puxa mais; em curva fechada o de dentro rema ao contrário
function remada(dt,f,da,ef,ms){NAU.ri=(NAU.ri||0)+((f>0?1:0)-(NAU.ri||0))*min(1,dt*5);const p=NAU.rm||0,na=max(0,-sin(p))*NAU.ri;NAU.px=na;let F=0;for(const m of C.remos){m.f=(m.f??1)+((f>0?cl(1-m.s*da*.95,-.8,1):1)-(m.f??1))*min(1,dt*5);F+=m.f*.5}
  const v=NAU.v,r=.18+.1*v*v;NAU.v=max(0,v+dt*(na*7.4*f**.8*F*ef-(v>0?r:0))/ms)}
function rema(dt,f){const a=NAU.rm||0,k=NAU.ri||0;NAU.rm=a+dt*(2.5+1.5*f+NAU.v*.14)*(k>.03?1:0);const p=NAU.rm,na=sin(p)<0;NAU.F.vp+=(na?-1:1)*dt*.05*k;
  for(const m of C.remos){const e=m.f??1,g=cos(p)*.55*k*e,d=na?-.2-.44*Math.sqrt(-sin(p))*k:-.2+.12*sin(p)*k;m.rotation.set(0,(m.s>0?0:PI)+m.s*g,d);const R_=1.5*cos(d),x=m.s*(.84+R_*cos(g)),z=.42-R_*sin(g);
   if(k<.4)continue;const [X,Z]=nvM(x,z),r=S.nav.r,em=-sin(a);
   if(sin(a)>0&&na){som(420,.09,'triangle',.025,160);for(let i=0;i<4;i++)pof(X,AG+onda(X,Z,aguaU.t.value)+.08,Z,(random()-.5)*1.2,.8+random()*1.1,(random()-.5)*1.2,.6,.07+random()*.05,0xf4fffb)}
   if(na&&random()<dt*14)pof(X,AG+onda(X,Z,aguaU.t.value)+.05,Z,-sin(r)*1.8*e+(random()-.5)*.5,.35+random()*.4,-cos(r)*1.8*e+(random()-.5)*.5,.7,.07,0xe6fbf6);
   if(em>0&&!na)poca(X,Z,-sin(r)*1.5*e,-cos(r)*1.5*e,.95,m.s);
   if(!na&&random()<dt*5)pof(X,AG+.45,Z,0,-.2,0,.45,.045,0xf4fffb)}}
// ---------- botões no mar
const TBALA={p:{n:'Penetrante',i:'balap'},i:{n:'De impacto',i:'balai'}},corN=v=>v>60?'#8fbf4a':v>30?'#f0a732':'#e2452a';
{const b=document.createElement('button');b.className='r';b.id='barco';b.setAttribute('aria-label','Barco');b.innerHTML=ic('navio')+'<kbd>N</kbd>';b.onclick=()=>{if(rodando&&!painel&&S.bordo)abre('barco')};$('act').appendChild(b);
 addEventListener('keydown',e=>{if(!rodando||painel||!S.bordo||e.repeat)return;if(e.code==='KeyN')abre('barco');if(e.code==='KeyR')trocaB()})}
function trocaB(){const A=nauA();if(!A||!C.CANH.some(c=>c.visible))return;A.mu=A.mu==='i'?'p':'i';clique(900);flut(TBALA[A.mu].i,TBALA[A.mu].n);hudN()}
let hN_='';function hudN(){const A=nauA();if(!A||!S.bordo)return;const p=min(A.c,CLS[A.k].remos?100:A.v,mastA(A),A.a>50?20:A.a>15?50:100),k=A['b'+A.mu],tem_=C.CANH.some(c=>c.visible),r=NAU.rc>0?Math.round((1-NAU.rc/NAU.rt)*100):100,h=[A.k,p|0,A.mu,k,tem_,r].join();if(h===hN_)return;hN_=h;document.body.classList.toggle('semcanhao',!tem_);const b=$('barco');b.style.setProperty('--v',p);b.style.setProperty('--c',corN(p));b.classList.toggle('mal',p<=30);b.classList.toggle('meio',p<=60&&p>30);const a=$('arma');a.querySelector('span').innerHTML=ic('canhao')+`<em>${ic(TBALA[A.mu].i)}${k}</em>`;a.setAttribute('aria-label','Disparar canhões');a.style.setProperty('--v',r)}
// ---------- painel do barco
const barraN=(i,n,v,c=corN(v))=>`<div class="nb">${ic(i)}<span>${n}</span><u style="--v:${v};--c:${c}"></u><b>${Math.round(v)}%</b></div>`,barrasN=A=>`<div class="nbs">${barraN('casco','Casco',A.c)}${CLS[A.k].remos?'':barraN('vela','Velas',A.v)+barraN('mastro','Mastros',mastA(A))}${barraN('sede','Água',A.a,'#3b8fb0')}</div>`;
const bt=(cmd,i,n,pr,des,q='',cst='')=>`<button class="t" data-fr="${cmd}" ${des?'disabled':''}>${q!==''?`<b>${q}</b>`:''}${i.startsWith('n_')?`<img class="ic" alt="" src="${THUMB[i]}">`:ic(i)}<span>${n}</span>${cst}${pr?`<span class="pr">${pr}</span>`:''}</button>`,cstN=c=>`<span class="cst">${Object.entries(c).map(([k,n])=>`<span class="${S.inv[k]+(nauA()?.p[k]||0)<n?'f':''}">${ic(k)}${n}</span>`).join('')}</span>`;
const temN=c=>Object.entries(c).every(([k,n])=>S.inv[k]+(nauA()?.p[k]||0)>=n),gastaN=c=>{const P=nauA().p;for(const k in c){const a=min(P[k]||0,c[k]);if(a)P[k]-=a;S.inv[k]-=c[k]-a}};
const REP={casco:{i:'casco',n:'Consertar casco',c:{madeira:2,ferro:1,corda:1},ate:60,q:12},velas:{i:'vela',n:'Remendar velas',c:{lona:2,corda:1},ate:60,q:15},mastro:{i:'mastro',n:'Amarrar mastro',c:{madeira:3,ferro:1,corda:2},ate:60,q:15},emer:{i:'casco',n:'Remendo no casco',c:{madeira:2},ate:60,q:6}};
function podeRep(A){const L=[];if(S.prof.carp){if(!CLS[A.k].remos&&A.v<60)L.push('velas');if(A.m.some(m=>m>0&&m<60))L.push('mastro')}return L}
function painelB(){const A=nauA();if(!A)return'';if(XF.a)return painelCa();const c=CLS[A.k],no=soma(A.p),L=podeRep(A);let h=barrasN(A),a='';
  if(A.a>0)a+=bt('balde','balde','Tirar água com balde','')+(S.inv.bomba&&S.prof.carp?bt('bomba','bomba','Bomba manual',''):'');
  for(const k of L){const r=REP[k];a+=bt('rep:'+k,r.i,r.n,'',!temN(r.c),'',cstN(r.c))}
  if(C.CANH.some(x=>x.visible))a+=bt('mu',TBALA[A.mu].i,'Bala '+TBALA[A.mu].n.toLowerCase(),'trocar',false,A['b'+A.mu]);
  if(!noPorto()&&(efN(A)<.2||A.c<30||A.a>40))a+=bt('reb','ancora','Pedir reboque','$'+reb(A));
  if(!C.remos&&S.bordo)a+=bt('anc','ancora',A.an?'Recolher a âncora':'Lançar a âncora','');
  if(a)h+=`<div class="gr acn">${a}</div>`;
h+=`<div class="sep">${ic('barril')}Porão ${no} de ${c.porao}${c.bau&&S.bordo?', baú '+soma(A.b)+' de '+c.bau:''}</div><div class="gr">${bt('xa:1','saco','Ver e trocar a carga','')}</div>`+painelBo();return h}
let BAUM=0;
// ---------- estaleiro
let EP='';const precoV=(A,i)=>ceil(VTIPO[i].$*(CLS[A.k].vp||1)),reb=A=>max(10,Math.round(CLS[A.k].$*.1)),segu=A=>max(5,Math.round(CLS[A.k].$*.05));
function revN(A){const c=CLS[A.k];return ceil(c.$*.0012*(100-A.c)+(c.remos?0:precoV(A,A.vt)*.005*(100-A.v))+c.$*.0006*A.m.reduce((a,m)=>a+100-m,0)+A.a*.02)}
function painelE(){const A=nauA(),aq=A&&noPorto(),nome=A?CLS[A.k].n:'',sep=(i,t)=>`<div class="sep">${ic(i)}${t}</div>`,volta=`<button class="volta" data-fr="ep:">${ic('seta')}Voltar</button>`,longe='<span>Traga a embarcação para o cais do porto primeiro.</span>',nada='<span>Você não tem embarcação no mar.</span>';
  if(!EP)return(A?sep('navio',nome+(aq?'':' (longe do porto)'))+barrasN(A):'')+`<div class="gr seis">${bt('ep:rev','martelo','Revisão completa',aq?(revN(A)?'$'+revN(A):'em dia'):'')}${bt('ep:vel','vela','Velas','')}${bt('ep:can','canhao','Canhões e itens','')}${bt('ep:doc','ancora','Docagem','')}${bt('ep:emb','navio','Embarcações','')}${bt('ep:qua','certo','Qualificação','')}${bt('ep:ban','vela','Bandeira e vela','')}</div>`;
  let h=volta;
  if(EP==='rev'){if(!aq)return h+(A?longe:nada);const p=revN(A);h+=sep('navio',nome)+barrasN(A)+`<div class="gr acn">${p?bt('rev','martelo','Consertar tudo','$'+p,S.din<p):'<span>Está tudo em dia.</span>'}</div>`}
  if(EP==='vel'){if(!aq)return h+(A?longe:nada);if(CLS[A.k].remos)return h+'<span>O botinho anda a remo.</span>';const at=floor(precoV(A,A.vt)*A.v/100*.5);h+=sep('vela','Hoje: '+VTIPO[A.vt].n.toLowerCase()+', '+Math.round(A.v)+'%')+`<div class="gr">${VTIPO.map((v,i)=>{const p=precoV(A,i)-at,eq=i===A.vt&&A.v>97;return bt('vela:'+i,'vela',v.n,eq?'em uso':p>0?'$'+p:'+$'+-p,eq||S.din<p,'',`<span class="nota">${v.v===1?'veloc. normal':(v.v>1?'+':'−')+Math.round(abs(v.v-1)*100)+'% veloc.'}<br>${v.d} dias no mar</span>`)}).join('')}</div><span>O preço já desconta a sua vela usada.</span>`}
  if(EP==='can'){if(aq&&CLS[A.k].CANH.length)h+=sep('canhao',`${nome}: ${A.n} de ${CLS[A.k].CANH.length} canhões`)+`<div class="gr">${A.n<CLS[A.k].CANH.length?bt('canh','canhao','Instalar canhão','$160',S.din<160):''}${bt('bala:p','balap','10 balas penetrantes','$30',S.din<30,A.bp)}${bt('bala:i','balai','10 balas de impacto','$40',S.din<40,A.bi)}</div>`;h+=sep('saco','Material')+`<div class="gr">${bt('item:corda','corda','Corda','$5',S.din<5,S.inv.corda)}${bt('item:lona','lona','Lona','$22',S.din<22,S.inv.lona)}${bt('item:madeira','madeira','Madeira','$5',S.din<5,S.inv.madeira)}${bt('item:bomba','bomba','Bomba manual',S.inv.bomba?'comprada':'$80',S.inv.bomba||S.din<80)}</div>`}
  if(EP==='doc'){h+=sep('ancora','Sua frota')+`<div class="gr">${S.fr.l.map((n,i)=>{const c=CLS[n.k],at=i===S.fr.at;return bt(n.st==='fundo'?'reboca:'+i:at?(aq?'guarda':'reb'):'usa:'+i,'n_'+n.k,c.n,n.st==='fundo'?'rebocar $'+reb(n):at?(aq?'guardar':'trazer $'+reb(n)):'levar ao cais',n.st==='fundo'?S.din<reb(n):at&&!aq?S.din<reb(n):false,'',`<span class="nota">${n.st==='fundo'?'afundou':at?'no mar':'na doca'}</span>`)}).join('')||'<span>Nenhuma ainda.</span>'}</div>`;const L=S.fr.l.map((n,i)=>[n,i]).filter(([n])=>n.st!=='fundo');if(L.length)h+=sep('seguro','Seguro: salva metade da carga se afundar')+`<div class="gr">${L.map(([n,i])=>bt('seg:'+i,'seguro',CLS[n.k].n,n.sg?'em dia':'$'+segu(n),n.sg||S.din<segu(n))).join('')}</div>`}
  if(EP==='emb'){h+=sep('navio','Comprar')+`<div class="gr">${Object.values(CLS).filter(c=>!c.pir).map(c=>bt('compra:'+c.k,'n_'+c.k,c.n,'$'+c.$,S.din<c.$,'',`<span class="nota">${c.gente>1?c.gente+' pessoas':'só você'}<br>porão ${c.porao} · veloc. ${c.vel}</span>`)).join('')}</div>`;const L=S.fr.l.map((n,i)=>[n,i]).filter(([n,i])=>n.st==='doca'||i===S.fr.at&&aq);if(L.length)h+=sep('moeda','Vender')+`<div class="gr">${L.map(([n,i])=>bt('vende:'+i,'n_'+n.k,CLS[n.k].n,VC===i?'tocar de novo: +$'+vale(n):'+$'+vale(n))).join('')}</div>`}
  if(EP==='ban')h+=painelBn();
  if(EP==='qua')h+=sep('certo','Licenças')+`<div class="gr">${Object.entries(PROF).map(([k,p])=>bt('prof:'+k,p.i,p.n,S.prof[k]?'você tem':'$'+p.$,S.prof[k]||S.din<p.$,'',`<span class="nota">${p.d}</span>`)).join('')}</div>`;
  return h}
let VC=-1;const vale=n=>floor(CLS[n.k].$*.5*(.3+.7*n.c/100));
function noCais(i){const n=S.fr.l[i];S.fr.at=i;n.st='mar';const c=CLS[n.k].cais;Object.assign(S.nav,{x:c[0],z:c[1],r:PI/2});NAU.v=NAU.w=0;NAU.ve=false;rt.length=0;vesteN(n.k);gunH=''}
function acFr(s){const [k,v]=s.split(':'),A=nauA(),paga=n=>{if(S.din<n)return false;S.din-=n;return true};if(k!=='vende')VC=-1;
  if(k==='ep'){EP=v;bdE=null;SOM.toque();$('pn').querySelector('.cp')&&($('pn').querySelector('.cp').scrollTop=0)}
  if(k[0]==='x'&&k.length===2){clicaX(k,v);hN_='';return}
  if(k==='rend'){acRend(v);return true}
  if(k==='balde'&&esgota(4))som(300,.16,'triangle',.06,120);if(k==='bomba'&&esgota(8))som(200,.3,'triangle',.07,90);if(k==='anc')ancora(A.an?0:1);
  if(k==='rep'){const r=REP[v];if(podeRep(A).includes(v)&&temN(r.c)){gastaN(r.c);[0,140,280].forEach(t=>setTimeout(SOM.bate,t));if(v==='velas')A.v=min(60,A.v+r.q);else if(v==='mastro')A.m=A.m.map(m=>m>0&&m<60?min(60,m+r.q):m);else A.c=min(r.ate,A.c+r.q)}}
  if(k==='mu')trocaB();if(k==='bnd')acBn(v);if(k==='hst'){A.bh=+v;SOM.ok();aviso(HAST[+v]+' no mastro.',2.5)}if(k==='rpa')trocaRp();if(k==='vot')abreVt(+v);if(k==='div')divideS();if(k==='pra'){const p=JPS.get(v);if(p&&p.qs){p.qs=0;certo(p,{k:'Z'});fecha();aviso(p.nome+' foi para a prancha.',3);return true}}
  if(k==='tira'){const n=min(10,A.p[v]||0);A.p[v]-=n;S.inv[v]+=n;SOM.toque()}if(k==='poe'){if(BAUM){const h=A.b[v]||0,n=cl(min(10,S.inv[v]),0,ceil(h/10)*10-h+(CLS[A.k].bau-soma(A.b))*10);A.b[v]=h+n;S.inv[v]-=n}else{const n=cabeP(A,v,min(10,S.inv[v]));A.p[v]=(A.p[v]||0)+n;S.inv[v]-=n}SOM.toque()}if(k==='btira'){const n=min(10,A.b[v]||0);A.b[v]-=n;S.inv[v]+=n;SOM.toque()}if(k==='bmodo')BAUM=1-BAUM;
  if(k==='rev'&&aqN()&&paga(revN(A))){A.fu=[];A.fv=[];A.c=A.v=100;A.m=A.m.map(()=>100);A.a=0;[0,140,280,420].forEach(t=>setTimeout(SOM.bate,t))}
  if(k==='vela'&&aqN()){const p=precoV(A,+v)-floor(precoV(A,A.vt)*A.v/100*.5);if(S.din>=p){S.din-=p;A.vt=+v;A.v=100;A.fv=[];SOM.ok()}}
  if(k==='canh'&&aqN()&&A.n<CLS[A.k].CANH.length&&paga(160)){A.n++;vesteN(A.k);SOM.bate()}if(k==='bala'&&aqN()&&paga(v==='p'?30:40)){A['b'+v]+=10;SOM.ok()}
  if(k==='item'&&paga({corda:5,lona:22,madeira:5,bomba:80}[v])){S.inv[v]++;SOM.ok()}
  if(k==='guarda'&&aqN()){A.st='doca';S.fr.at=-1;SOM.ok()}if(k==='usa'){if(A&&!noPorto())aviso('Traga a outra embarcação de volta primeiro.',3);else{if(A)A.st='doca';noCais(+v);SOM.meta()}}
  if(k==='reboca'){const n=S.fr.l[+v];if(paga(reb(n))){n.st='doca';n.c=25;n.a=0;n.m=n.m.map(m=>max(m,35));if(!nauA())noCais(+v);SOM.ok()}}
  if(k==='reb'&&A){const p=reb(A);if(painel==='barco'){fecha();breu(()=>{S.din=max(0,S.din-p);S.bordo=null;noCais(S.fr.at);A.a=min(A.a,20);Object.assign(S.eu,{x:6,z:264,r:0});vel=0;camOk=false;CAM.d=15;TP.k=null;modoB();salvar();aviso('O estaleiro rebocou sua embarcação até o cais.',4)});return true}if(paga(p)){noCais(S.fr.at);SOM.ok()}}
  if(k==='seg'){const n=S.fr.l[+v];if(!n.sg&&paga(segu(n))){n.sg=1;SOM.ok()}}
  if(k==='compra'&&!CLS[v].pir&&paga(CLS[v].$)){S.fr.l.push(novaNau(v));if(!nauA())noCais(S.fr.l.length-1);SOM.meta();aviso(CLS[v].n+(S.fr.at===S.fr.l.length-1?': está no cais, esperando por você.':': está na doca.'),4)}
  if(k==='vende'){const i=+v,n=S.fr.l[i];if(VC!==i)VC=i;else{VC=-1;for(const o of [n.p,n.b])for(const q in o)S.inv[q]=(S.inv[q]||0)+o[q];S.din+=vale(n);S.fr.l.splice(i,1);if(S.fr.at===i)S.fr.at=-1;else if(S.fr.at>i)S.fr.at--;SOM.meta()}}
  if(k==='prof'&&!S.prof[v]&&paga(PROF[v].$)){S.prof[v]=1;SOM.meta()}
  if(k==='vporao'&&A&&noPorto()){let t=0;for(const q in A.p)if(VENDE[q]){t+=vendA(q,A.p[q]);A.p[q]=0}S.din+=t;S.fez.vendeu=1;SOM.meta()}
  hN_='';hudT_=0;salvar()}
const aqN=()=>nauA()&&noPorto(),valeP=()=>{const A=nauA();return A&&noPorto()?Object.entries(A.p).reduce((a,[k,n])=>a+(VENDE[k]?valA(k,n):0),0):0};
