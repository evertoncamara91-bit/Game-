// ===================== COMPUTADOR (29/12/2026): tudo o que é botão tem tecla, o mouse volta sozinho para o jogo e H mostra as teclas ============
// Vale quando há mouse, ou assim que se aperta uma tecla. Botão novo na tela: dar tecla em TECP e escrever em AJP.
let PCON=false,LKP=false;const cxPC=document.createElement('div'),pilPC=document.createElement('button');
cxPC.id='ajp';cxPC.hidden=true;pilPC.id='pilp';pilPC.className='hud';pilPC.innerHTML='<b>H</b> teclas';$('tela').append(cxPC,pilPC);
const AJP=[['A pé',[['W A S D','andar'],['Shift','correr'],['Mouse','olhar'],['Roda do mouse','chegar perto'],['E','fazer (segurar)'],['Espaço','pular'],['F','montar e apear'],['Q','assobiar']]],['Com arma',[['G ou botão direito','sacar e guardar'],['Clique','atirar ou bater'],['Tab','escolher a arma'],['1 a 5','trocar rápido'],['R','recarregar'],['Espaço','esquivar ou defender'],['Botão direito','luneta do rifle']]],['No mar',[['W A S D','levar o navio'],['Clique ou G','canhão'],['R','trocar a bala'],['1 2 3 4','água, casco, vela, mastro'],['L','luneta da gávea'],['N','barco e carga']]],['Sempre',[['B','alforje'],['C','construir'],['M','mapa'],['V','microfone'],['J','amigos'],['T ou Esc','soltar o mouse'],['H','estas teclas']]]];
const presoP=()=>document.pointerLockElement===$('c');
function prendeP(){if(TOQUE||!rodando||painel||!cxJJ.hidden||!cxPC.hidden||!cxPA.hidden||!CADA.hidden||RO.on)return;try{const p=$('c').requestPointerLock?.();p&&p.catch&&p.catch(()=>{})}catch(e){}}
function soltaP(){LKP=presoP();if(LKP)document.exitPointerLock()}
// quem estava com o mouse preso continua, depois de fechar uma tela
const voltaP=()=>{if(LKP){LKP=false;prendeP()}};
function ajudaP(v=cxPC.hidden){if(v){soltaP();cxPC.innerHTML='<div>'+AJP.map(([t,L])=>`<section><strong>${t}</strong>${L.map(([k,d])=>`<p><kbd>${k}</kbd><span>${d}</span></p>`).join('')}</section>`).join('')+'</div><button class="s">Fechar</button>'}cxPC.hidden=!v;if(!v){voltaP();try{localStorage.setItem('mare_pc','1')}catch(e){}}}
cxPC.addEventListener('click',e=>{if(e.target.closest('button')){SOM.toque();ajudaP(false)}});pilPC.onclick=()=>ajudaP();
const visP=e=>e&&!e.hidden&&getComputedStyle(e).display!=='none',avP=i=>{const b=avB.querySelectorAll('button')[i];if(b&&!b.hidden)avT2(b.dataset.av)};
function ligaPC(){if(PCON)return;PCON=true;document.body.classList.add('pc');for(const [e,k] of [[bVz,'V'],[btL,'L'],[$('tiro'),'clique'],...[...avB.querySelectorAll('button')].map((b,i)=>[b,i+1])])if(!e.querySelector('kbd'))e.insertAdjacentHTML('beforeend',`<kbd>${k}</kbd>`)}
if(!TOQUE)ligaPC();
addEventListener('keydown',e=>{ligaPC();const k=e.code;if(e.repeat||e.target.tagName==='INPUT'||e.target.tagName==='TEXTAREA'||e.ctrlKey||e.metaKey)return;
 if(!rodando||CRI){return}
 if(!cxPC.hidden){if(['KeyH','Escape','Enter','KeyE','Space'].includes(k)){ajudaP(false);e.stopImmediatePropagation();e.preventDefault()}return}
 if(!CADA.hidden){if(k==='Escape'||k==='KeyJ'){fechaF();e.preventDefault();e.stopImmediatePropagation()}return}
 if(!cxAM.hidden&&k==='Enter'&&FJ.av[0]?.k==='m'){FF.nota();e.preventDefault();return}
 if(!cxAM.hidden&&FJ.av[0]?.k!=='m'&&(k==='Enter'||k==='Backspace')){respAm(k==='Enter'?1:0);e.preventDefault();return}
 if(!cxPA.hidden&&(k==='Enter'||k==='Backspace'||k==='Escape')){const b=cxPA.querySelector(k==='Enter'?'.s':'button:not(.s)');if(b&&!b.disabled)tocaPa(b.dataset.p);e.preventDefault();return}
 if(!cxJJ.hidden&&k==='Escape'){cxJJ.hidden=true;return}
 if(painel)return;
 if(k==='KeyH')ajudaP();else if(k==='KeyJ'&&!btF.hidden)abreF();else if(k==='KeyV'&&visP(bVz))tocaVz();else if(k==='KeyT')presoP()?document.exitPointerLock():prendeP();else if(k==='KeyL'&&(LNT.on||visP(btL)))LNT.on?fechaN():abreN();else if(S.bordo&&/^Digit[1-4]$/.test(k))avP(+k[5]-1)},true);
// no mar o clique é do canhão; o botão direito não atira
$('c').addEventListener('pointerdown',e=>{if(e.pointerType==='mouse'&&e.button===0&&rodando&&S.bordo&&!painel&&presoP()&&!LNT.on)sacar()});
let pcV=0;function pcT(){if(!PCON)return;const v=rodando&&!CRI&&!painel&&cxPC.hidden;if(pilPC.hidden===v)pilPC.hidden=!v;if(v&&!pcV){pcV=1;let j=0;try{j=localStorage.getItem('mare_pc')}catch(e){}if(!j&&!window.__para)setTimeout(()=>{if(rodando&&!painel&&!CRI)ajudaP(true)},700)}}
