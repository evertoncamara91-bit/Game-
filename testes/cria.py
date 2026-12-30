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
                ok('não há casaca de pirata para escolher',await J("!document.querySelector('#pec [data-i=\"0\"] [data-v=\"5\"]')&&document.querySelectorAll('#pec [data-i=\"0\"] button').length===5"))
                ok('sorteio nunca dá pirata',await J("[...Array(400)].every(()=>{const p=__g.sorteia();return p.tp<5&&p.ch<6})"))
                ok('quem tinha roupa de pirata abre como civil',await J("(()=>{const p=__g.civil({tp:5,ch:6});return p.tp===2&&p.ch===1})()"))
                ok('não há chapéu de três pontas nem conjunto pronto',await J("__g.CRI.L.every(q=>q.k!=='pr'&&(q.k!=='ch'||!q.v.includes(6)))"))
                for i in range(14): await J("__g.quadro(.03)")
                if len(sys.argv)>1: await pg.screenshot(path=f"{sys.argv[1]}_ch.png")
                await J("document.querySelector('[data-ab=corpo]').click()");await pg.wait_for_timeout(300);await J("(()=>{const p=__g.CRI.p;Object.assign(p,{sx:1,cab:8,bb:0,ch:0,tp:3});__g.vestir();document.querySelector('[data-ab=corpo]').click()})()")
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
