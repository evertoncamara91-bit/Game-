# Bateria: quantos quadros o jogo desenha em cada situação. Uso: python3 testes/bateria.py [foto.jpg]
import sys,asyncio
from pt import *
JS=r"""async()=>{const g=__g,S=g.S,R=[],ok=(t,c,x='')=>R.push([t,!!c,String(x)]);window.__para=true;g.comeca();g.ROT.on=0;S.cli={k:'sol',h:9999};S.chuva=0;S.gado.length=0;[S.eu.x,S.eu.z]=[-2,205];
 // conta quadros simulando a tela do aparelho a hz vezes por segundo
 const conta=(hz,seg,f)=>{let u=-1e3,q=0,p=0,sm=0;const o=g.R.shadowMap;for(let i=0;i<hz*seg;i++){const n=T+=1000/hz;f&&f(i,n);if(g.pulaB(n,u))continue;const dt=Math.min(.05,(n-u)/1000);u=n;g.quadro(dt);q++;const pn=g.EC.p,sv=g.EC.s;if(DES){if(g.pintaB(n,dt))p++;}else p++}return[Math.round(q/seg),Math.round(p/seg)]};let T=performance.now(),DES=0;
 const B=document.getElementById('bat_');ok('celular começa em economia',g.EC.on&&B.textContent==='Bateria: economia',B.textContent);
 let y=0;const mexe=()=>{g.CAM.yaw+=.01};let r=conta(60,3,mexe);ok('jogando: 30 por segundo na tela de 60',r[0]>=29&&r[0]<=31,r);r=conta(120,3,mexe);ok('e também na tela de 120',r[0]>=28&&r[0]<=31,r);
 conta(60,9);r=conta(60,3);ok('parado: metade',r[0]>=14&&r[0]<=16,r);const n0=T+20;g.EC.m=n0;ok('tocou, volta na hora',g.ritmoB(n0)<34);
 S.bordo=null;g.S.arm.sel='punho';g.sacarJ();conta(60,5);r=conta(60,2);ok('de arma na mão não cai',r[0]>=29,r);g.sacarJ();for(let i=0;i<30;i++)g.quadro(1/30);
 g.abre('alf');g.EC.p=0;let p=0,q=0,u=T;const rp=g.R.render.bind(g.R);let nr=0;g.R.render=()=>{nr++};for(let i=0;i<120;i++){T+=1000/60;if(g.pulaB(T,u))continue;const d=(T-u)/1000;u=T;q++;g.quadro(d);if(g.pintaB(T,d))p++}ok('menu aberto: o menu vive e o mundo quase para',q>=58&&p>=7&&p<=10,q+' '+p);
 ok('bateria aparece no alforje',!!document.querySelector('#pn [data-bat]'));document.querySelector('#pn [data-bat]').click();ok('troca pelo alforje e fica guardado',!g.EC.on&&localStorage.getItem('mare_bat')==='liso'&&/mais liso/.test(document.querySelector('#pn [data-bat]').textContent));g.fecha();
 r=conta(60,2,mexe);ok('liso: 60 por segundo',r[0]>=59,r);r=conta(120,2,mexe);ok('liso não passa de 60 no celular',r[0]<=61,r);g.trocaB_();
 // sombra um quadro sim, outro não
 let s=0;g.R.render=()=>{if(g.R.shadowMap.needsUpdate)s++;g.R.shadowMap.needsUpdate=false};let k=0;for(let i=0;i<60;i++){T+=33.4;g.quadro(1/30);const a=s;g.pintaB(T,1/30)}g.R.render=rp;ok('sombra refeita na metade dos quadros',s>=28&&s<=33,s);ok('fora do laço a sombra é normal',g.R.shadowMap.autoUpdate);
 g.quadro(1/30);g.pintaB(T+=500,1/30);const x=g.R.getContext();ok('desenha sem erro',x.getError()===0);return R}"""
async def main():
    async with async_playwright() as p:
        b,pg,e=await abre(p);await pg.wait_for_timeout(800);await pg.screenshot(path='/tmp/ba.png');R=await pg.evaluate(JS)
        for t,c,x in R:print('ok ' if c else 'RUIM',t,x)
        # de verdade: o laço do jogo rodando sozinho, sem baixar a qualidade por engano
        await pg.evaluate("()=>{window.__para=false;window.__n=0;const o=__g.R.render.bind(__g.R);__g.R.render=()=>{window.__n++};__g.CAM.yaw=0;window.__v=setInterval(()=>__g.CAM.yaw+=.01,30)}");await pg.wait_for_timeout(9000)
        n=await pg.evaluate("[window.__n/9/2,__g.R.getPixelRatio(),__g.R.shadowMap.enabled]");c=n[0]<33 and n[1]==1.5 and n[2];print('ok ' if c else 'RUIM','o jogo rodando sozinho respeita o limite e não perde nitidez',n)
        print(sum(c for _,c,_ in R)+bool(c),'de',len(R)+1,e);await b.close()
        if len(sys.argv)>1:Image.open('/tmp/ba.png').convert('RGB').save(sys.argv[1])
asyncio.run(main())
