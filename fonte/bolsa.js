// ===================== BOLSA (31/12/2026, números aprovados pelo dono): o que se carrega tem espaço. Bolso 8, de fibra 15, embornal 25, alforje 40, mochila de couro 60 =====================
// S.bol: 0 (só o bolso) ou {k:peça, d:0..100}. A bolsa e o estado dela vão na ficha (ri e xus), então todo mundo na sala vê
let CAPT=0;   // só os testes mexem
const BOLS={mochImp:{n:'Mochila de fibra',v:15,c:{fibra:3}},embornal:{n:'Embornal',v:25,$:20,c:{tecido:1}},alforje:{n:'Alforje',v:40,$:70,c:{tecido:2}},mochila:{n:'Mochila de couro',v:60,$:160,c:{tecido:3}}},ESTBO=['nova','surrada','rasgada'],PCAB=[1,.9,.75],PESM={bala:.05,cartucho:.05,prego:.05,semente:.05,madeira:2,tabua:2,pedra:2,bomba:3,fogaoI:3,porta:3,bauP:3,bauG:3,cama:3,mesa:3,armario:3,carroca:3};
const pesM=k=>PESM[k]||(/^[sm]_/.test(k)?.05:1),estB=()=>S.bol?S.bol.d>66?0:S.bol.d>33?1:2:0,capM=()=>CAPT||(S.bol?floor(BOLS[S.bol.k].v*PCAB[estB()]):8),cheioM=()=>{let t=0;for(const k in S.inv)if(S.inv[k]>0)t+=S.inv[k]*pesM(k);return t},cabemM=k=>max(0,floor((capM()-cheioM())/pesM(k)+1e-6));
let avBt=0;function bolCheia(){const n=performance.now();if(n-avBt<1500)return;avBt=n;aviso(S.bol?BOLS[S.bol.k].n+': cheia.':'O bolso está cheio.',2.4);SOM.toque()}
const cabeU=(k,n)=>{if(cabemM(k)>=n)return true;bolCheia();return false};
// o que se ganha entra até encher; o resto fica num saco no chão, que qualquer um da sala pode pegar. No mar, na água e dentro de casa não há chão: entra tudo
function entra_(k,n){n=max(0,n||0);const chao_=!S.bordo&&!DEN&&!SL&&!nadando,c=chao_?min(n,cabemM(k)):n;S.inv[k]=(S.inv[k]||0)+c;if(c<n){poeSac({[k]:n-c});avBt=0;setTimeout(()=>aviso((S.bol?'Bolsa cheia':'Bolso cheio')+': o resto ficou no chão.',3),500)}return c}
// ficha: a bolsa manda na peça das costas
function poeBol(ja){const p=S.per;if(!p)return;const k=S.bol?S.bol.k:0,a=tiraR(p.ri);p.ri=k?a&&a[0]===k?p.ri:poR(k,0):0;p.xus=estB();if(!ja&&!CRI&&EU.per&&EU.per.bz===undefined){veste(EU,chSem?{...fichaEu(),ch:0}:fichaEu());if(JJ.on)mandaOla()}}
// terminou de criar o personagem: quem escolheu o embornal já começa com ele; quem já tem bolsa não perde
function bolCri(){const a=tiraR(S.per.ri);if(!S.bol&&a&&BOLS[a[0]])S.bol={k:a[0],d:100};poeBol(1)}
function gastaBol(v){if(!S.bol)return;const a=estB();S.bol.d=max(1,S.bol.d-v);const b=estB();if(b!==a){poeBol();setTimeout(()=>aviso(BOLS[S.bol.k].n+' '+ESTBO[b]+': cabe menos.',3.5),900)}}
const bolRuim=k=>S.bol&&(BOLS[S.bol.k].v>BOLS[k].v||S.bol.k===k&&S.bol.d>66);
function novaBol(k){S.bol={k,d:100};poeBol();SOM.meta();aviso(BOLS[k].n+': '+BOLS[k].v+' espaços.',3);salvar()}
FAZV.mochImp={n:'Mochila de fibra',i:'saco',g:'cabem 15 coisas',c:{fibra:6,galho:3},f:()=>novaBol('mochImp')};
// ---------- sacos no chão: cada um guarda os seus (S.sac) e manda no "olá"; quem quer o de outro pede ao dono, que entrega uma vez só
const SACM=new Map,horaS=()=>S.dia*24+S.h;let SACG=null,sacT=0,sacO=0;
function geoSac(){const g=new THREE.LatheGeometry([[.02,0],[.27,.02],[.33,.16],[.27,.33],[.1,.43],[.09,.47],[.17,.56],[.02,.55]].map(p=>new THREE.Vector2(...p)),9).toNonIndexed(),P=g.attributes.position,C=[];for(let i=0;i<P.count;i++){const t=floor(i/3)*3,y=(P.getY(t)+P.getY(t+1)+P.getY(t+2))/3,h=y>.42&&y<.49?0x8a3b22:y>.49?0xe0c48c:0xc9a566;C.push(LIN[h>>16&255],LIN[h>>8&255],LIN[h&255])}g.setAttribute('color',new THREE.Float32BufferAttribute(C,3));g.deleteAttribute('uv');g.computeVertexNormals();return g}
const mandaSac=()=>{salvar();if(JJ.on&&!sacO)sacO=setTimeout(()=>{sacO=0;if(JJ.on)mandaOla()},250)};
function poeSac(it){const L=S.sac||=[],P=S.eu;let s=L.find(s=>hypot(s.x-P.x,s.z-P.z)<2.6);if(!s){s={id:Math.random().toString(36).slice(2,9),x:+(P.x+sin(P.r)*.8).toFixed(2),z:+(P.z+cos(P.r)*.8).toFixed(2),it:{}};L.push(s);if(L.length>8)L.shift()}s.d=horaS()+24;for(const k in it)s.it[k]=(s.it[k]||0)+it[k];mandaSac()}
const sacSai=()=>(S.sac||[]).map(s=>[s.id,s.x,s.z,s.it]);
const itSac=o=>{const r={};if(o&&typeof o==='object')for(const k of Object.keys(o).slice(0,40)){const n=nuJ(o[k],999);if(Object.hasOwn(NOME,k)&&Object.hasOwn(NOVO().inv,k)&&n>0)r[k]=floor(n)}return r};
function sacChega(p,L){p.sac=Array.isArray(L)?L.slice(0,8).filter(q=>Array.isArray(q)&&typeof q[0]==='string'&&q[0].length<12).map(q=>({id:q[0],x:nuJ(q[1]),z:nuJ(q[2]),it:itSac(q[3]),p})):[]}
const todosSac=()=>{const L=(S.sac||[]).slice();for(const p of JPS.values())if(p.sac)L.push(...p.sac);return L};
// abre o saco: pega o que cabe
function abreSac(it){let pegou=0,o=0;for(const k in it){const c=min(it[k],cabemM(k));if(c>0){S.inv[k]=(S.inv[k]||0)+c;it[k]-=c;const j=o++;setTimeout(()=>flut(k,'+'+c),j*450);pegou=1}if(it[k]<=0)delete it[k]}if(pegou)SOM.ok();return pegou}
function pegaSac(s){if(!Object.keys(s.it).some(k=>cabemM(k)>0)){bolCheia();return}if(s.p){certo(s.p,{k:'sq',s:s.id});s.p.sac=s.p.sac.filter(q=>q!==s);return}abreSac(s.it);if(!Object.keys(s.it).length)S.sac.splice(S.sac.indexOf(s),1);else bolCheia();mandaSac()}
function sacJ(p,o){if(o.k==='sq'){const i=(S.sac||[]).findIndex(s=>s.id===o.s);if(i<0){certo(p,{k:'sg',it:null});return}const s=S.sac.splice(i,1)[0];certo(p,{k:'sg',it:s.it});mandaSac();return}
 if(!o.it){aviso('Alguém pegou antes.',2.5);return}const it=itSac(o.it);abreSac(it);if(Object.keys(it).length){poeSac(it);bolCheia()}salvar()}
function acaoSac(A){if(S.mont||S.bordo||DEN||SL)return A;for(const s of todosSac()){const d=hypot(s.x-S.eu.x,s.z-S.eu.z);if(d<2.1)A.push({d:d-6,t:"Abrir o saco",s:.4,pode:true,f:()=>pegaSac(s)})}return A.sort((a,b)=>a.d-b.d)}
function sacosT(dt){if((sacT-=dt)>0)return;sacT=.3;if(S.sac&&S.sac.some(s=>s.d<horaS())){S.sac=S.sac.filter(s=>s.d>=horaS());mandaSac()}const V=new Set;for(const s of todosSac()){V.add(s.id);if(!SACM.has(s.id)){const m=new THREE.Mesh(SACG||=geoSac(),MAT);m.castShadow=m.receiveShadow=true;m.position.set(s.x,chao(s.x,s.z)-.02,s.z);m.rotation.y=(s.x*7+s.z*3)%6;scene.add(m);SACM.set(s.id,m)}}for(const [k,m] of SACM)if(!V.has(k)){scene.remove(m);SACM.delete(k)}}
function largaM(k,n){n=min(n,S.inv[k]||0);if(n<1)return;if(S.bordo||nadando){S.inv[k]-=n;aviso('Foi para o mar.',2)}else if(DEN||SL){aviso('Aqui dentro não. Largue lá fora.',2.5);return}else{S.inv[k]-=n;poeSac({[k]:n})}SOM.toque()}
