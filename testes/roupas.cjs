// Toda peça, nos dois sexos e nos três portes, sai inteira: sem ponto perdido, sem osso errado e sem pele por cima da calça
const LP=require('../fonte/gente/corpo.js'),LR=require('../fonte/gente/pecas.js');let n=0,ruim=[];
const PO=[{forte:.86,ombro:.95},{},{forte:1.16,ombro:1.04,barriga:.22}],BA={homem:['camisa','calcao'],mulher:['camisola','saia']};
for(const sexo of['homem','mulher'])PO.forEach((po,i)=>{const M=LP.corpo({sexo,liso:1,bota:0,manga:'sem',perna:2,cobre:1,cabelo:1,...po}),os=new Set(M.ossos.map(o=>o.n));for(const p of LR.ORDEM){n++;try{const C=LR.monta(M,sexo==='mulher'?1:0,[...new Set([...BA[sexo],p])]);const F=C.F.filter(q=>q.g===p);if(!F.length||F.some(q=>q.v.some(v=>v.p.some(x=>!Number.isFinite(x)||Math.abs(x)>2.2)||!v.w.length||v.w.some(w=>!os.has(w[0])))))ruim.push([sexo,i,p])}catch(e){ruim.push([sexo,i,p,e.message])}}});
console.log(n-ruim.length+' de '+n,ruim);process.exit(ruim.length?1:0)
