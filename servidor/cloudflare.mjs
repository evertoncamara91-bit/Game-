// ENCAIXE PARA A CLOUDFLARE: cada sala, cada parte das contas, o mundo e a lista são um objeto que ela põe na máquina que quiser
import {DurableObject} from 'cloudflare:workers';
import {Contas,Mundo,Lista,Sala,CFG,porta,salaOk,origemOk,parteDe} from './nucleo.mjs';
import {google,cfgG,biscoito} from './google.mjs';
const amb=e=>({cfg:{...CFG,codigoDono:e.MODO_DEUS==='ligado'?e.CODIGO_DONO||'':'',google:cfgG(e),codigoCopia:e.CODIGO_COPIA||'',...(e.POR_SALA?{porSala:+e.POR_SALA}:{})},contas:i=>e.CONTAS.get(e.CONTAS.idFromName('c'+i)),mundo:()=>e.MUNDO.get(e.MUNDO.idFromName('mundo')),lista:()=>e.LISTA.get(e.LISTA.idFromName('lista')),sala:id=>e.SALA.get(e.SALA.idFromName(id))});
// os métodos do núcleo viram chamadas entre máquinas
const casca=(K,N)=>{const X=class extends DurableObject{constructor(c,e){super(c,e);this.n=new K(c.storage,amb(e))}};for(const m of N)X.prototype[m]=function(...a){return this.n[m](...a)};return X};
export const ContasDO=casca(Contas,['cria','entra','quem','sai','recupera','pendeG','trocaG','entraG','criaG','ligaG','dono','guarda','busca','copia']);
export const MundoDO=casca(Mundo,['le','rascunho','rabisca','larga','publica','volta','entraSala','saiSala','copia']);
export const ListaDO=casca(Lista,['acha','conta','quantos']);
export class SalaDO extends DurableObject{
 sala(id){return this.s||=new Sala(id,amb(this.env))}
 async mundoMudou(d){return this.s?this.s.mundoMudou(d):0}
 async fetch(r){const s=this.sala(new URL(r.url).searchParams.get('sala')),[a,b]=Object.values(new WebSocketPair());b.accept();const con={manda:t=>{try{b.send(t)}catch(e){}},fecha:m=>{try{b.close(4000,m)}catch(e){}}},v=await s.chega(con);b.addEventListener('message',e=>{s.recebe(v,e.data).catch(e=>console.error(e))});const f=()=>s.sai(v);b.addEventListener('close',f);b.addEventListener('error',f);return new Response(null,{status:101,webSocket:a})}
}
export default{async fetch(r,e){const u=new URL(r.url),o=r.headers.get('origin'),OR=[u.origin,...(e.ORIGENS||'').split(',').filter(Boolean)],ok=origemOk(o,OR);
 if(u.pathname==='/ws'){const id=u.searchParams.get('sala');if(r.headers.get('upgrade')!=='websocket'||!salaOk(id)||!ok)return new Response('',{status:403});return e.SALA.get(e.SALA.idFromName(id)).fetch(r)}
 if(!u.pathname.startsWith('/api/'))return e.ASSETS?e.ASSETS.fetch(r):new Response('',{status:404});
 if(r.method==='GET'&&u.pathname.startsWith('/api/google/')){const g=await google(u,r.headers.get('cookie'),amb(e),parteDe),H=new Headers({location:g.loc,'cache-control':'no-store','referrer-policy':'no-referrer'});for(const c of g.ck)H.append('set-cookie',c);return new Response(null,{status:302,headers:H})}
 const h={'content-type':'application/json','cache-control':'no-store',vary:'Origin'};if(!ok)return new Response('{"erro":"origem"}',{status:403,headers:h});if(o){h['access-control-allow-origin']=o;h['access-control-allow-headers']='content-type'}if(r.method==='OPTIONS')return new Response(null,{status:204,headers:h});
 if(+(r.headers.get('content-length')||0)>CFG.save*2)return new Response('{"erro":"grande"}',{status:413,headers:h});let j=null;try{j=await r.json()}catch(x){}if(u.pathname==='/api/troca'&&j&&typeof j==='object')j.k=biscoito(r.headers.get('cookie'),'dg_k');
 let a;try{a=await porta(u.pathname,j,r.headers.get('cf-connecting-ip')||'?',amb(e))}catch(x){console.error(x);a={st:500,erro:'O servidor tropeçou. Tente de novo.'}}return new Response(JSON.stringify(a),{status:a.st||200,headers:h})}};
