// NÚCLEO DO SERVIDOR DO DEGOLA. Não sabe em que empresa está rodando: só usa o que recebe.
// cofre  = { get(k), put(k,v), delete(k), list({prefix,startAfter,limit}) -> Map }   guarda para sempre
// amb    = { contas(i), mundo(), lista(), sala(id), cfg }           as outras peças (cada uma pode estar em outra máquina: tudo aqui é assíncrono e vira JSON)
// Trocar de empresa = escrever outro encaixe (veja node.mjs e cloudflare.mjs). Este arquivo não muda.
import {confere} from './fiscal.mjs';
export const PROTO=1,PARTES=64;
export const CFG={porSala:20,porPalavra:20,bytes:14000,porSeg:60,quadro:125,perto:160,vida:90*864e5,parado:60000,save:900000,rascunho:4000,porVez:200,mundo:20000};
const te=new TextEncoder,hex=b=>[...new Uint8Array(b)].map(x=>x.toString(16).padStart(2,'0')).join('');
const sorte=n=>hex(crypto.getRandomValues(new Uint8Array(n))),sha=async s=>hex(await crypto.subtle.digest('SHA-256',te.encode(s)));
const igual=(a,b)=>{if(a.length!==b.length)return false;let d=0;for(let i=0;i<a.length;i++)d|=a.charCodeAt(i)^b.charCodeAt(i);return d===0};
const nu=(v,a)=>typeof v==='number'&&Number.isFinite(v)&&Math.abs(v)<=a;
export const nomeOk=u=>typeof u==='string'&&/^[a-z0-9_]{3,16}$/.test(u);
// a conta mora sempre na mesma parte: crescer = mais máquinas dividindo as 64 partes
export const parteDe=u=>{let h=2166136261;for(let i=0;i<u.length;i++)h=Math.imul(h^u.charCodeAt(i),16777619);return(h>>>0)%PARTES};
async function mistura(s,sal){const k=await crypto.subtle.importKey('raw',te.encode(s),'PBKDF2',false,['deriveBits']);return hex(await crypto.subtle.deriveBits({name:'PBKDF2',hash:'SHA-256',salt:te.encode(sal),iterations:100000},k,256))}
const erro=(e,st=400)=>({st,erro:e});
// texto grande vai em pedaços: nem todo cofre aceita valor grande
async function poeG(c,k,s){const n=Math.ceil(s.length/30000)||1,v=sorte(4),a=await c.get(k);for(let i=0;i<n;i++)await c.put(`${k}:${v}:${i}`,s.slice(i*30000,(i+1)*30000));await c.put(k,{v,n});if(a)for(let i=0;i<a.n;i++)await c.delete(`${k}:${a.v}:${i}`)}
async function leG(c,k){const a=await c.get(k);if(!a)return null;let s='';for(let i=0;i<a.n;i++)s+=await c.get(`${k}:${a.v}:${i}`)??'';return s}

// mudança de empresa: só existe enquanto CODIGO_COPIA estiver na configuração. Lê aos poucos (leva) ou grava (traz)
async function copia(c,cfg,{cod,de,p}){const C=cfg.codigoCopia;if(!C||C.length<24)return erro('Não existe.',404);if(typeof cod!=='string'||!igual(await sha(cod),await sha(C)))return erro('Código errado.',401);
 if(p){if(!Array.isArray(p)||p.length>20||p.some(x=>!Array.isArray(x)||typeof x[0]!=='string'))return erro('Pedido estranho.');for(const [k,v] of p)await c.put(k,v);return{st:200,n:p.length}}
 const L=[...await c.list({prefix:'',limit:20,...(de?{startAfter:String(de)}:{})})];return{st:200,p:L,fim:L.length<20?1:0}}

// ===================== CONTAS: nome, senha, sessão e jogo salvo =====================
export class Contas{
 constructor(cofre,amb){this.c=cofre;this.cfg=amb.cfg;this.amb=amb;this.fr=new Map}
 // segura quem tenta demais (por conta e por endereço)
 freio(k,max,ms){const n=Date.now();let f=this.fr.get(k);if(!f||n>f.t){f={q:0,t:n+ms};this.fr.set(k,f)}if(this.fr.size>5000)for(const [a,b] of this.fr)if(n>b.t)this.fr.delete(a);return++f.q>max}
 async sessao(u,ap){const s=sorte(24),L=await this.c.list({prefix:'s:'+u+':'}),V=[...L].sort((a,b)=>a[1].t-b[1].t);for(const [k,v] of V)if(v.t<Date.now())await this.c.delete(k);if(V.length>=8)await this.c.delete(V[0][0]);await this.c.put('s:'+u+':'+await sha(s),{t:Date.now()+this.cfg.vida,ap:String(ap||'').slice(0,60)});return u+'.'+s}
 async cria({u,s,ip,ap}){if(!nomeOk(u))return erro('O nome precisa ter de 3 a 16 letras ou números.');if(typeof s!=='string'||s.length<8||s.length>100)return erro('A senha precisa ter pelo menos 8 letras.');if(s.toLowerCase()===u)return erro('A senha não pode ser igual ao nome.');if(this.cfg.google)return erro('Conta nova agora é pelo Google.',403);if(this.freio('c'+ip,6,36e5))return erro('Muitas contas novas. Tente mais tarde.',429);
  const sal=sorte(16),h=await mistura(s,sal),rec=sorte(8).match(/.{4}/g).join('-');if(await this.c.get('u:'+u))return erro('Esse nome já tem dono.',409);await this.c.put('u:'+u,{sal,h,r:await sha(rec),t:Date.now(),dono:0});return{st:200,token:await this.sessao(u,ap),u,rec}}
 async entra({u,s,ip,ap}){const N=erro('Nome ou senha errados.',401);if(!nomeOk(u)||typeof s!=='string'||s.length>100)return N;if(this.freio('e'+u+ip,8,6e5)||this.freio('i'+ip,40,6e5)||this.freio('t'+u,60,6e5))return erro('Muitas tentativas. Espere 10 minutos.',429);const c=await this.c.get('u:'+u),h=await mistura(s,c?c.sal:'nada');if(!c?.h||!igual(h,c.h))return N;return{st:200,token:await this.sessao(u,ap),u,dono:this.edono(c)}}
 async quem(tk){if(typeof tk!=='string'||tk.length>90)return null;const [u,s]=tk.split('.');if(!nomeOk(u)||!s)return null;const k='s:'+u+':'+await sha(s),v=await this.c.get(k);if(!v)return null;if(v.t<Date.now()){await this.c.delete(k);return null}const c=await this.c.get('u:'+u);return c?{u,dono:this.edono(c),g:c.g?1:0,k}:null}
 // sem o modo Deus ligado na configuração, ninguém é dono, nem quem já foi
 edono(c){return c.dono&&this.cfg.codigoDono?1:0}
 async sai({token}){const q=await this.quem(token);if(q)await this.c.delete(q.k);return{st:200}}
 // esqueceu a senha: o código dado na criação vale uma vez e já vem outro
 async recupera({u,rec,s,ip,ap}){if(!nomeOk(u)||typeof rec!=='string'||rec.length>40)return erro('Código errado.',401);if(this.freio('r'+u,6,36e5)||this.freio('i'+ip,40,6e5))return erro('Muitas tentativas. Espere uma hora.',429);if(typeof s!=='string'||s.length<8||s.length>100)return erro('A senha precisa ter pelo menos 8 letras.');const c=await this.c.get('u:'+u);if(!c?.r||!igual(await sha(rec.trim().toLowerCase()),c.r))return erro('Código errado.',401);const sal=sorte(16),novo=sorte(8).match(/.{4}/g).join('-');await this.c.put('u:'+u,{...c,sal,h:await mistura(s,sal),r:await sha(novo)});for(const k of(await this.c.list({prefix:'s:'+u+':'})).keys())await this.c.delete(k);return{st:200,token:await this.sessao(u,ap),u,rec:novo,dono:this.edono(c)}}
 // ---- Google (google.mjs faz a conversa com ele). H = marca embaralhada da pessoa. Uma pessoa do Google = uma conta
 fila(f,k='v'){const p=(this[k]||Promise.resolve()).then(f,f);this[k]=p.catch(()=>{});return p}
 async pendeG({H,k}){for(const [a,b] of await this.c.list({prefix:'gp:',limit:50}))if(b.t<Date.now())await this.c.delete(a);const p=sorte(24);await this.c.put('gp:'+await sha(p),{H,k:await sha(k),t:Date.now()+9e5});return parteDe(H)+'.'+p}
 // troca o aviso do Google pela entrada na conta: a que já existe, a que está aberta neste aparelho, ou uma nova com o nome escolhido
 trocaG({pend,k,token,u,ap}){return this.fila(async()=>{const V=erro('Essa entrada venceu. Toque de novo em Entrar com Google.',401),pk='gp:'+await sha(String(pend).split('.')[1]),v=await this.c.get(pk);if(!v||v.t<Date.now()||typeof k!=='string'||!igual(await sha(k),v.k))return V;const H=v.H,de=n=>this.amb.contas(parteDe(n)),fim=async r=>{if(r.st===200){await this.c.put('gi:'+H,{u:r.u});await this.c.delete(pk)}return r};
  const a=await this.c.get('gi:'+H);if(a){await this.c.delete(pk);return de(a.u).entraG({u:a.u,H,ap})}
  const t=String(token||'').split('.')[0];if(nomeOk(t)){const r=await de(t).ligaG({token,H,ap});if(r.st!==401)return fim(r)}
  if(!u)return{st:200,novo:1};u=String(u).trim().toLowerCase();if(!nomeOk(u))return erro('O nome precisa ter de 3 a 16 letras ou números.');return fim(await de(u).criaG({u,H,ap}))},'vt')}   // fila própria: criaG e ligaG podem cair nesta mesma parte
 async entraG({u,H,ap}){const c=await this.c.get('u:'+u);if(!c||c.g!==H)return erro('Não achei sua conta.',401);return{st:200,token:await this.sessao(u,ap),u,dono:this.edono(c),g:1}}
 criaG({u,H,ap}){return this.fila(async()=>{const c=await this.c.get('u:'+u);if(c&&c.g!==H)return erro('Esse nome já tem dono.',409);if(!c)await this.c.put('u:'+u,{g:H,t:Date.now(),dono:0});return{st:200,token:await this.sessao(u,ap),u,dono:0,g:1,feita:1}})}
 // conta antiga, de senha, passa a ser do Google: a senha deixa de existir e os outros aparelhos saem
 ligaG({token,H,ap}){return this.fila(async()=>{const q=await this.quem(token);if(!q)return erro('Entre na sua conta.',401);const c=await this.c.get('u:'+q.u);if(c.g&&c.g!==H)return erro('Esta conta já é de outro Google. Saia dela antes.',409);const {sal,h,r,...f}=c;await this.c.put('u:'+q.u,{...f,g:H});for(const k of(await this.c.list({prefix:'s:'+q.u+':'})).keys())await this.c.delete(k);return{st:200,token:await this.sessao(q.u,ap),u:q.u,dono:this.edono(c),g:1,ligou:1}})}
 // vira o dono do mundo com o código secreto que só existe na configuração do servidor
 async dono({token,cod,ip}){const q=await this.quem(token);if(!q)return erro('Entre na sua conta.',401);if(this.freio('d'+ip,5,36e5)||this.freio('d'+q.u,5,36e5))return erro('Muitas tentativas.',429);const C=this.cfg.codigoDono;if(!C||C.length<12||typeof cod!=='string'||!igual(await sha(cod.trim()),await sha(C)))return erro('Código errado.',401);const c=await this.c.get('u:'+q.u);await this.c.put('u:'+q.u,{...c,dono:1});return{st:200,dono:1}}
 // jogo salvo. r = de qual versão ele partiu: se outro aparelho salvou depois, avisa em vez de apagar
 guarda(b){return this.fila(()=>this.guarda_(b),'vg')}
 async guarda_({token,d,r,forca}){const q=await this.quem(token);if(!q)return erro('Entre na sua conta.',401);if(typeof d!=='string'||d.length>this.cfg.save)return erro('Jogo salvo grande demais.',413);if(this.freio('g'+q.u,30,6e4))return erro('Devagar.',429);const m=await this.c.get('gm:'+q.u)||{r:0};if(!forca&&m.r!==(r|0))return{st:409,erro:'Outro aparelho salvou depois.',r:m.r,t:m.t};
  // o fiscal (fiscal.mjs) compara com o último jogo que ele mesmo conferiu
  const velho=m.r?await leG(this.c,'g:'+q.u):null,f=confere(velho,d,m.f,Date.now(),!m.f&&!!velho);if(f.corte||f.volta){const k='fa:'+q.u,l=await this.c.get(k)||[];l.push({t:Date.now(),corte:f.soma||0,volta:f.volta?1:0});await this.c.put(k,l.slice(-30));console.warn('fiscal',q.u,f.volta?'voltou':'cortou',Math.round(f.soma||0))}
  if(f.volta)return{st:422,erro:f.volta,volta:1,r:m.r,d:velho};
  await poeG(this.c,'g:'+q.u,f.d);const n={r:m.r+1,t:Date.now()};await this.c.put('gm:'+q.u,{...n,f:f.f});return{st:200,...n,...(f.corte?{corte:f.corte}:{})}}
 copia(o){return copia(this.c,this.cfg,o)}
 async busca({token}){const q=await this.quem(token);if(!q)return erro('Entre na sua conta.',401);const m=await this.c.get('gm:'+q.u);return{st:200,u:q.u,dono:q.dono,g:q.g,r:m?.r||0,t:m?.t||0,d:m?await leG(this.c,'g:'+q.u):null}}
}

// ===================== MUNDO: tudo que o dono construiu. Rascunho só ele vê; publicado vale para todos =====================
// peça = {id, t:tipo, x,y,z, r:giro, e:[tamanho], c:cor, f:{o que faz}}
export function limpaPeca(p){if(!p||typeof p!=='object'||typeof p.id!=='string'||!/^[a-z0-9]{4,16}$/.test(p.id)||typeof p.t!=='string'||!/^[a-z0-9_:]{1,40}$/.test(p.t)||!nu(p.x,2000)||!nu(p.y,500)||!nu(p.z,2000))return null;const q={id:p.id,t:p.t,x:p.x,y:p.y,z:p.z,r:nu(p.r,100)?p.r:0};if(Array.isArray(p.e)&&p.e.length===3&&p.e.every(v=>nu(v,200)&&v>=.02))q.e=p.e;if(nu(p.c,0xffffff)&&p.c>=0)q.c=p.c|0;if(p.f&&typeof p.f==='object'&&!Array.isArray(p.f)){const s=JSON.stringify(p.f);if(s.length>1500)return null;q.f=JSON.parse(s)}return q}
export class Mundo{
 constructor(cofre,amb){this.c=cofre;this.amb=amb;this.cfg=amb.cfg;this.v=Promise.resolve()}
 // um pedido de mudança por vez, na ordem em que chegou
 fila(f){const p=this.v.then(f,f);this.v=p.catch(()=>{});return p}
 async abre(){if(this.P)return;const P=new Map,R=new Map;for(const [k,v] of await this.c.list({prefix:'p:'}))P.set(k.slice(2),v);for(const [k,v] of await this.c.list({prefix:'r:'}))R.set(k.slice(2),v);this.rev=await this.c.get('rev')||0;this.S=new Set((await this.c.list({prefix:'s:'})).keys());this.P=P;this.R=R}
 le(desde=-1){return this.fila(async()=>{await this.abre();if(desde===this.rev)return{rev:this.rev,p:[],t:[]};if(desde>0&&desde<this.rev&&this.rev-desde<=30){const p=new Map,t=new Set;let ok=true;for(let r=desde+1;r<=this.rev;r++){const h=await leG(this.c,'h:'+r);if(!h){ok=false;break}const d=JSON.parse(h);for(const q of d.p){p.set(q.id,q);t.delete(q.id)}for(const i of d.t){p.delete(i);t.add(i)}}if(ok)return{rev:this.rev,p:[...p.values()],t:[...t]}}return{rev:this.rev,p:[...this.P.values()],t:[],tudo:1}})}
 rascunho(){return this.fila(async()=>{await this.abre();return[...this.R].map(([id,p])=>p||{id,fora:1})})}
 // muda o rascunho: p = peças novas ou mexidas, t = peças tiradas
 rabisca({p=[],t=[]}){return this.fila(async()=>{await this.abre();if(!Array.isArray(p)||!Array.isArray(t)||p.length+t.length>this.cfg.porVez)return erro('Mudança grande demais de uma vez.');const L=p.map(limpaPeca);if(L.includes(null)||t.some(i=>typeof i!=='string'||!/^[a-z0-9]{4,16}$/.test(i)))return erro('Peça com medida errada.');if(this.R.size+L.length+t.length>this.cfg.rascunho)return erro('Publique antes de continuar: o rascunho está cheio.');for(const q of L){this.R.set(q.id,q);await this.c.put('r:'+q.id,q)}for(const i of t){if(this.P.has(i)){this.R.set(i,0);await this.c.put('r:'+i,0)}else{this.R.delete(i);await this.c.delete('r:'+i)}}return{st:200,n:this.R.size}})}
 larga(){return this.fila(async()=>{await this.abre();const L=[...this.R.keys()];for(const i of L)await this.c.delete('r:'+i);this.R.clear();return{st:200,ids:L,volta:L.map(i=>this.P.get(i)).filter(Boolean)}})}
 async grava(p,t){const a={p:[],t:[]};for(const q of [...p.map(q=>q.id),...t]){const v=this.P.get(q);v?a.p.push(v):a.t.push(q)}const rev=this.rev+1;await poeG(this.c,'h:'+rev,JSON.stringify({p,t,a,q:Date.now()}));for(const q of p){this.P.set(q.id,q);await this.c.put('p:'+q.id,q)}for(const i of t){this.P.delete(i);await this.c.delete('p:'+i)}await this.c.put('rev',this.rev=rev);const d={rev,p,t};await this.avisa(d);return d}
 async avisa(d){await Promise.all([...this.S].map(async k=>{try{if(!await this.amb.sala(k.slice(2)).mundoMudou(d))throw 0}catch(e){this.S.delete(k);await this.c.delete(k)}}))}
 publica(){return this.fila(async()=>{await this.abre();if(!this.R.size)return erro('Não há nada novo para publicar.');const p=[],t=[];for(const [i,q] of this.R)q?p.push(q):t.push(i);if(this.P.size+p.length>this.cfg.mundo)return erro('O mundo chegou ao limite de peças.');const d=await this.grava(p,t);for(const i of this.R.keys())await this.c.delete('r:'+i);this.R.clear();return{st:200,rev:d.rev,n:p.length+t.length}})}
 // desfaz a última publicação (e assim por diante, para trás)
 volta(){return this.fila(async()=>{await this.abre();let r=await this.c.get('vt');if(!r||r.em!==this.rev)r={de:this.rev,em:this.rev};const h=r.de>0?await leG(this.c,'h:'+r.de):null;if(!h)return erro('Não há mais o que voltar.');const {a}=JSON.parse(h),d=await this.grava(a.p,a.t);await this.c.put('vt',{de:r.de-1,em:d.rev});return{st:200,rev:d.rev}})}
 copia(o){return this.fila(async()=>{const r=await copia(this.c,this.cfg,o);if(o.p)this.P=null;return r})}
 entraSala(id){return this.fila(async()=>{await this.abre();if(!this.S.has('s:'+id)){this.S.add('s:'+id);await this.c.put('s:'+id,1)}return this.rev})}
 saiSala(id){return this.fila(async()=>{await this.abre();this.S.delete('s:'+id);await this.c.delete('s:'+id)})}
}

// ===================== LISTA: em qual mar cada um entra. Encheu um, abre outro =====================
export class Lista{
 constructor(cofre,amb){this.cfg=amb.cfg;this.L=new Map}
 async acha(){const n=Date.now();for(const [k,v] of this.L)if(n-v.t>90000)this.L.delete(k);let b=null;for(const [k,v] of this.L){v.g=v.g.filter(t=>n-t<15000);const q=v.n+v.g.length;if(q<this.cfg.porSala&&(!b||q>b.q))b={k,v,q}}if(!b){let i=1;while(this.L.has('mar-'+i))i++;b={k:'mar-'+i,v:{n:0,g:[],t:n}};this.L.set(b.k,b.v)}b.v.g.push(n);return{st:200,sala:b.k}}
 async conta(id,n){const v=this.L.get(id)||{g:[]};v.n=n;v.t=Date.now();v.g=v.g.slice(1);n?this.L.set(id,v):this.L.delete(id)}
 async quantos(){return{st:200,salas:this.L.size,gente:[...this.L.values()].reduce((a,v)=>a+v.n,0)}}
}

// ===================== SALA: até 20 pessoas no mesmo mar =====================
// con = { manda(texto), fecha(motivo) }. A sala põe o número de quem mandou: ninguém fala no lugar do outro.
export const salaOk=id=>typeof id==='string'&&/^(mar-\d{1,6}|p-[0-9a-f]{24})$/.test(id);
export class Sala{
 constructor(id,amb){this.id=id;this.amb=amb;this.cfg=amb.cfg;this.G=new Map;this.T=0;this.k=0;this.rev=-1}
 async chega(con){const p={con,id:'',q:0,qt:0,vis:Date.now(),e:null,su:0,u:'',dono:0};const t=setTimeout(()=>{if(!p.id)con.fecha('demorou')},10000);p.t=t;return p}
 async recebe(p,s){const n=Date.now();if(typeof s!=='string'||s.length>this.cfg.bytes&&!p.dono||s.length>200000)return p.con.fecha('grande');if(n-p.qt>1000){p.qt=n;p.q=0}if(++p.q>this.cfg.porSeg)return p.q>this.cfg.porSeg*4?p.con.fecha('rapido'):0;p.vis=n;let o;try{o=JSON.parse(s)}catch(e){return p.con.fecha('texto')}if(!o||typeof o!=='object')return;
  if(!p.id){if(o.k!=='entra'||p.ent)return;p.ent=1;return this.entra(p,o)}
  if(o.k==='e'){if(!Array.isArray(o.p)||!nu(o.p[0],5000)||!nu(o.p[2],5000))return;o.i=p.id;p.e=JSON.stringify(o);p.x=o.p[0];p.z=o.p[2];p.su=++this.k;return}
  if(o.k==='D')return this.deus(p,o);
  if(typeof o.k!=='string'||o.k==='entra'||o.k==='S'||o.k==='M'||o.k==='L'||o.k==='R'||o.k.length>12)return;o.i=p.id;const m=JSON.stringify(o);if(o.k==='o')p.o=m;
  if(o.pra!==undefined){this.G.get(o.pra)?.con.manda(m);return}for(const q of this.G.values())if(q!==p)q.con.manda(m)}
 async entra(p,o){if(o.v!==PROTO){p.con.manda(JSON.stringify({k:'S',erro:'versao'}));return p.con.fecha('versao')}let c=null;if(o.token){const u=String(o.token).split('.')[0];if(nomeOk(u))c=await this.amb.contas(parteDe(u)).quem(o.token)}
  const max=this.id.startsWith('mar-')?this.cfg.porSala:this.cfg.porPalavra;if(this.G.size>=max&&!c?.dono){p.con.manda(JSON.stringify({k:'S',erro:'cheia'}));return p.con.fecha('cheia')}
  if(this.rev<0)this.rev=await(this.liga||=this.amb.mundo().entraSala(this.id));if(p.fim)return;clearTimeout(p.t);if(c)for(const q of this.G.values())if(q.u===c.u){q.con.manda(JSON.stringify({k:'S',erro:'outro'}));this.sai(q);q.con.fecha('outro')}
  p.id=sorte(5);p.u=c?c.u:'';p.dono=c?.dono||0;this.G.set(p.id,p);p.con.manda(JSON.stringify({k:'S',i:p.id,sala:this.id,u:p.u,dono:p.dono,rev:this.rev,gente:this.G.size,max}));for(const q of this.G.values())if(q!==p&&q.o)p.con.manda(q.o);
  const m=await this.amb.mundo().le(Number.isInteger(o.rev)?o.rev:-1);if(m.p.length||m.t.length||m.tudo)this.mandaM(p,m);if(p.dono){const r=await this.amb.mundo().rascunho();if(r.length)p.con.manda(JSON.stringify({k:'R',p:r}))}
  this.conta();if(!this.T)this.T=setInterval(()=>this.quadro(),this.cfg.quadro)}
 // mundo grande vai em pedaços
 mandaM(p,m){const N=250;for(let i=0;i===0||i<m.p.length;i+=N)p.con.manda(JSON.stringify({k:'M',rev:m.rev,p:m.p.slice(i,i+N),t:i?[]:m.t,...(m.tudo&&!i?{tudo:1}:{}),...(i+N<m.p.length?{mais:1}:{})}))}
 async mundoMudou(d){if(!this.G.size)return 0;this.rev=d.rev;for(const p of this.G.values())this.mandaM(p,d);return 1}
 async deus(p,o){const R=r=>p.con.manda(JSON.stringify({k:'R',q:o.q,...r}));if(!p.dono)return R({st:403,erro:'Só o dono do mundo pode construir.'});const M=this.amb.mundo();if(o.a==='rabisca')return R(await M.rabisca({p:o.p,t:o.t}));if(o.a==='publica')return R(await M.publica());if(o.a==='larga')return R(await M.larga());if(o.a==='volta')return R(await M.volta());R({st:400,erro:'?'})}
 // junta a posição de todos num recado só: perto 8 vezes por segundo, longe 1 vez
 quadro(){const n=Date.now(),D=(this.d=(this.d||0)+1);for(const p of this.G.values())if(n-p.vis>this.cfg.parado){this.sai(p);p.con.fecha('parado')}for(const p of this.G.values()){const L=[];p.viu||=new Map;for(const q of this.G.values()){if(q===p||!q.e||p.viu.get(q.id)===q.su)continue;const l=p.x!==undefined&&Math.hypot(q.x-p.x,q.z-p.z)>this.cfg.perto;if(l&&(D+q.su)%8&&p.viu.has(q.id)&&D-(p.lg?.get(q.id)||0)<8)continue;p.viu.set(q.id,q.su);(p.lg||=new Map).set(q.id,D);L.push(q.e)}if(L.length)p.con.manda('{"k":"L","l":['+L.join(',')+']}')}if(D%240===0)this.conta()}
 conta(){if(this.id.startsWith('mar-'))this.amb.lista().conta(this.id,this.G.size).catch(()=>{})}
 sai(p){clearTimeout(p.t);p.fim=1;if(!p.id||this.G.get(p.id)!==p)return;this.G.delete(p.id);for(const q of this.G.values()){q.viu?.delete(p.id);q.lg?.delete(p.id);q.con.manda(JSON.stringify({k:'x',i:p.id,n:1e15}))}this.conta();if(!this.G.size){clearInterval(this.T);this.T=0;this.rev=-1;this.liga=null;this.amb.mundo().saiSala(this.id).catch(()=>{});this.vazia?.()}}
}

// ===================== PORTA: os pedidos que não são ao vivo =====================
export async function porta(c,b,ip,amb){if(c==='/api/vivo')return{st:200,ok:1,v:PROTO,google:amb.cfg.google?1:0,...await amb.lista().quantos()};if(c==='/api/acha')return amb.lista().acha();if(c==='/api/troca'){const m=/^(\d{1,2})\.[0-9a-f]{48}$/.exec(b?.pend||'');if(!m||+m[1]>=PARTES)return erro('Pedido estranho.');return amb.contas(+m[1]).trocaG({pend:b.pend,k:b.k,token:b.token,u:b.u,ap:b.ap})}if(c==='/api/copia'){if(!amb.cfg.codigoCopia)return erro('Não existe.',404);if(b?.g==='mundo')return amb.mundo().copia({cod:b.cod,de:b.de,p:b.p});if(Number.isInteger(b?.g)&&b.g>=0&&b.g<PARTES)return amb.contas(b.g).copia({cod:b.cod,de:b.de,p:b.p});return erro('Pedido estranho.')}const f={cria:1,entra:1,recupera:1,sai:0,dono:0,guarda:0,busca:0},m=c.replace('/api/','');if(!Object.hasOwn(f,m))return erro('Não existe.',404);if(!b||typeof b!=='object')return erro('Pedido vazio.');if(typeof b.u==='string')b.u=b.u.trim().toLowerCase();const u=f[m]?b.u:String(b.token||'').split('.')[0];if(!nomeOk(u))return f[m]?erro('O nome precisa ter de 3 a 16 letras ou números.'):erro('Entre na sua conta.',401);return amb.contas(parteDe(u))[m]({...b,ip})}
export const origemOk=(o,L)=>!o||L.some(x=>x==='*'||o===x||x.startsWith('*.')&&o.startsWith('https://')&&o.endsWith(x.slice(1)));
