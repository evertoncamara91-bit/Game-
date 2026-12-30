import asyncio,os,sys
from playwright.async_api import async_playwright
N=[0,0]
def ok(t,v):
    N[0]+=1;N[1]+=bool(v);print(('ok  ' if v else 'RUIM'),t,'' if v else v)
AQ=os.path.dirname(os.path.abspath(__file__))
async def abre(b,w,h):
    c=await b.new_context(viewport={"width":w,"height":h},has_touch=True,is_mobile=True,device_scale_factor=1);pg=await c.new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]))
    async def r(route):
        u=route.request.url;i=u.find('three@');await route.fulfill(path=AQ+"/node_modules/three/"+u[i:].split('/',1)[1].split('?')[0],content_type='text/javascript')
    await c.route("https://cdn.jsdelivr.net/**",r);await pg.goto("http://localhost:8771/index.html#debug");await pg.wait_for_function("window.pronto&&window.__g",timeout=240000);await pg.evaluate("window.__para=true;__g.abreCria(true)");await pg.wait_for_timeout(500);return c,pg,er
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
        for nome,w,h in(('deitado',844,390),('em pé',390,844)):
            c,pg,er=await abre(b,w,h)
            J=pg.evaluate;await J("document.querySelector('[data-ab=roupa]').click()");await pg.wait_for_timeout(300)
            ok(nome+': a barra aparece',await J("!document.querySelector('.brl').hidden&&document.querySelector('.brl i').getBoundingClientRect().width>20"))
            R=lambda:J("(()=>{const r=document.querySelector('.brl i').getBoundingClientRect();return[r.left+r.width/2,r.top+r.height/2,r.width,r.height]})()")
            x,y,_,_=await R();cd=await c.new_cdp_session(pg);dx,dy=(0,60) if w>h else(-60,0)
            await cd.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y}]})
            for i in range(1,7): await cd.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x+dx*i/6,'y':y+dy*i/6}]})
            m=await J("document.querySelector('#pec').scrollTop");x2,y2,_,_=await R();ok(nome+': puxar rola a lista',m>40);ok(nome+': a barra anda junto com o dedo',abs((x2-x)-dx)<6 and abs((y2-y)-dy)<6)
            for i in range(1,12): await cd.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x+dx*(1+i),'y':y+dy*(1+i)}]})
            await cd.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
            ok(nome+': chega até o fim',await J("(()=>{const e=document.querySelector('#pec');return e.scrollTop>e.scrollHeight-e.clientHeight-3})()"))
            await pg.touchscreen.tap(*(await J("(()=>{const r=document.querySelector('.brl').getBoundingClientRect();return innerWidth>innerHeight?[r.left+20,r.top+6]:[r.right-6,r.top+20]})()")));await pg.wait_for_timeout(150)
            ok(nome+': tocar no alto do trilho volta para cima',await J("document.querySelector('#pec').scrollTop<4"))
            for i in range(14): await J("__g.quadro(.03)")
            if len(sys.argv)>1: await pg.screenshot(path=f"{sys.argv[1]}_{w}.png")
            if w>h:
                ok('sorteio sempre sai com roupa nova, do sexo certo',await J("[...Array(300)].every(()=>{const p=__g.sorteiaC_(),L=__g.roupaA(p,{});return p.ra>0&&p.rd>0&&L.every(q=>__g.CATR[q[0]][1].includes(p.sx?'m':'h'))&&(p.ch===(p.re?7:0))})"))
                ok('quem tinha roupa antiga abre com a nova',await J("(()=>{const p=__g.civil(__g.FICHA({tp:5,ch:6,pe:0x87532f,cc:0x7a1f1a}));return p.ra>0&&p.rc>0&&p.ch===7&&[0xf0c8a4,0xdba67c,0xbf8860,0x94644a,0x6b4838,0x4e372d].includes(p.pe)})()"))
                ok('não existe escolher cor livre',await J("!document.querySelector('#cria input[type=color]')"))
                ok('Conjuntos vem primeiro e fechado',await J("document.querySelector('#pec').firstElementChild.dataset.gv==='conj'&&!document.querySelector('.gd')"))
                await J("document.querySelector('[data-ga=conj]').click()");ok('o menu desce com os conjuntos',await J("document.querySelectorAll('[data-gv=conj] .gd button').length>=8"))
                ok('todo conjunto veste inteiro',await J("(()=>{const g=__g;return g.CONJR.every((c,i)=>{const p=g.poeConj({...g.CRI.p,sx:c[1]==='m'?1:0},i);return g.roupaA(p,{}).map(q=>q[0]).sort().join()===Object.keys(c[5]).sort().join()})})()"))
                for k in ('ra','rd','rf','re'):
                    ok('compartimento '+k+' abre, troca a peça e a cor',await J("k=>{const g=__g,q=s=>document.querySelector(s);q(`[data-ga=${k}]`).click();const b=[...document.querySelectorAll('.gv.ab .gr button')].filter(b=>!b.dataset.es.endsWith(':0')&&b.getAttribute('aria-pressed')==='false')[0];b.click();const a=g.CRI.p[k],c=[...document.querySelectorAll('.gv.ab .ti button')].find(b=>b.getAttribute('aria-pressed')==='false');if(c)c.click();return a>0&&(!c||g.CRI.p[k]!==a)&&document.querySelectorAll('.gv.ab').length===1&&g.EU.av.M.MX!==undefined}",k))
                ok('sem chapéu tira o chapéu',await J("(()=>{const g=__g;document.querySelector('.gv.ab .gr button').click();return g.CRI.p.re===0&&g.CRI.p.ch===0})()"))
                ok('trocar de homem para mulher e voltar mantém tudo vestido',await J("(()=>{const g=__g,p=g.CRI.p;for(let i=0;i<18;i++){g.poeConj(p,i);p.sx=g.CONJR[i][1]==='m'?1:0;for(let n=0;n<2;n++){g.roupaPara(p,1-p.sx);const L=g.roupaA(p,{});if(!p.ra||!p.rd||L.some(q=>!g.CATR[q[0]][1].includes(p.sx?'m':'h')))return false}}p.sx=0;g.poeConj(p,1);g.vestir();return true})()"))
                for i in range(14): await J("__g.quadro(.03)")
                if len(sys.argv)>1: await pg.screenshot(path=f"{sys.argv[1]}_ch.png")
                await J("document.querySelector('[data-ab=corpo]').click()");await pg.wait_for_timeout(300);await J("(()=>{const p=__g.CRI.p,g_=__g.roupaPara(p,1);Object.assign(p,{cab:8,bb:0});__g.vestir();document.querySelector('[data-ab=corpo]').click()})()")
                # peito cresce só para a frente; barriga não empurra as costas
                D="((a,b,sx)=>{const L=[a,b].map(o=>{const[q]=__g.fichaA(__g.FICHA({sx,cab:8,...o}),{});return LP.corpo(q)}),z=L.map(M=>{let c=0,f=0;M.X.forEach((p,i)=>{const n=M.ossos[M.W[i][0]].n;if(/^chest/.test(n)){c=Math.min(c,p[2]);f=Math.max(f,p[2])}});return[c,f]});return[Math.abs(z[0][0]-z[1][0]),z[1][1]-z[0][1]]})"
                for sx in(0,1):
                    q=await J(D+"({},{xpe:10},%d)"%sx);ok(f'peito maior não mexe nas costas {sx}',q[0]<.0005 and q[1]>.012);q=await J(D+"({},{xci:10},%d)"%sx);ok(f'cintura maior não mexe nas costas {sx}',q[0]<.0005);q=await J(D+"({po:1},{po:2},%d)"%sx);ok(f'porte forte não mexe nas costas {sx}',q[0]<.002);print(q)
                for i in range(10): await J("__g.quadro(.03)")
                if len(sys.argv)>1: await pg.screenshot(path=f"{sys.argv[1]}_m.png")
            ok(nome+': sem erro',not er);print(er[:2]) if er else 0;await c.close()
        await b.close()
    print(f'{N[1]}/{N[0]}')
asyncio.run(main())
