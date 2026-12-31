# Nenhum menu pode abrir espremido: o miolo mostra tudo ou usa pelo menos metade da tela. Uso: python3 testes/menus.py [pasta das fotos]
import sys,asyncio,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pt import *
F=sys.argv[1] if len(sys.argv)>1 else None
C=[('alforje',"g.abre('alf')"),('criar',"g.abre('alf');document.querySelector('#pn [data-aba=\"1\"]').click()"),('armazem',"g.abre('arm')"),('carpintaria',"g.abre('banca')"),('forja',"g.abre('forja')"),('armeiro',"g.abre('armeiro')"),('pesca',"g.abre('merc')"),('estaleiro',"g.abre('est')"),('loja',"g.abreLj(Object.keys(g.LJ)[0])"),('fogueira',"g.abreFg('rancho')"),('navio',"g.abre('barco')"),('carga',"document.querySelectorAll('#pn header button')[1].click()")]
async def main():
    async with async_playwright() as p:
        b,pg,er=await abre(p);n=0
        await pg.evaluate("()=>{window.__para=true;const g=__g,S=g.S;g.comeca();g.kitT();for(let i=0;i<10;i++)g.quadro(.03)}")
        for k,js in C:
            r=await pg.evaluate("()=>{const g=__g;"+js+";const c=document.querySelector('#pn .cp');return[c.scrollHeight,c.clientHeight]}");ok=r[1]>=min(r[0],H*.5)-1;n+=ok;print('ok ' if ok else 'RUIM',k,r,flush=True)
            if F:await pg.wait_for_timeout(900);await pg.screenshot(path=f'{F}/{k}.png')
        print(n,'de',len(C),er);await b.close()
asyncio.run(main())
