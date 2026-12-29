// ===================== NASCER: jogo novo, morte, desmaio e naufrágio levam a um ponto sorteado da praia, no mapa inteiro =====================
let PRAIAS=null;function praias(){if(PRAIAS)return PRAIAS;PRAIAS=[];for(let x=-190;x<=190;x+=2){if(abs(x-rioX(230))<34)continue;let z=min(330,costa(x)+34);while(z>176&&alt(x,z)<AG+.7)z-=.5;if(z<=176||alt(x,z)>AG+2.2||alt(x,z-6)>AG+7||deck(x,z)!=null||naPt(x,z))continue;if(OBS.some(o=>o.r>0&&hypot(o.x-x,o.z-z)<o.r+.8))continue;const e={x,z};empurraS(e,.5);if(hypot(e.x-x,e.z-z)>.02)continue;PRAIAS.push([x,z])}return PRAIAS}
// não repete o trecho de praia em que a pessoa estava
function praiaAl(){const L=praias(),P=S.eu,F=L.filter(p=>hypot(p[0]-P.x,p[1]-P.z)>50);return(F.length?F:L)[floor(random()*(F.length||L.length))]}
function naPraia(){const [x,z]=praiaAl();Object.assign(S.eu,{x,z,r:PI});S.mont=false;S.bordo=null;CAM.yaw=PI;camOk=false;TP.k=null;vel=0}
// ---------- mapa: só quem tem um (comprado no armazém ou achado em casa) vê o botão
Object.assign(NOME,{mapa:'Mapa'});COMPRA.mapa=25;const temMp=()=>S.inv.mapa>0;let mpB=null;
function mapaT(){const t=temMp();if(t!==mpB){mpB=t;document.body.classList.toggle('semmapa',!t)}}
function achaMp(k){if(temMp()||random()>(k==='bau'?.4:.09))return;setTimeout(()=>{if(temMp())return;S.inv.mapa=1;flut('mapa','');SOM.meta();aviso('Você achou um mapa!',4);salvar()},1500)}
