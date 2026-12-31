// ===================== OFÍCIO: quanto cada árvore e pedra rende, ferramenta tosca e de ferro, desgaste e conserto =====================
// valores do documento "a cidade e a economia". h = golpes com ferramenta tosca (a de ferro pede a metade); d = dias para voltar
const GOLPE=.33,TOSCO=80,FERRO=500;
const RARV={6:['bananeira',0,0,5,3,2],7:['taquara',0,6,0,3,2],8:['árvore seca',1,5,0,4,4],2:['coqueiro',2,0,6,6,4],9:['coqueiro',2,0,6,6,4],10:['coqueiro',2,0,6,6,4],f:['árvore fina',2,2,1,5,2],m:['árvore',4,2,2,8,4],g:['árvore grossa',8,4,4,15,8],x:['árvore gigante',14,6,6,24,15]};
const rendA=a=>{const [n,m,g,f,h,d]=RARV[a.t]||RARV[a.c||'m'];return{n,m,g,f,h,d}};
const rendP=p=>p.k==='pedra'?p.q?{n:'Quebrar pedrão',k:{pedra:8},h:14,d:4}:{n:'Quebrar pedra',k:{pedra:3},h:6,d:1}:p.k==='carvao'?{n:'Minerar carvão',k:{carvao:3,pedra:1},h:9,d:1}:p.q?{n:'Minerar ferro rico',k:{minerio:6,pedra:2},h:18,d:2}:{n:'Minerar ferro',k:{minerio:3,pedra:1},h:10,d:1};
const NFE={machado:'machado',picareta:'picareta',enxada:'enxada'};
const fdF=()=>{S.fd||={};S.fm||={};S.tos||={};for(const k in NFE)if(S.fer[k]&&S.fd[k]==null)S.fd[k]=S.fm[k]=FERRO;return S.fd};
const qualF=k=>S.fer[k]&&fdF()[k]>0?'ferro':(S.tos||={})[k]>0?'tosco':null,golpes=(k,h)=>qualF(k)==='ferro'?h/2:h;
function usaF(k,h){const q=qualF(k);if(!q)return;const o=q==='ferro'?S.fd:S.tos,a=o[k],g=golpes(k,h);o[k]=max(0,a-g);if(o[k]<=0){for(const [f,l] of [[300,.16],[170,.2]])som(f,l,'square',.1,f*.4);aviso(q==='ferro'?`Sem fio: ${NFE[k]} de ferro. Conserte na forja.`:`Quebrou: ${NFE[k]} ${k==='machado'?'tosco':'tosca'}.`,3.5)}else{const m=q==='ferro'?S.fm[k]:TOSCO;if(o[k]<m*.15&&a>=m*.15)aviso(`Quase no fim: ${NFE[k]}.`,3)}}
const semF=k=>()=>{SOM.toque();aviso(k==='machado'?'Falta um machado. Dá para fazer um tosco no alforje, em Criar.':'Falta uma picareta. Dá para fazer uma tosca no alforje, em Criar.',4.5)};
// o que está solto no campo: arbusto dá graveto, pedra do campo quebra conforme o tamanho
const colB={a:[],p:[]};let colP=false;
function prepC(){colP=true;for(const [t,m] of [['a',ARBU],['p',PDRA]]){const M=m.mm||m.instanceMatrix.array;for(let i=0;i<m.count||i*16<(m.mm?m.mm.length:0);i++){const j=i*16,s=hypot(M[j],M[j+1],M[j+2]);if(s<.01)continue;colB[t].push({t,i,m,x:M[j+12],z:M[j+14],s,M:M.slice(j,j+12)})}}for(const k in S.col||={})mostraC(k,false)}
const achaC=k=>colB[k[0]].find(o=>o.i===+k.slice(1));
function mostraC(k,sim){const o=achaC(k);if(!o)return;const M=o.m.mm||o.m.instanceMatrix.array,f=sim?1:o.t==='a'?.6:.0001;for(let i=0;i<12;i++)M[o.i*16+i]=o.M[i]*f;if(o.m.mm)VIlv.suj=true;else o.m.instanceMatrix.needsUpdate=true;
 if(o.t==='p'){for(const q of SOL.get(K8(floor(o.x/8)+99,floor(o.z/8)+99))||[])if(hypot(q.x-o.x,q.z-o.z)<.5){q.R0??=q.R;q.R=sim?q.R0:-99}for(const q of ROK)if(!q.o&&hypot(q.x-o.x,q.z-o.z)<.1)q.fora=!sim;for(const b of OBS)if(b.sol&&hypot(b.x-o.x,b.z-o.z)<.1){b.r0??=b.r;b.r=sim?b.r0:-9}}}
function leva(o,dias){const k=o.t+o.i;(S.col||={})[k]=dias;mostraC(k,false)}
const daQ=q=>{let t=0;for(const k in q)if(q[k]){const n=q[k];t?setTimeout(()=>ganha(k,n),t):ganha(k,n);t+=700}};
function diaC(){for(const k in S.col||={})if(--S.col[k]<=0){delete S.col[k];mostraC(k,true)}}
function acoesO(A,ad){const P=S.eu;if(!colP)prepC();
 for(const p of PED)if(!S.ped[p.i]){const r=rendP(p),q=qualF('picareta');ad(p.x,p.z,3.1,q?r.n:'Sem picareta',q?golpes('picareta',r.h)*GOLPE:.2,q?()=>{S.ped[p.i]=r.d;S.ene=max(5,S.ene-2);usaF('picareta',r.h);daQ(r.k);verObras()}:semF('picareta'),true,q?'picareta':null)}
 let m1=null,d1=2.7;for(const a of ARV)if(!S.cort[a.i]){const d=hypot(a.x-P.x,a.z-P.z)-(a.R||.45)+.45;if(d<d1){d1=d;m1=a}}
 if(m1){const r=rendA(m1),q=qualF('machado'),mao=r.h<4,x=m1.c==='x'&&q!=='ferro';if(x&&q)A.push({d:d1-.8,t:'Só com machado de ferro',s:.2,pode:true,f:()=>{SOM.toque();aviso('Essa é grossa demais. Precisa de um machado de ferro.',3.5)}});
  else if(!q&&!mao)A.push({d:d1-.3,t:'Sem machado',s:.2,pode:true,f:semF('machado')});
  else A.push({d:d1-.8,t:'Cortar '+r.n,s:(q?golpes('machado',r.h):r.h*1.6)*GOLPE,fer:q?'machado':null,pode:true,f:()=>{S.cort[m1.i]=r.d;S.ene=max(5,S.ene-2);if(q)usaF('machado',r.h);let q1=1;const t=setInterval(()=>{q1-=m1.c==='x'?.03:.07;if(q1<=0){clearInterval(t);porArv(m1,0)}else porArv(m1,q1)},30);daQ({madeira:r.m,galho:r.g,fibra:r.f})}})}
 for(const o of colB.a)if(abs(o.x-P.x)<2&&abs(o.z-P.z)<2&&!S.col[o.t+o.i])ad(o.x,o.z,1.9,'Juntar gravetos',.9,()=>{leva(o,1);daQ({galho:3,fibra:1})},true,null,.7);
 for(const o of colB.p)if(abs(o.x-P.x)<3&&abs(o.z-P.z)<3&&!S.col[o.t+o.i]){if(o.s<.6)ad(o.x,o.z,1.8,'Pegar pedra',.5,()=>{leva(o,1);ganha('pedra',1)},true,null,.3);else{const r=rendP({k:'pedra',q:o.s>.95}),q=qualF('picareta');ad(o.x,o.z,1.5+o.s,q?r.n:'Sem picareta',q?golpes('picareta',r.h)*GOLPE:.2,q?()=>{leva(o,r.d*2);S.ene=max(5,S.ene-2);usaF('picareta',r.h);daQ(r.k)}:semF('picareta'),true,q?'picareta':null,.3)}}}
// alforje, criar e forja
FAZV.mtosco={n:'Machado tosco',i:'machado',g:'pronto',c:{galho:2,pedra:1,fibra:1},f:()=>(S.tos||={}).machado=TOSCO};FAZV.ptosco={n:'Picareta tosca',i:'picareta',c:{galho:2,pedra:2,fibra:1},f:()=>(S.tos||={}).picareta=TOSCO};
const temT=k=>k==='mtosco'?(S.tos||={}).machado>TOSCO*.5:k==='ptosco'?(S.tos||={}).picareta>TOSCO*.5:false;
for(const [i,k] of [[2,'machado'],[3,'picareta'],[4,'enxada']]){const r=REC.forja[i];r.ja=()=>S.fer[k]&&(fdF(),S.fm[k]>FERRO*.55);r.f=()=>{S.fer[k]=1;S.fd||={};S.fm||={};S.fd[k]=S.fm[k]=FERRO}}
const porcF=(a,m)=>`<span class="pr" style="background:${corW(a/m*100)}">${Math.ceil(a/m*100)}%</span>`;
const tlF=()=>{fdF();return Object.keys(NFE).map(k=>(S.fer[k]?`<div class="t p">${ic(k==='enxada'?'arar':k)}<span>${NFE[k]} de ferro</span>${porcF(S.fd[k],FERRO)}</div>`:'')+(S.tos[k]>0?`<div class="t p">${ic(k)}<span>${k==='machado'?'machado tosco':'picareta tosca'}</span>${porcF(S.tos[k],TOSCO)}</div>`:'')).join('')};
const CONSF={machado:{minerio:1,carvao:1},picareta:{minerio:2,carvao:1},enxada:{minerio:1,carvao:1}};
const painelF=()=>{fdF();const L=Object.keys(NFE).filter(k=>S.fer[k]&&S.fd[k]<S.fm[k]*.95);return L.length?`<div class="sep">${ic('martelo')}Consertar</div><div class="gr rc">${L.map(k=>btV('r_'+k,k==='enxada'?'arar':k,NFE[k]+' de ferro',Math.ceil(S.fd[k]/FERRO*100)+'%',!tem(CONSF[k]),cst({c:CONSF[k]}))).join('')}</div>`:''};
function repara(k){if(!S.fer[k]||!tem(CONSF[k]))return;gasta(CONSF[k]);S.fm[k]=max(FERRO*.5,S.fm[k]-FERRO*.1);S.fd[k]=S.fm[k];[0,130,260].forEach(t=>setTimeout(SOM.bate,t));aviso('Consertado: '+NFE[k]+' de ferro')}
