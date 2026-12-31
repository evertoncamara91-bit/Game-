# Computador: teclado e mouse de verdade. Uso: python3 testes/pc.py [foto.jpg]
import sys,asyncio
from pt import *
R=[]
def ok(t,c,x=''):R.append((t,bool(c)));print('ok ' if c else 'RUIM',t,x)
async def main():
    async with async_playwright() as p:
        b,pg,errs=await abre(p,False,1366,720);e=pg.evaluate;F=[]
        await e("()=>{const g=__g;g.ROT.on=0;g.comeca();g.kitT();g.S.cli={k:'sol',h:9999};g.S.chuva=0;[g.S.eu.x,g.S.eu.z]=[-2,212];window.__para=true;window.gira=(k=3)=>{for(let i=0;i<k;i++)g.quadro(1/30)};gira(6)}")
        t=lambda k:pg.keyboard.press(k)
        async def foto():
            await e(FOTO.replace("__g.R.render(__g.den?__g.casa:__g.scene,__g.cam)","__g.pinta(.03)"));await pg.screenshot(path='/tmp/pp.png');await e("document.getElementById('foto')?.remove()");F.append(Image.open('/tmp/pp.png').convert('RGB'))
        lock=lambda:e("!!document.pointerLockElement")
        await pg.mouse.click(600,300);await pg.wait_for_timeout(400);tr=await lock();ok('clique prende o mouse',tr)
        await foto()
        await t('KeyH');await pg.wait_for_timeout(200);ok('H abre as teclas e solta o mouse',await e("!__g.cxPC.hidden") and not await lock());await foto();await t('KeyH');await pg.wait_for_timeout(500);ok('fecha e prende de novo',await e("__g.cxPC.hidden") and await lock())
        y=await e("__g.CAM.yaw");await pg.mouse.move(700,300);await pg.mouse.move(760,300);ok('mouse gira a câmera',abs(await e("__g.CAM.yaw")-y)>.05)
        a=await e("[__g.S.eu.x,__g.S.eu.z]");await pg.keyboard.down('KeyW');await e("gira(20)");await pg.keyboard.up('KeyW');c=await e("[__g.S.eu.x,__g.S.eu.z]");ok('W anda',abs(a[0]-c[0])+abs(a[1]-c[1])>.5)
        await t('KeyB');await pg.wait_for_timeout(300);ok('B abre o alforje com o mouse solto',await e("!document.querySelector('#pn').hidden") and not await lock());await t('Escape');await pg.wait_for_timeout(500);ok('Esc fecha',await e("document.querySelector('#pn').hidden"))
        await pg.mouse.click(600,300);await pg.wait_for_timeout(1500);await pg.mouse.click(600,300);await pg.wait_for_timeout(300)
        await t('KeyG');await e("gira(25)");ok('G saca',await e("__g.MI.on"));n=await e("__g.S.arm.p[__g.S.arm.sel]");await pg.mouse.down();await e("gira(3)");await pg.mouse.up();ok('clique atira',await e("__g.S.arm.p[__g.S.arm.sel]")<n)
        await pg.keyboard.press('Tab');await e("gira(2)");ok('Tab abre a roda com o mouse solto',await e("document.body.classList.contains('roda')") and not await lock());await t('Escape');await e("gira(2)");ok('Esc fecha a roda',not await e("document.body.classList.contains('roda')"))
        await pg.wait_for_timeout(1500);await pg.mouse.click(600,300);await pg.wait_for_timeout(300);await pg.mouse.click(600,300,button='right');await e("gira(4)");ok('botão direito guarda',not await e("__g.MI.on"))
        await t('Space');await e("gira(2)");ok('espaço pula',await e("!!__g.PU"));await e("gira(40)")
        # no mar
        await e("()=>{const g=__g,S=g.S;S.fr.l=[Object.assign(g.novaNau('medio'),{st:'mar'})];S.fr.at=0;Object.assign(S.nav,{x:40,z:330,r:1});S.bordo={x:0,z:g.CLS.medio.lz+.7,r:0,l:1};g.vesteN('medio');gira(8);S.fr.l[0].a=60;S.fr.l[0].c=50;gira(4)}");n=await e("__g.S.fr.l[0].bp")
        await pg.mouse.click(600,300,button='right');await e("gira(2)");ok('botão direito não gasta bala de canhão',await e("__g.S.fr.l[0].bp")==n);await pg.mouse.click(600,300);await e("gira(3)");ok('clique atira o canhão',await e("__g.S.fr.l[0].bp")<n)
        m=await e("__g.S.fr.l[0].mu");await t('KeyR');ok('R troca a bala',await e("__g.S.fr.l[0].mu")!=m);g=await e("__g.S.fr.l[0].a");await t('Digit1');ok('1 tira água',await e("__g.S.fr.l[0].a")<g);await foto()
        await pg.keyboard.down('KeyW');await e("gira(60)");ok('W leva o navio',await e("__g.NAU.v")>1);await pg.keyboard.up('KeyW')
        await t('KeyJ');ok('J não abre mais a sala',await e("__g.cxJJ.hidden"));await e("__g.abreJJ()");await pg.wait_for_timeout(200);await foto();await pg.locator('#junto input').fill('hbvj');await pg.keyboard.type('mt');ok('digitar a sala não mexe no jogo',await e("__g.cxPC.hidden&&document.querySelector('#junto input').value==='hbvjmt'&&document.querySelector('#pn').hidden"))
        sem=await e("[...document.querySelectorAll('.hud button,button.hud')].filter(b=>b.offsetParent&&!b.hidden&&getComputedStyle(b).display!=='none'&&!b.querySelector('kbd')&&!['pilp','zum'].includes(b.id)).map(b=>b.id||b.getAttribute('aria-label')||b.textContent)");ok('todo botão à vista tem tecla',not sem,sem)
        r=await e("()=>{const S=__g.S;S.fome=S.sede=S.ene=100;for(let i=0;i<10;i++)__g.passa_(1);return [S.fome,S.sede,S.ene]}");ok('dez horas do jogo gastam pouco',r[0]>78 and r[1]>70 and r[2]>90,r)
        ok('sem erro',not errs,errs[:2])
        if len(sys.argv)>1:
            w,h=F[0].size;o=Image.new('RGB',(w*2,h*2));[o.paste(m,(i%2*w,i//2*h)) for i,m in enumerate(F[:4])];o.thumbnail((1800,1000));o.save(sys.argv[1],quality=86)
        print(sum(c for _,c in R),'de',len(R),[t for t,c in R if not c]);await b.close()
asyncio.run(main())
