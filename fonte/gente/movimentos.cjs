// movimentos_fonte.json (giros de cada osso, Quaternius / Mesh2Motion, domínio público) -> movimentos.json do jogo.
// Aqui a altura do quadril é medida no corpo low poly e alisada: é o que tirou o tranco do andar.
const fs=require('fs'),zlib=require('zlib'),A=__dirname+'/';globalThis.LP=require('./corpo.js');const MV=require('./mov.js'),L=JSON.parse(fs.readFileSync(A+'movimentos_fonte.json'));
const nb=29*4+3,H=LP.corpo({sexo:'homem'}),F=LP.corpo({sexo:'mulher'}),FIXO=new Set(['walk','run','walk-female','walk-stealth','crouch-walk','strafe-left','strafe-right','walk-backwards','walk-injured','drunk-walk','walk-carry','push','idle-a']);
const orig=L.map(c=>({...c}));MV.abre(L);const C=[],TD=[];let bruto=0;
for(let n=0;n<L.length;n++){const c=L[n],v=c.v,T=c.q;
 if(!c.s){const m=[];for(let f=0;f<T;f++){let y=0;for(const M of[H,F]){const R=MV.pose(c,Math.min(c.d*f/(T-1),c.d-1e-5),M),Y=LP.posa(M,R,false).Y;let a=1e9;for(const p of Y)if(p[1]<a)a=p[1];y+=a/M.ossos[0].a[1]/2}m.push(-y)}
  let o;if(FIXO.has(c.id)){const s=[...m].sort((a,b)=>b-a);o=m.map(()=>s[c.id==='run'?1:Math.floor(T*.3)])}else{const dt=c.d/(T-1),sg=.13/dt;o=m.map((_,i)=>{let a=0,w=0;for(let j=-Math.ceil(sg*3);j<=Math.ceil(sg*3);j++){let k=i+j;if(c.c)k=((k%(T-1))+T-1)%(T-1);else k=Math.max(0,Math.min(T-1,k));const g=Math.exp(-j*j/2/sg/sg);a+=m[k]*g;w+=g}return a/w})}
  for(let f=0;f<T;f++)v[f*nb+nb-2]=Math.round(v[f*nb+nb-2]+o[f]*1e4)}
 const q=new Int16Array(v.length);for(let i=0;i<v.length;i++)q[i]=i%nb<116?Math.round(v[i]/12)*12:v[i];
 const N=q.length,U=Buffer.alloc(N*2);for(let k=0;k<nb;k++){let a=0;for(let f=0;f<T;f++){const x=q[f*nb+k],d=((x-a)<<16>>16)&65535;a=x;U[k*T+f]=d&255;U[k*T+f+N]=d>>8}}
 bruto+=U.length;const o={...orig[n]};delete o.b;TD.push(U);C.push(o)}
fs.writeFileSync(A+'../../movimentos.json','{"z":1,"C":[\n'+C.map(o=>JSON.stringify(o)).join(',\n')+'\n],"b":"'+zlib.deflateRawSync(Buffer.concat(TD),{level:9}).toString('base64')+'"}');
fs.writeFileSync((process.argv[2]||'/tmp/lisos.json'),'[\n'+L.map((c,n)=>{const o={...orig[n]};o.b=Buffer.from(c.v.buffer,c.v.byteOffset,c.v.byteLength).toString('base64');return JSON.stringify(o)}).join(',\n')+'\n]');
console.log(C.length,'movimentos',bruto/1024|0,'KB ->',fs.statSync(A+'../../movimentos.json').size/1024|0,'KB');
