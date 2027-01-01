// FISCAL DO DINHEIRO E DOS ITENS (01/01/2027). A cada jogo guardado, soma tudo que a pessoa tem (patrimônio) e compara com o último jogo conferido.
// Pode crescer no ritmo de quem joga muito bem; o que passar disso é cortado do dinheiro, e se nem assim fechar, o jogo volta ao ponto conferido.
// Ele não pergunta de onde veio cada moeda, por isso missão, loja ou item novo no jogo não precisa mexer aqui. Só os preços: testes/fiscal.py grava precos.json.
import P from './precos.mjs';
export const RITMO={hora:15000,cheioH:20000,dia:100000,comeco:20000};   // $ por hora, quanto junta parado, $ por dia, e o máximo do primeiro jogo guardado
const num=(v,m=1e7)=>typeof v==='number'&&Number.isFinite(v)?Math.min(m,Math.max(0,v)):0,obj=v=>v&&typeof v==='object'?v:{},lis=v=>Array.isArray(v)?v.slice(0,400):[],tem=(o,k)=>Object.hasOwn(o,k);
// quanto vale um item: o melhor preço de venda; se ninguém compra, metade do preço de loja; desconhecido vale 4
const VAL={};{const u={};for(const [k,n,p] of Object.values(P.MUN))u[k]=p/n;for(const k of new Set([...P.INV,...Object.keys(P.ITJ),...Object.keys(P.CIDC)])){const v=Math.max(P.VENDE[k]||0,P.ITJ[k]?.[1]||0,P.CIDC[k]?.[0]||0,P.SEMV[k]||0);VAL[k]=v||Math.max(P.ITJ[k]?.[0]||0,P.COMPRA[k]||0,P.MERC[k]||0,u[k]||0)/2||4}}
const it=o=>{let s=0;for(const [k,n] of Object.entries(obj(o)).slice(0,300))s+=num(n)*(tem(VAL,k)?VAL[k]:4);return s};
export function bens(S){let b=it(S.inv);for(const s of lis(S.sac))b+=it(obj(s).it);
 for(const q of lis(obj(S.fr).l)){const n=obj(q),c=tem(P.CLS,n.k)?P.CLS[n.k]:[0,0];b+=c[0]*.5+it(n.p)+it(n.b)+num(n.n)*80;for(const k in obj(n.eq))if(n.eq[k]>0)b+=(P.EQP[k]||0)*.4}
 for(const c of lis(S.cas)){const o=obj(c);b+=(tem(P.CASK,o.k)?P.CASK[o.k]:0)*.6*Math.min(1,num(o.et)/5);for(const q of lis(o.bau))b+=it(obj(q).it)}
 const a=obj(S.arm);for(const k of new Set([...lis(a.tem),...lis(a.moc),...lis(a.bau)]))if(tem(P.ARMA,k))b+=P.ARMA[k][0]*.5;
 b+=lis(S.gado).length*220;for(const q of lis(S.bic))b+=obj(q).gd>2?95:35;for(const i of new Set(lis(S.terra)))b+=(P.LOTE[i]||0)*.5;for(const q of Object.values(obj(S.soc)))b+=num(obj(q).pg)*.6;for(const q of Object.values(obj(S.ac)))b+=num(obj(q).n,1e4)*20;
 return b}
const grana=S=>num(S.din)+num(S.bco)+num(S.sujo)*.6,abre=d=>{try{const o=JSON.parse(d),S=JSON.parse(o.mare_v1);return S&&typeof S==='object'&&!Array.isArray(S)?{o,S}:null}catch(e){return null}};
// número quebrado, negativo ou acima do possível é arrumado antes da conta
function arruma(S){let m=0;const p=(o,k,a)=>{if(o[k]==null)return;const v=num(o[k],a);if(v!==o[k]){o[k]=v;m=1}},q=(o,a=9999)=>{if(o&&typeof o==='object')for(const k of Object.keys(o))p(o,k,a)};for(const k of['din','bco','sujo'])p(S,k,1e7);for(const k of['fome','sede','ene','vig','vida'])p(S,k,100);q(S.inv);for(const s of lis(S.sac))q(obj(s).it);for(const n of lis(obj(S.fr).l)){if(!n||typeof n!=='object')continue;q(n.p);q(n.b);for(const k of['c','v','a'])p(n,k,100);if(tem(P.CLS,n.k))p(n,'n',P.CLS[n.k][1]);p(n,'bp',999);p(n,'bi',999)}for(const c of lis(S.cas))for(const b of lis(obj(c).bau))q(obj(b).it);const a=obj(S.arm);for(const k in obj(a.p))if(tem(P.ARMA,k))p(a.p,k,P.ARMA[k][1]);return m}
// velho, novo = jogo guardado (texto). f = {h,d,t} saldo que ainda pode crescer na hora e no dia. legado = conta de antes do fiscal
export function confere(velho,novo,f,agora,legado){const N=abre(novo);if(!N)return{d:novo,f:f||{h:0,d:0,t:agora}};const V=velho?abre(velho):null;f=f||{h:RITMO.cheioH,d:RITMO.dia,t:agora};const dt=Math.max(0,agora-f.t)/36e5;
 let h=Math.min(RITMO.cheioH,f.h+dt*RITMO.hora),d=Math.min(RITMO.dia,f.d+dt*RITMO.dia/24),m=arruma(N.S);if(V)arruma(V.S);
 const b=bens(N.S),antes=V?bens(V.S)+grana(V.S):2400,pode=V?Math.min(h,d):RITMO.comeco;let sobe=b+grana(N.S)-antes,corte=null,soma=0;
 if(sobe>pode){soma=sobe-pode;let f_=soma;corte={};for(const [k,x] of [['din',1],['bco',1],['sujo',.6]]){const t=Math.min(num(N.S[k]),Math.ceil(f_/x));if(t>0){N.S[k]-=t;corte[k]=t;f_-=t*x}}if(f_>1)return{volta:'Esse jogo tem mais coisa do que dá para conseguir nesse tempo.',soma};sobe=pode;m=1}
 if(sobe>0){h=Math.max(0,h-sobe);d=Math.max(0,d-sobe)}if(m)N.o.mare_v1=JSON.stringify(N.S);return{d:m?JSON.stringify(N.o):novo,f:{h:Math.round(h),d:Math.round(d),t:agora},corte,soma}}
