// ===================== NASCER: jogo novo, morte, desmaio e naufrágio levam a um ponto sorteado da praia, no mapa inteiro =====================
let PRAIAS=null;function praias(){if(PRAIAS)return PRAIAS;PRAIAS=[];for(let x=-190;x<=190;x+=2){if(abs(x-rioX(230))<34)continue;let z=min(330,costa(x)+34);while(z>176&&alt(x,z)<AG+.7)z-=.5;if(z<=176||alt(x,z)>AG+2.2||alt(x,z-6)>AG+7||deck(x,z)!=null||naPt(x,z))continue;if(OBS.some(o=>o.r>0&&hypot(o.x-x,o.z-z)<o.r+.8))continue;const e={x,z};empurraS(e,.5);if(hypot(e.x-x,e.z-z)>.02)continue;PRAIAS.push([x,z])}return PRAIAS}
// não repete o trecho de praia em que a pessoa estava
function praiaAl(){const L=praias(),P=S.eu,F=L.filter(p=>hypot(p[0]-P.x,p[1]-P.z)>50);return(F.length?F:L)[floor(random()*(F.length||L.length))]}
function naPraia(){const [x,z]=praiaAl();Object.assign(S.eu,{x,z,r:PI});S.mont=false;S.bordo=null;CAM.yaw=PI;camOk=false;TP.k=null;vel=0}
// jogo novo começa no cais: em cima dele ou no pé, em ponto sorteado, de frente para a cidade (30/12/2026). Morrer continua levando à praia.
let PIER=null;function pierN(){if(PIER)return PIER;PIER=[];for(let x=4.6;x<=7.5;x+=.4)for(let z=218;z<=260;z+=1){if(z>=222&&deck(x,z)==null||z<222&&alt(x,z)<AG+.5)continue;const e={x,z};empurraS(e,.4);if(hypot(e.x-x,e.z-z)>.02||OBS.some(o=>o.r>0&&hypot(o.x-x,o.z-z)<o.r+.5))continue;PIER.push([x,z])}return PIER}
function noCaisN(){const L=pierN();if(!L.length)return naPraia();const [x,z]=L[floor(random()*L.length)];Object.assign(S.eu,{x,z,r:PI});S.mont=false;S.bordo=null;CAM.yaw=PI;camOk=false;TP.k=null;vel=0}
// ---------- mapa: só quem tem um (comprado no armazém ou achado em casa) vê o botão
Object.assign(NOME,{mapa:'Mapa'});COMPRA.mapa=25;const temMp=()=>S.inv.mapa>0;let mpB=null;
function mapaT(){const t=temMp();if(t!==mpB){mpB=t;document.body.classList.toggle('semmapa',!t)}}
function achaMp(k){if(temMp()||random()>(k==='bau'?.4:.09))return;setTimeout(()=>{if(temMp())return;S.inv.mapa=1;flut('mapa','');SOM.meta();aviso('Você achou um mapa!',4);salvar()},1500)}
// ---------- "Material de teste" do alforje: completa tudo o que existe, sem passar da conta em cada toque, e deixa a igreja pronta para roubar de novo
const KITQ={gazua:20,mapa:1,madeira:60,tabua:120,pedra:60,galho:60,fibra:40,bala:120,cartucho:60};
function kitT(){for(const k in S.inv){const n=KITQ[k]||(CO[k]?6:15);S.inv[k]=max(S.inv[k]||0,n)}S.arm.q.bala=S.arm.q.cartucho=1;S.din=max(S.din,5000);
 for(const k of ['machado','picareta','enxada']){S.fer[k]=1}S.fer.ferradura=1;fdF();for(const k in NFE)S.fd[k]=S.fm[k]=FERRO;S.tos={machado:TOSCO,picareta:TOSCO};S.pan={d:FOGO.refs,m:FOGO.refs};while(varas().length<3)varas().push({l:1,d:100});for(const v of varas())v.d=100;
 for(const k in ARMA){S.arm.d[k]=100;if(!temW(k))poeW(k)}arrumaW();S.vida=S.fome=S.sede=S.ene=S.vig=100;S.igr=-9;S.igd=0;S.proc=null;S.chuva=0;if(S.cli)S.cli={k:'sol',h:6};
 gunH='';gunHud();SOM.meta();aviso('Tudo no alforje: ferramentas, armas, comida, mapa e 20 gazuas.',5);salvar()}
