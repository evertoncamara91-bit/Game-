// Monta a versão para os amigos: baixa o jogo já testado, tira ferramentas de teste, encurta e embaralha o código
import {transform} from 'esbuild';import {mkdir,writeFile} from 'node:fs/promises';
const V=process.env.VERSAO||'94c0db71b74fdd69e6e725ba6b39996067381b40',B=`https://raw.githubusercontent.com/evertoncamara91-bit/Game-/${V}/`,DBG=!!process.env.DBG;
const pega=async f=>{const r=await fetch(B+f);if(!r.ok)throw Error(f+' '+r.status);return Buffer.from(await r.arrayBuffer())};
const troca=(s,a,b)=>{if(s.split(a).length!==2)throw Error('nao achei: '+a);return s.replace(a,()=>b)};
let h=(await pega('index.html')).toString();
if(!DBG)h=troca(h,"if(location.hash==='#debug')window.__g=","if(false)window.__g=");
h=troca(h,"${tl('martelo','Material de teste','','','data-t')}",'');h=troca(h,'const ROTON=true','const ROTON=false');h=h.replace(/<meta name="claude:search"[^>]*>\n?/,'');
h=troca(h,'<title>','<meta name="robots" content="noindex,nofollow"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="theme-color" content="#f5f0e3"><title>');
const O={minify:true,legalComments:'none',charset:'utf8'};
const a=h.indexOf('<script type="module">')+22,b=h.indexOf('</script>',a);
const js=(await transform(h.slice(a,b),{...O,loader:'js',format:'esm',target:'es2022'})).code.replaceAll('</script','<\\/script');
h=h.slice(0,a)+js+h.slice(b);
let o='',i=0;for(const m of h.matchAll(/<style>([\s\S]*?)<\/style>/g)){o+=h.slice(i,m.index)+'<style>'+(await transform(m[1],{...O,loader:'css'})).code+'</style>';i=m.index+m[0].length}h=o+h.slice(i);
await mkdir('public',{recursive:true});await writeFile('public/index.html',h);
for(const f of ['modelos.json','movimentos.json','mapa.webp','arte.json'])await writeFile('public/'+f,await pega(f));
console.log('pronto',h.length);
