// ===================== CAVALO SÓ DE QUEM COMPROU (31/12/2026, pedido do dono). S.cvo: 0 não tem, 1 tem. Sem ele: nem apito, nem cavalo no mundo, nem no mapa. No jóquei o cavalo é emprestado (S.mont) =====================
// a loja do estábulo, quando existir, só precisa chamar ganhaCv()
const temCv=()=>!!S.cvo||S.mont;let scvI=null;
function semCvT(){const n=!temCv();cv.visible=!n;if(n!==scvI){scvI=n;document.body.classList.toggle('semcav',n);if(n)chama_=false}}
function ganhaCv(){S.cvo=1;Object.assign(S.cav,{x:S.eu.x+cos(S.eu.r)*3,z:S.eu.z-sin(S.eu.r)*3,r:S.eu.r});semCvT();SOM.casco();salvar()}
function tiraCv(){if(S.mont)montar();S.cvo=0;semCvT();salvar()}
