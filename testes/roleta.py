import sys;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from pt import *
PRE="g.comeca();for(const k of ['carabina','marreta','cutelo','sabre','espingarda','faca'])g.poeW(k);S.arm.moc=['faca'];S.arm.np=1;S.arm.d={revolver:62,carabina:88,marreta:22,cutelo:0,sabre:45,espingarda:100};S.arm.p.carabina=1;S.arm.q.cartucho=.4;S.inv.cartucho=9;S.arm.pq.espingarda=.4;S.eu.x=4;S.eu.z=196;g.CAM.yaw=.4;"
async def main():
    async with async_playwright() as p:
        b,pg,errs=await abre(p)
        async def ev(js): return await pg.evaluate("async()=>{const g=__g,S=g.S,M=g.MI,q=(n,d=.033)=>{for(let i=0;i<n;i++)g.quadro(d)};window.__para=true;"+js+"}")
        async def foto(n): await pg.evaluate(FOTO);await pg.screenshot(path=f'/tmp/w{n}.png')
        await ev(PRE+"q(20)")
        st="return [g.RO.on,M.on,S.arm.sel,S.arm.tem.join(),S.arm.moc.join(),S.arm.bau.join()]"
        await pg.tap('#arma');print('abre',await ev(st));await ev("q(3)");await pg.wait_for_timeout(400);await foto(0)
        c=await pg.evaluate("()=>[...document.querySelectorAll('#roda .fa')].map(f=>{const r=f.querySelector('image')?.getBoundingClientRect();return r&&[f.dataset.k,r.x+r.width/2,r.y+r.height/2]})");C={x[0]:x[1:] for x in c if x};print(C)
        await pg.touchscreen.tap(*C['cutelo']);print('quebrada nao pega',await ev(st))
        await pg.touchscreen.tap(*C['sabre']);print('sabre',await ev("q(20);"+st))
        await pg.tap('#troca');await pg.wait_for_timeout(200);print('troca abre',await ev(st))
        await pg.touchscreen.tap(*C['faca']);print('mochila->mao',await ev(st));await ev("q(40)")
        await pg.tap('#troca');await pg.wait_for_timeout(200);await pg.tap('#rima');await pg.wait_for_timeout(100);print('ima',await ev("return [S.ima,g.RO.on]"));await pg.tap('#rima');await pg.tap('#rima');await pg.tap('#rcen');print('guardou',await ev("q(5);"+st))
        await pg.tap('#arma');await pg.touchscreen.tap(30,200);print('fora fecha',await ev(st))
        # segurar, arrastar e soltar
        cd=await pg.context.new_cdp_session(pg);T=lambda t,ps:cd.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[{'x':x,'y':y,'id':0} for x,y in ps]})
        r=await pg.evaluate("()=>{const r=document.querySelector('#arma').getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]}")
        await T('touchStart',[r]);await pg.wait_for_timeout(80)
        for i in range(1,7): await T('touchMove',[[r[0]+(C['revolver'][0]-r[0])*i/6,r[1]+(C['revolver'][1]-r[1])*i/6]])
        await pg.wait_for_timeout(80);await foto(1);await T('touchEnd',[]);await pg.wait_for_timeout(80);print('arrasta',await ev("q(20);"+st))
        await pg.tap('#arma');print('coldre',await ev("q(5);"+st))
        await ev("S.eu.r=g.CAM.yaw=2.2;g.CAM.d=5;g.CAM.pit=.12;S.arm.d={};q(50)");await foto(2)
        await ev("S.arm.tem=['faca','espada','alfanje','precisao','machadob'];S.arm.sel='faca';S.eu.x=8;S.eu.z=196;q(3);g.CAM.yaw=S.eu.r+.6;q(40)");await foto(3)
        # reabrir com jogo antigo: 7 armas todas em tem
        await ev("S.arm={tem:['revolver','espingarda','carabina','precisao','sabre','faca','espada','cutelo','marreta','alfanje'],sel:'sabre',p:{revolver:6}};delete S.ima;g.salvar()")
        await pg.reload();await pg.wait_for_function("window.pronto===true",timeout=90000);print('jogo antigo',await ev("g.comeca();S.inv.bala=0;q(5);return [S.arm,S.ima]"))
        # 01/01/2027: uma longa só nas costas, nenhuma na mochila, nada se perde, bala que sobra volta
        r=await ev("const L=['espingarda','carabina','precisao','machadob','marreta'],a=S.arm,t=[...a.tem,...a.moc,...a.bau];return [a.tem.filter(k=>L.includes(k)).length,a.moc.filter(k=>L.includes(k)).length,t.length,new Set(t).size,a.p.revolver,S.inv.bala,[...document.querySelectorAll('body *')].some(e=>/uma arma longa nas costas/.test(e.textContent))]")
        assert r==[1,0,10,10,1,5,True],r
        r=await ev("const a=S.arm;a.tem=['revolver','carabina','sabre'];a.moc=[];a.bau=['precisao'];a.np=1;a.p={revolver:1,carabina:1};const o=[];g.retiraW_('precisao');o.push(a.tem.join(),a.bau.join());S.din=100;g.compraW_('+pis');g.compraW_('+pis');g.compraW_('+pis');o.push(a.np,S.din,g.nPis());q(2);o.push(g.PISX.filter(m=>m.visible).length);a.p.revolver=0;S.inv.bala=9;a.sel='revolver';g.CAM.yaw=2;if(!M.on)g.sacar();q(20);g.recarrega();q(260);o.push(a.p.revolver,S.inv.bala);M.fogo=true;q(2);M.fogo=false;q(25);M.fogo=true;q(2);M.fogo=false;q(3);o.push(a.p.revolver);return o");print('uma longa e mais pistolas',r)
        assert r==['revolver,precisao,sabre','carabina',3,10,2,1,2,7,0],r
        L=[Image.open(f'/tmp/w{i}.png').convert('RGB') for i in range(4)];w,h=L[0].size;o=Image.new('RGB',(w*2,h*2));[o.paste(m,(i%2*w,i//2*h)) for i,m in enumerate(L)];o.save('/tmp/r2.jpg',quality=88);print(errs);await b.close()
asyncio.run(main())
