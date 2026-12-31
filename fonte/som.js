// ===================== SOM (31/12/2026, pedido do dono): três volumes, sons, música e vozes. Todo som do jogo sai por sdS() =====================
// sdP = por qual volume sai o próximo som ('e' sons, 'm' música, 'z' vozes). Guardado em mare_som, vale só neste aparelho.
const SDV={e:.8,m:.8,z:1},sdA={};let sdP='e';try{const o=JSON.parse(localStorage.getItem('mare_som')||'{}');for(const k in SDV)if(Number.isFinite(o[k]))SDV[k]=cl(o[k],0,1)}catch(e){}
const sdG=k=>SDV[k]*SDV[k]*(k==='z'?1:1.5625);
function sdS(k=sdP){if(sdA.ac!==AC){sdA.ac=AC;for(const q in SDV){const g=sdA[q]=AC.createGain();g.gain.value=sdG(q);g.connect(AC.destination)}}return sdA[k]}
function poeSd(k,v){SDV[k]=Math.round(cl(v,0,1)*20)/20;if(AC&&sdA.ac===AC)sdA[k].gain.setTargetAtTime(sdG(k),AC.currentTime,.03);try{localStorage.setItem('mare_som',JSON.stringify(SDV))}catch(e){}}
const emMus=f=>{sdP='m';try{f()}finally{sdP='e'}};
