# Volumes do som e chuva nova. Uso: python3 testes/som.py
import sys,asyncio,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pt import *
R=[]
def ok(t,c,x=''):R.append((t,bool(c)));print('ok ' if c else 'RUIM',t,x if not c else '')
async def main():
    async with async_playwright() as p:
        b,pg,e=await abre(p);ev=lambda js:pg.evaluate("()=>{const g=__g,S=g.S,q=n=>{for(let i=0;i<n;i++)g.quadro(1/30)};"+js+"}")
        await ev("window.__para=true;g.comeca();S.gado.length=0;S.h=11;S.cli={k:'sol',h:9999};S.chuva=0;q(4)");await pg.wait_for_timeout(700)
        await pg.locator('#cab').click();await pg.locator('[data-f="aba:so"]').click();await pg.wait_for_timeout(200);bx=await pg.locator('[data-s=e]').bounding_box();await pg.mouse.click(bx['x']+bx['width']*.5,bx['y']+bx['height']/2);await pg.wait_for_timeout(500)
        r=await ev("return[g.SDV.e,JSON.parse(localStorage.mare_som).e,g.sdS('e').gain.value,g.sdG('e')]");ok('a barra muda o volume e fica guardado',r[0]==r[1]==.5 and abs(r[2]-r[3])<.02,r)
        r=await ev("g.poeSd('e',0);return[g.sdG('e'),g.sdG('m')>0]");ok('zero é silêncio, sem calar a música',r==[0,True],r)
        ok('nenhum som escapa dos volumes',await pg.evaluate("fetch('index.html').then(r=>r.text()).then(t=>(t.match(/AC\\.destination/g)||[]).length===1)"))
        await pg.locator('#cad [data-f=fecha]').click()
        r=await ev("g.poeC('chuva',9999);q(1500);const a=[g.CLV.mo,g.CLV.po];g.poeC('sol',9999);S.chuva=0;q(3900);return[...a,g.CLV.mo,g.CLV.po]");ok('poças crescem com a chuva e secam depois',r[0]>.6 and r[1]>.7 and r[2]==0 and r[3]==0,r)
        ok('sem erro',not e,e);await b.close();print(sum(c for _,c in R),'de',len(R))
asyncio.run(main())
