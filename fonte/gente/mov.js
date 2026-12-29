// Toca os movimentos (gravados como giros de cada osso) em qualquer corpo feito por corpo.js
(function(G){const LP=G.LP||require('./corpo.js'),OS=['hips','spine','spine-1','chest','chest-1','neck','head',...['L','R'].flatMap(s=>['shoulder','upper_arm','forearm','hand','dedos','dedos2','polegar','thigh','shin','foot','toe'].map(b=>b+'.'+s))],nb=OS.length*4+3;
function abre(L){for(const c of L){const s=typeof atob==='function'?atob(c.b):Buffer.from(c.b,'base64').toString('binary'),u=new Uint8Array(s.length);for(let i=0;i<s.length;i++)u[i]=s.charCodeAt(i);c.v=new Int16Array(u.buffer);delete c.b}return L}
// giros no tempo t; k mistura com a pose anterior
function pose(c,t,M){let u=c.c?((t%c.d)+c.d)%c.d:Math.min(Math.max(t,0),c.d);const f=u/c.d*(c.q-1),i=Math.min(c.q-2,Math.floor(f)),k=f-i,a=i*nb,b=a+nb,v=c.v,R={};for(let j=0;j<OS.length;j++){const x=a+j*4,y=b+j*4,r=[0,1,2,3].map(n=>v[x+n]*(1-k)+v[y+n]*k),l=Math.hypot(...r)||1;R[OS[j]]=r.map(n=>n/l)}
  const e=nb-3,p=[0,1,2].map(n=>(v[a+e+n]*(1-k)+v[b+e+n]*k)/1e4),h=M.ossos[0].a,q=h[1]/.917;R.raiz=[p[0]*q,(p[1]-1)*h[1],p[2]*q];R.solto=!!c.s;return R}
function mistura(A,B,k){const R={raiz:B.raiz.map((v,i)=>A.raiz[i]*(1-k)+v*k),solto:B.solto};for(const o of OS)R[o]=LP.ql(A[o],B[o],k);return R}
G.MV={abre,pose,mistura,OS};if(typeof module!=='undefined')module.exports=G.MV})(typeof self!=='undefined'?self:globalThis);
