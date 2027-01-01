// O fiscal sozinho, com o relógio na mão. node teste-fiscal.mjs
import {confere,bens,RITMO} from './fiscal.mjs';let n=0,b=0;const ok=(t,c,x='')=>{n++;if(!c)b++;console.log(c?'ok  ':'RUIM',t,c?'':JSON.stringify(x))};
const J=(din,o={})=>JSON.stringify({mare_v1:JSON.stringify({v:1,din,inv:{},...o})}),din=r=>JSON.parse(JSON.parse(r.d).mare_v1).din,H=36e5;let t=1e12;
let r=confere(null,J(40),null,t);ok('começo',din(r)===40&&!r.corte);r=confere(null,J(1e6),null,t);ok('primeiro jogo tem teto',din(r)<=RITMO.comeco+2400,din(r));
// robô que pede o máximo a cada 45 s por 3 dias: nunca passa do ritmo do dia
{let d=J(40),f=null;for(let i=0;i<5760;i++){t+=45e3;const x=confere(d,J(1e7),f,t);d=x.d;f=x.f}ok('quem força o dia todo fica no teto do dia',din({d})<=RITMO.dia*4.3,din({d}))}
// trocar coisa por dinheiro não é ganho
{let f={h:0,d:0,t};const a=J(0,{inv:{ferro:100}}),x=confere(a,J(2500),f,t);ok('vender o que tem passa mesmo sem saldo',!x.corte&&din(x)===2500,x);const y=confere(J(2500),J(0,{inv:{ferro:60}}),f,t);ok('comprar também',!y.volta&&!y.corte,y)}
{const x=confere(J(3000),J(0,{fr:{l:[{k:'medio',c:100,v:100,n:6,p:{},b:{}}]}}),{h:0,d:0,t},t);ok('comprar navio passa',!x.volta&&!x.corte,x)}
{const x=confere(J(0,{cas:[{k:'sede',et:5,bau:[]}]}),J(3324),{h:0,d:0,t},t);ok('vender a casa passa',!x.corte,x)}
{const x=confere(J(500),J(500,{inv:{po:200}}),{h:0,d:0,t},t);ok('mercadoria inventada volta',!!x.volta||din(x)===0,x)}
for(const [q,d] of [['lixo','{'],['vazio','{}'],['lista',JSON.stringify({mare_v1:'[]'})],['infinito',J(0).replace('"din\\":0','"din\\":1e999')],['texto',J('9999')]]){let k=1;try{const x=confere(J(10),d,null,t);if(q==='texto'||q==='infinito')k=din(x)<1e5}catch(e){k=0}ok('aguenta '+q,k)}
{const x=confere(J(10),J(10,{inv:JSON.parse('{"__proto__":5,"constructor":9}'),fr:{l:[null,{k:'constructor'}]},cas:[null,5]}),null,t);ok('nome malicioso não engana',Number.isFinite(x.f.h)&&!x.volta,x)}
console.log(n-b,'de',n);process.exit(b?1:0);
