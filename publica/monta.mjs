// Monta a versão para os amigos: baixa o jogo já testado, tira ferramentas de teste, encurta e embaralha o código
import {transform,build} from 'esbuild';import {mkdir,writeFile,readFile} from 'node:fs/promises';import {createHash} from 'node:crypto';
const V=process.env.VERSAO||'f93d36da29780134d9961f655570ad53f0828a4d',B=`https://raw.githubusercontent.com/evertoncamara91-bit/Game-/${V}/`,DBG=!!process.env.DBG;
// no Vercel os arquivos do jogo estão na pasta de cima; fora dali, baixa do GitHub
const pega=async f=>{try{return await readFile(new URL('../'+f,import.meta.url))}catch(e){}for(let i=0;;i++){const r=await fetch(B+f);if(r.ok)return Buffer.from(await r.arrayBuffer());if(i>4)throw Error(f+' '+r.status);await new Promise(k=>setTimeout(k,4000*(i+1)))}};
const troca=(s,a,b)=>{if(s.split(a).length!==2)throw Error('nao achei: '+a);return s.replace(a,()=>b)};
let h=(await pega('index.html')).toString();
if(!DBG)h=troca(h,"if(/^#debug/.test(location.hash))window.__g=","if(false)window.__g=");
const VJ=(process.env.VERCEL_GIT_COMMIT_SHA||String(Date.now())).slice(0,12);h=troca(h,"const VERJ='dev'",`const VERJ='${VJ}'`);h=h.replace('const ROTON=true','const ROTON=false');h=h.replace(/<meta name="claude:search"[^>]*>\n?/,'');
h=troca(h,'<title>','<meta name="robots" content="noindex,nofollow"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="theme-color" content="#f5f0e3"><title>');
const O={minify:true,legalComments:'none',charset:'utf8'};
const a=h.indexOf('<script type="module">')+22,b=h.indexOf('</script>',a);
// o motor 3D (three) vai junto no mesmo arquivo: não depende de outro site
const js=(await build({stdin:{contents:h.slice(a,b),resolveDir:import.meta.dirname,loader:'js'},alias:{'three/addons':'three/examples/jsm'},bundle:true,write:false,...O,format:'esm',target:'es2022'})).outputFiles[0].text.replaceAll('</script','<\\/script');
h=h.slice(0,a)+js+h.slice(b);
h=h.replace(/<script type="importmap">[\s\S]*?<\/script>\n?/,'');if(h.includes('cdn.jsdelivr'))throw Error('sobrou site de fora');
let o='',i=0;for(const m of h.matchAll(/<style>([\s\S]*?)<\/style>/g)){o+=h.slice(i,m.index)+'<style>'+(await transform(m[1],{...O,loader:'css'})).code+'</style>';i=m.index+m[0].length}h=o+h.slice(i);
{const i=h.indexOf('<script>\n// ABERTURA')+8,j=h.indexOf('</script>',i);if(i<8)throw Error('abertura');h=h.slice(0,i)+(await transform(h.slice(i,j),{...O,loader:'js'})).code+h.slice(j)}
await mkdir('public',{recursive:true});await writeFile('public/index.html',h);
await mkdir('public/abre',{recursive:true});
for(const f of ['modelos.json','movimentos.json','mapa.webp','arte.json','sons.json','creditos.txt',...['pintor.webp','logo.webp','pintor.mp4','entra.mp4',...[1,2,3,4,5,6,7,8].map(n=>`f${n}.mp4`)].map(n=>'abre/'+n)])await writeFile('public/'+f,await pega(f));
// travas do navegador: só roda o código deste arquivo, só conversa com o servidor do jogo e os correios, e nenhum outro site mostra o jogo por dentro
{const cx=(await readFile(new URL('conexao.html',import.meta.url))).toString(),H=new Set;for(const t of [h,cx])for(const m of t.matchAll(/<script(?![^>]*\bsrc=)[^>]*>([\s\S]*?)<\/script>/g))H.add("'sha256-"+createHash('sha256').update(m[1]).digest('base64')+"'");
const C=["default-src 'self'","script-src 'self' "+[...H].join(' '),"style-src 'self' 'unsafe-inline'","img-src 'self' data: blob:","media-src 'self' data: blob:","font-src 'self' data:","connect-src 'self' data: blob: wss://degola.jogodegola.workers.dev wss://broker.hivemq.com:8884 wss://broker.emqx.io:8084 wss://mqtt.eclipseprojects.io wss://echo.websocket.org","worker-src 'self' blob:","object-src 'none'","base-uri 'none'","form-action 'self'","frame-ancestors 'none'"].join('; ');if(C.length>1800)throw Error('travas grandes demais');
await writeFile('public/_headers',`/*\n  Content-Security-Policy: ${C}\n  X-Frame-Options: DENY\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: no-referrer\n  Strict-Transport-Security: max-age=31536000\n  Permissions-Policy: camera=(), geolocation=(), payment=(), usb=(), microphone=(self)\n`)}
await writeFile('public/versao.json',JSON.stringify({v:VJ}));await writeFile('public/conexao.html',await readFile(new URL('conexao.html',import.meta.url)));
console.log('pronto',h.length);
