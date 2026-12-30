// ===================== BARRA DE ROLAR (30/12/2026, pedido do dono): traço grosso de giz para puxar com o dedo =====================
// barraR(caixa que rola, onde a barra mora). Funciona com o palco girado (giro) e com o mouse; tocar no trilho leva até lá.
function barraR(e,pai){const b=document.createElement('div'),p=document.createElement('i');b.className='brl';b.setAttribute('aria-hidden','true');b.appendChild(p);pai.appendChild(b);let id=null,g0=0,s0=0;
 const med=()=>{const H=b.clientHeight,t=e.scrollHeight,v=e.clientHeight,h=max(64,H*v/t);return{H,h,vai:t-v,cur:H-h}},poe=()=>{const m=med();b.hidden=m.vai<6;pai.classList.toggle('temb',!b.hidden);if(b.hidden)return;p.style.height=m.h+'px';p.style.transform=`translateY(${m.cur*e.scrollTop/m.vai}px)`},
 yN=t=>{const r=b.getBoundingClientRect();return DEITA?r.right-t.clientX:t.clientY-r.top};
 b.addEventListener('pointerdown',t=>{t.preventDefault();t.stopPropagation();b.hidden=false;const m=med(),y=yN(t),c=m.cur*e.scrollTop/(m.vai||1);id=t.pointerId;try{b.setPointerCapture(id)}catch(_){}if(y<c||y>c+m.h){e.scrollTop=(y-m.h/2)/m.cur*m.vai}g0=y;s0=e.scrollTop;b.classList.add('peg');poe()});
 b.addEventListener('pointermove',t=>{if(t.pointerId!==id)return;const m=med();e.scrollTop=s0+(yN(t)-g0)/m.cur*m.vai});for(const k of['pointerup','pointercancel','lostpointercapture'])b.addEventListener(k,t=>{if(t.pointerId===id){id=null;b.classList.remove('peg')}});
 e.addEventListener('scroll',poe,{passive:true});new MutationObserver(()=>requestAnimationFrame(poe)).observe(e,{childList:true});new ResizeObserver(poe).observe(e);poe();return poe}
barraR($('pec'),$('pe'));
// Todo mundo nasce civil: roupa de pirata (casaca de abas, três pontas) é identidade de quem vira pirata, não se escolhe aqui
const civil=p=>{if(p.tp===5)p.tp=2;if(p.ch===6)p.ch=1;return p};
