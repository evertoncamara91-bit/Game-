# Menu de 3 tracinhos, som e lugar dos botões (cada um guarda o seu). Uso: python3 testes/botoes.py [pasta das fotos]
import sys,asyncio,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pt import *
R=[];F=sys.argv[1] if len(sys.argv)>1 else None
def ok(t,c,x=''):R.append(bool(c));print('ok ' if c else 'RUIM',t,'' if c else x)
async def main():
    async with async_playwright() as p:
        A=await abre(p);a=A[1];e=lambda j:a.evaluate("()=>{const g=__g,S=g.S;"+j+"}")
        foto=lambda n:a.screenshot(path=f'{F}/{n}.png') if F else asyncio.sleep(0)
        cx=lambda s:a.evaluate("s=>{const r=document.querySelector(s).getBoundingClientRect();return[r.left+r.width/2,r.top+r.height/2,r.width]}",s)
        async def toca(s):
            x,y,_=await cx(s);await a.touchscreen.tap(x,y);await a.wait_for_timeout(200)
        async def leva(s,dx,dy):
            x,y,_=await cx(s);await a.mouse.move(x,y);await a.mouse.down();await a.mouse.move(x+dx/2,y+dy/2);await a.mouse.move(x+dx,y+dy);await a.mouse.up();await a.wait_for_timeout(100)
        await e("S.cvo=0;window.__para=true;g.comeca();window.gira=k=>{for(let i=0;i<k;i++)g.quadro(1/30)};S.mont=false;S.bordo=null;S.inv.mapa=1;Object.assign(S.eu,{x:0,z:20,r:0});g.bVz.hidden=false;gira(30)");await a.wait_for_timeout(900)
        await e("g.bVz.hidden=false");m=await cx('#bmen');v=await cx('#voz');c=await cx('#cab');k=await cx('#bmapa');ok('menu embaixo do mapa e microfone à esquerda, do mesmo tamanho',abs(m[0]-k[0])<2 and m[1]-m[2]/2>=k[1]+k[2]/2+4 and abs(m[1]-v[1])<2 and v[0]+v[2]/2+8<=m[0]-m[2]/2 and abs(m[2]-v[2])<1 and m[2]==c[2],[m,v,c,k]);await foto('tela')
        await toca('#bmen');ok('abre em Som, só com as abas de ajustes',await e("return [...document.querySelectorAll('#cad nav button')].map(b=>b.textContent).join()==='Som,Botões'&&document.querySelectorAll('.kbr').length===3"));await foto('som')
        x,y,w=await cx('.kbr');await a.touchscreen.tap(x-w/2+w*.3,y);await a.wait_for_timeout(200);ok('barra muda o volume e guarda',await e("return Math.abs(g.SDV.e-.3)<.06&&/mare_som/.test(Object.keys(localStorage).join())"),await e("return g.SDV.e"))
        await toca('#cad [data-f="aba:bo"]');await foto('botoes');await toca('[data-f="edita"]');ok('abre o editor a pé',await e("return !!g.EDT&&g.EDT.g==='pe'"));ok('o menu é fixo, não dá para arrastar',await e("return !document.querySelector('.eb[data-k=bmen]')&&!!document.querySelector('.eb[data-k=voz]')"));await foto('editor')
        for g in('arma','navio'):
            await toca(f'[data-e="g:{g}"]');await foto('ed_'+g);r=await e("return [...document.querySelectorAll('.eb')].filter(b=>b.dataset.k!=='x').map(b=>{const r=b.getBoundingClientRect();return[b.dataset.k,r.left|0,r.top|0,r.width|0]})");ok('mostra os botões: '+g,('tiro' if g=='arma' else 'barco')in[q[0] for q in r]and all(q[1]>=-1 and q[2]>=-1 and q[1]+q[3]<=846 for q in r),r)
        await toca('[data-e="g:pe"]');antes=await cx('[data-k="alf"]');await leva('[data-k="alf"]',-300,-60);await toca('[data-e="s:1"]');await toca('[data-e="s:1"]');await leva('[data-k="joy"]',60,-20);dep=await cx('[data-k="alf"]')
        await leva('[data-k="pulo"]',900,900);r=await cx('[data-k="pulo"]');ok('botão não sai da tela',r[0]+r[2]/2<=841 and r[1]+r[2]/2<=387,r)
        await toca('[data-e="ok"]');await a.wait_for_timeout(400);n=await cx('#alf');ok('mochila foi para onde foi arrastada e cresceu',abs(n[0]-dep[0])<2 and abs(n[1]-dep[1])<2 and n[2]>antes[2]*1.15,[antes,dep,n]);await foto('pronto')
        await toca('#alf');ok('e abre a mochila no lugar novo',await e("const x=g.painel==='alf'||!document.getElementById('pn').hidden;g.fecha();return x"))
        j=await cx('#joy');await a.mouse.move(j[0],j[1]);await a.mouse.down();await a.mouse.move(j[0]+42,j[1]);r=await e("return [g.J.x,g.J.y]");await a.mouse.up();ok('controle funciona no lugar novo',abs(r[0]-1)<.06 and abs(r[1])<.06,r)
        ok('com arma na mão nada mudou de lugar',await e("return !Object.keys(g.BTO.arma).length&&Object.keys(g.BTO.pe).sort().join()==='alf,pulo'"),await e("return JSON.stringify(g.BTO)"))
        await toca('#bmen');await toca('#cad [data-f="aba:bo"]');await toca('[data-f="edita"]');await leva('[data-k="bconstr"]',-200,0);await toca('[data-e="x"]');ok('cancelar não muda nada',await e("return !g.BTO.pe.bconstr&&!g.EDT"))
        await a.reload();await a.wait_for_function("window.pronto===true",timeout=90000);ok('fica guardado ao reabrir',await e("return !!g.BTO.pe.alf&&g.BTO.pe.alf[2]===1.2"))
        await e("window.__para=true;g.comeca();for(let i=0;i<30;i++)g.quadro(1/30)");await a.wait_for_timeout(700);await toca('#bmen');await toca('#cad [data-f="aba:bo"]');await toca('[data-f="btconf"]');await toca('[data-f="btzera"]');await a.wait_for_timeout(500);ok('voltar ao padrão',await e("return !Object.keys(g.BTO.pe).length&&!Object.keys(g.BTO.t).length"));n=await e("document.querySelector('#cad [data-f=fecha]').click();return 1")
        # celular em pé: o palco gira, o arrastar também
        await a.set_viewport_size({'width':390,'height':844});await a.wait_for_timeout(500);await toca('#bmen');await toca('#cad [data-f="aba:bo"]');await toca('[data-f="edita"]');q=await cx('[data-k="alf"]');await leva('[data-k="alf"]',50,-120);d=await cx('[data-k="alf"]');await toca('[data-e="ok"]');await a.wait_for_timeout(500);n=await cx('#alf');ok('com a tela girada também',abs(d[0]-q[0]-50)<2 and abs(d[1]-q[1]+120)<2 and abs(n[0]-d[0])<2 and abs(n[1]-d[1])<2,[q,d,n])
        ok('sem erro',not A[2],A[2]);print(sum(R),'de',len(R))
asyncio.run(main())
