// LEVA TUDO DE UM SERVIDOR PARA OUTRO (contas, jogos salvos e mundo), de qualquer empresa para qualquer empresa.
// DE=https://antigo PARA=https://novo CODIGO_COPIA=... node copia.mjs      os dois servidores precisam do mesmo CODIGO_COPIA; tirar dos dois no fim
import {PARTES} from './nucleo.mjs';
const {DE,PARA,CODIGO_COPIA:cod}=process.env;if(!DE||!PARA||!cod)throw Error('faltou DE, PARA ou CODIGO_COPIA');
const pede=async(u,o)=>{for(let i=0;;i++){let r;try{r=await(await fetch(u+'/api/copia',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({cod,...o})})).json()}catch(e){r={st:599,erro:String(e)}}if(r.st===200)return r;if(r.st<500||i>4)throw Error(u+': '+r.erro);await new Promise(k=>setTimeout(k,1000*(i+1)))}};
const G=['mundo',...Array(PARTES).keys()];let n=0,m=0;
if(!process.env.FORCA)for(const g of G)if((await pede(PARA,{g})).p.length)throw Error('o servidor novo não está vazio: parei sem mexer em nada');
for(const g of G){let de='';for(;;){const r=await pede(DE,{g,de}),p=r.p.filter(([k])=>g!=='mundo'||!k.startsWith('s:'));if(p.length)await pede(PARA,{g,p});n+=p.length;if(r.fim)break;de=r.p.at(-1)[0]}}
// confere item por item
for(const g of G){let de='';const V=new Map;for(;;){const r=await pede(PARA,{g,de});for(const [k,v] of r.p)V.set(k,JSON.stringify(v));if(r.fim)break;de=r.p.at(-1)[0]}for(de='';;){const r=await pede(DE,{g,de});for(const [k,v] of r.p)if(!(g==='mundo'&&k.startsWith('s:'))&&V.get(k)!==JSON.stringify(v))m++;if(r.fim)break;de=r.p.at(-1)[0]}}
console.log('copiados',n,'diferentes',m);if(m)process.exit(1);
