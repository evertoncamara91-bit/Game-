// ===================== BATERIA (30/12/2026, pedido do dono): o jogo não pode esquentar o celular ============
// Economia (padrão no celular): 30 desenhos por segundo, 15 quando nada acontece, 4 com um menu cobrindo o mundo, sombra em um quadro sim, outro não.
// Liso: até 60 no celular; no computador, sem limite. Quem decide é ritmoB; quem obedece é o laco. Coisa nova que se mexe sem o jogador tocar em nada: pôr em vivoB.
const EC={on:(lsG('mare_bat')||(TOQUE?'eco':'liso'))==='eco',m:performance.now(),x:0,z:0,y:0,p:0,s:0,v:0};
const vivoB=()=>MI.on||segura||auto||!!vou||S.bordo&&abs(NAU.v)>.2||!!INI.st||!!JC.e||!!PAR||!!BP||LNT.on||JPS.size>0||RO.on||!!PU||nadando||BN.some(n=>!n.morto&&n.luta>0);
// intervalo, em milésimos, até o próximo quadro
function ritmoB(n){if(!EC.on)return TOQUE?16.6:0;if(CRI||!rodando||painel)return 33.3;const c=CAM.yaw+CAM.pit+CAM.d+MI.p,e=eu.position,d=abs(e.x-EC.x)+abs(e.z-EC.z);if(d>.02||!(abs(c-EC.y)<.002)||S.vida<EC.v||vivoB()){EC.m=n;EC.x=e.x;EC.z=e.z;EC.y=c}EC.v=S.vida;return n-EC.m>4000?66.6:33.3}
// true = este quadro passa em branco
const pulaB=(n,u,r=ritmoB(n))=>r>0&&n-u<r-5;
// o mundo atrás de um menu quase não muda: desenha 4 vezes por segundo (o menu e a fechadura continuam vivos)
function pintaB(n,dt){if(!EC.on){pinta(dt);return true}if(painel&&!CRI&&rodando&&n-EC.p<240)return false;const h=R.shadowMap;h.autoUpdate=false;if((EC.s^=1)||n-EC.p>100)h.needsUpdate=true;EC.p=n;pinta(dt);h.autoUpdate=true;return true}
for(const k of ['pointerdown','pointermove','keydown','wheel'])addEventListener(k,()=>{EC.m=performance.now()},{passive:true,capture:true});
function trocaB_(){EC.on=!EC.on;lsG('mare_bat',EC.on?'eco':'liso');EC.m=performance.now();btB_.textContent=nomeB()}
const nomeB=()=>'Bateria: '+(EC.on?'economia':'mais liso'),btB_=document.createElement('button');btB_.id='bat_';btB_.textContent=nomeB();btB_.onclick=()=>{SOM.toque();trocaB_()};$('ini').appendChild(btB_);
// tela apagada ou em outro aplicativo: o som também dorme, menos numa conversa
document.addEventListener('visibilitychange',()=>{if(document.hidden&&!VOZ.on&&AC&&AC.state==='running')AC.suspend().catch(()=>{})});
