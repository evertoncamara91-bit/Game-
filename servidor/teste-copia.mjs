// Muda de empresa de verdade: enche um servidor Node, leva tudo para o da Cloudflare (local) e confere lá
import {spawn,execFileSync} from 'node:child_process';import {rmSync} from 'node:fs';import WebSocket from 'ws';
const COP='copia-de-teste-1234567890abcdef',COD='codigo-de-teste-123',A='http://localhost:8795',B='http://localhost:8796',P=[],L=[];
const ok=(n,v,x='')=>{L.push(!!v);console.log(v?'ok  ':'RUIM',n,v?'':JSON.stringify(x))},dorme=t=>new Promise(k=>setTimeout(k,t));
const pede=async(u,c,o)=>(await fetch(u+'/api/'+c,{method:'POST',body:JSON.stringify(o)})).json().catch(()=>({}));
const liga=(u,token)=>new Promise(k=>{const w=new WebSocket(u.replace('http','ws')+'/ws?sala=mar-1'),M=new Map;w.on('open',()=>w.send(JSON.stringify({k:'entra',v:1,token,rev:-1})));w.D=o=>new Promise(r=>{const q=Math.random();w.on('message',d=>{const m=JSON.parse(d);if(m.k==='R'&&m.q===q)r(m)});w.send(JSON.stringify({k:'D',q,...o}))});w.on('message',d=>{const m=JSON.parse(d);if(m.k==='M'){for(const p of m.p)M.set(p.id,p);if(!m.mais)k({w,M})}})});
rmSync('/tmp/dg-copia.db',{force:true});rmSync('/tmp/dg-copia-cf',{recursive:true,force:true});
try{
 P.push(spawn('node',['node.mjs'],{env:{...process.env,PORTA:8795,BANCO:'/tmp/dg-copia.db',CODIGO_DONO:COD,MODO_DEUS:'ligado',CODIGO_COPIA:COP,ORIGENS:'*'},stdio:'ignore'}));
 P.push(spawn('node_modules/.bin/wrangler',['dev','--cwd','..','--port','8796','--persist-to','/tmp/dg-copia-cf','--var','CODIGO_DONO:'+COD,'--var','MODO_DEUS:ligado','--var','CODIGO_COPIA:'+COP],{stdio:'ignore',detached:true}));
 for(const u of[A,B])for(let i=0;i<90;i++){try{if((await fetch(u+'/api/vivo')).ok)break}catch(e){}await dorme(1000)}
 const jogo=JSON.stringify({x:'"á"'.repeat(60000)}),a=await pede(A,'cria',{u:'everton',s:'senha-boa-1'});await pede(A,'dono',{token:a.token,cod:COD});await pede(A,'guarda',{token:a.token,d:jogo,r:0});for(let i=0;i<5;i++)await pede(A,'cria',{u:'gente'+i,s:'senha-gente-'+i});
 const g=await liga(A,a.token);await g.w.D({a:'rabisca',p:Array.from({length:150},(_,i)=>({id:'peca'+i,t:'bloco',x:i,y:0,z:1,e:[1,1,1]}))});await g.w.D({a:'publica'});g.w.close();
 ok('sem o código não copia',(await pede(A,'copia',{g:0,cod:'chute'})).st===401);
 const E={...process.env,DE:A,PARA:B,CODIGO_COPIA:COP},r=execFileSync('node',['copia.mjs'],{env:E}).toString();ok('copiou e conferiu',/diferentes 0/.test(r),r);console.log('    ',r.trim());
 const b=await pede(B,'entra',{u:'everton',s:'senha-boa-1'});ok('entra no novo com a mesma senha, ainda dono',b.st===200&&b.dono===1,b);ok('quem já estava dentro continua dentro',(await pede(B,'busca',{token:a.token})).d===jogo);ok('os outros também',(await pede(B,'entra',{u:'gente4',s:'senha-gente-4'})).st===200);
 const h=await liga(B,b.token);ok('o mundo construído está lá',h.M.size===150,h.M.size);h.w.close();
 let n=0;try{execFileSync('node',['copia.mjs'],{env:E,stdio:'pipe'})}catch(e){n=1}ok('não passa por cima de um servidor com gente',n);
}finally{P[0].kill();try{process.kill(-P[1].pid)}catch(e){}}
console.log(L.filter(Boolean).length,'de',L.length);process.exit(L.every(Boolean)?0:1);
