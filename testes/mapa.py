# Mapa com a arte: a marca cai no lugar certo, as listas funcionam. Uso: python3 testes/mapa.py
import sys,asyncio,io,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pt import *
R=[]
def ok(t,c,x=''):R.append(bool(c));print('ok ' if c else 'RUIM',t,x)
async def main():
    async with async_playwright() as p:
        b,pg,e=await abre(p);ev=pg.evaluate;A=Image.open(os.path.dirname(os.path.abspath(__file__))+'/../mapa.webp').convert('RGB');w,h_=A.size
        await ev("()=>{const g=__g;window.__para=true;g.comeca();for(let i=0;i<3;i++)g.quadro(1/30)}")
        P=await ev("()=>{const o=[];for(let z=-190;z<=430;z+=10)for(let x=-190;x<=190;x+=10)o.push([x,z,...__g.naArte(x,z)]);return o}")
        ok('tudo dentro da arte',all(0<u<1 and 0<v<1 for _,_,u,v in P))
        D={(x,z):(u,v) for x,z,u,v in P};ok('nunca dobra: leste à direita, sul abaixo',all(D[x+10,z][0]>u for (x,z),(u,v) in D.items() if (x+10,z) in D) and all(D[x,z+10][1]>v for (x,z),(u,v) in D.items() if (x,z+10) in D))
        def cor(u,v):
            r=[A.getpixel((min(w-1,max(0,int(u*w)+i)),min(h_-1,max(0,int(v*h_)+j)))) for i in(-6,0,6) for j in(-6,0,6)];return max(max(c)-min(c) for c in r)
        n=[(x,z) for x,z,u,v in P if cor(u,v)<40];ok('tudo que existe cai em parte colorida',len(n)<len(P)*.02,n[:8])
        L=await ev("()=>__g.LUG().map(l=>[l.n,...__g.naArte(l.x,l.z)])");n=[a for a,u,v in L if cor(u,v)<40];ok('os lugares caem em parte colorida',not n,n)
        await ev("()=>{const g=__g;g.S.eu.x=2;g.S.eu.z=200;g.abre('mapa')}");await pg.wait_for_timeout(1200);T=lambda s:ev("s=>document.querySelector(s)?.textContent",s)
        ok('só a arte: nenhum texto ou botão além do fechar',await ev("()=>document.querySelectorAll('#pn button').length===1&&![...document.querySelectorAll('#pn *')].some(e=>e.offsetWidth&&e.children.length===0&&e.textContent.trim())"))
        u,v=await ev("()=>{const c=document.querySelector('#cmapa').getBoundingClientRect(),T=Math.min(c.width-20,(c.height-20)*1316/728),[u,v]=__g.naArte(__g.ILH.x,__g.ILH.z);return[c.left+(c.width-T)/2+u*T,c.top+(c.height-T*728/1316)/2+v*T*728/1316]}")
        await pg.touchscreen.tap(u,v);ok('tocar na arte não marca nada',await ev("()=>!__g.marc&&document.querySelector('#mn').hidden"))
        ok('a marca é vermelha no lugar certo',await ev("()=>{const c=document.querySelector('#cmapa'),D=c.width/c.clientWidth,T=Math.min(c.clientWidth-20,(c.clientHeight-20)*1316/728),[u,v]=__g.naArte(__g.S.eu.x,__g.S.eu.z),p=c.getContext('2d').getImageData(((c.clientWidth-T)/2+u*T)*D,((c.clientHeight-T*728/1316)/2+v*T*728/1316)*D,1,1).data;return p[0]>200&&p[1]<110}"))
        await pg.tap('#pn .x');ok('fecha',await ev("()=>document.querySelector('#pn').hidden||!document.querySelector('#cmapa')||!document.querySelector('#cmapa').offsetWidth"))
        ok('sem erros',not e,e);print(sum(R),'de',len(R));await b.close()
asyncio.run(main())
