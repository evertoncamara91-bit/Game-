# Criador de personagem: identidade, medidas do corpo e do rosto, câmera, desfazer, salvar, e o que os outros jogadores recebem. Uso: python3 testes/criador.py [pasta das fotos]
import sys,asyncio,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pt import *
R=[];F=sys.argv[1] if len(sys.argv)>1 else None
def ok(t,c,x=''):R.append(bool(c));print('ok ' if c else 'RUIM',t,'' if c else x,flush=True)
Q="for(let i=0;i<40;i++)__g.quadro(.05);"
async def main():
    async with async_playwright() as p:
        b,pg,er=await abre(p);v=lambda s,a=None:pg.evaluate(s,a)
        async def aba(k):await v("k=>{document.querySelector(`[data-ab=${k}]`).click();"+Q+"}",k)
        async def foto(n):
            if F:await v("()=>{window.__para=false}");await pg.wait_for_timeout(4500);await v("()=>{window.__para=true}");await pg.screenshot(path=f'{F}/cr{n}.png')
        await v("()=>{window.__para=true;__g.S.per=null;__g.abreCria(true);"+Q+"}")
        n=await v("[__g.CRI.p.nome,document.querySelector('[data-id=n]').value+' '+document.querySelector('[data-id=s]').value,document.getElementById('nome').value]");ok('nasce com nome e sobrenome',n[0]==n[1]==n[2] and ' ' in n[0],n);await foto(1)
        await pg.fill('[data-id=n]','Ana Maria');await pg.fill('[data-id=s]','Falcão');ok('nome e sobrenome mudam a placa',await v("document.getElementById('nome').value==='Ana Maria Falcão'&&__g.CRI.p.nome==='Ana Maria Falcão'"))
        await pg.fill('#nome','Zé <b>Lobo');ok('editar na placa muda os campos e limpa sinais',await v("[document.querySelector('[data-id=n]').value,document.querySelector('[data-id=s]').value,__g.CRI.p.nome].join('|')")=='Zé|bLobo|Zé bLobo')
        await pg.fill('#nome','Marina Lobo')
        await v("()=>{const p=__g.CRI.p;p.dia=31;p.mes=0;document.querySelector('[data-ps=\"mes:1\"]').click()}");ok('não existe 31 de fevereiro',await v("__g.CRI.p.mes===1&&__g.CRI.p.dia===29&&document.querySelector('[data-vx=dia]').textContent==='29'"))
        await v("()=>{for(let i=0;i<9;i++)document.querySelector('[data-ps=\"ori:1\"]').click();const i=document.querySelector('[data-x=ida]');i.value=80;i.dispatchEvent(new Event('input',{bubbles:true}))}");ok('idade e origem',await v("__g.CRI.p.ida===80&&__g.CRI.p.ori>=0&&__g.CRI.p.ori<7"))
        malha="()=>{"+Q+"const a=__g.EU.av.M.R;let s=0;for(let i=0;i<a.length;i++)s+=a[i]*(i%7+1);return s}"
        for sx,nm in ((1,'nela'),(0,'nele')):
            await aba('ident');await v("s=>{document.querySelectorAll('#pec .gp button')[s?1:0].click()}",sx);ok('troca de pessoa '+nm,await v("__g.CRI.p.sx")==sx)
            await aba('corpo');m0=await v(malha);ruim=[]
            for k in await v("__g.KCO"):
                await v("k=>{__g.CRI.p[k]=0}",k);z=await v("()=>{__g.vestir();return 1}");z=await v(malha)
                for q in (-10,10):
                    a=await v("([k,q])=>{const i=document.querySelector(`[data-x=${k}]`);i.value=q;i.dispatchEvent(new Event('input',{bubbles:true}));"+Q+"const a=__g.EU.av.M.R;let s=0;for(let j=0;j<a.length;j++){if(!Number.isFinite(a[j]))return null;s+=a[j]*(j%7+1)}return s}",[k,q])
                    if a is None or abs(a-z)<1e-4:ruim.append((k,q))
                await v("k=>{__g.CRI.p[k]=0}",k)
            ok('todas as medidas do corpo mudam a malha '+nm,not ruim,ruim)
            await v("()=>{document.querySelector('[data-ab=rosto]').click()}");ruim=[]
            for rg,ks in await v("__g.REGC.map(r=>[r[0],r[2].map(q=>q[0])])"):
                await v("r=>document.querySelector(`[data-rg=${r}]`).click()",rg)
                for k in ks:
                    await v("k=>{__g.CRI.p[k]=0;__g.vestir()}",k);z=await v(malha)
                    for q in (-10,10):
                        a=await v("([k,q])=>{const i=document.querySelector(`[data-x=${k}]`);i.value=q;i.dispatchEvent(new Event('input',{bubbles:true}));"+Q+"const a=__g.EU.av.M.R;let s=0;for(let j=0;j<a.length;j++){if(!Number.isFinite(a[j]))return null;s+=a[j]*(j%7+1)}return s}",[k,q])
                        if a is None or abs(a-z)<1e-4:ruim.append((k,q))
                    await v("k=>{__g.CRI.p[k]=0}",k)
            ok('todas as medidas do rosto mudam a malha '+nm,not ruim,ruim)
        ok('a memória não enche de malhas',await v("Object.keys(__g.CORPOS).length")<140,await v("Object.keys(__g.CORPOS).length"))
        await v("()=>document.querySelector('[data-rg=nariz]').click()");await v("()=>{for(let i=0;i<14;i++)document.querySelector('[data-ps=\"xnc:1\"]').click()}");ok('a seta anda de um em um e para no limite',await v("__g.CRI.p.xnc===10&&document.querySelector('[data-vx=xnc]').textContent==='+10'&&+document.querySelector('[data-x=xnc]').value===10"))
        await v("()=>{"+Q+"}");ok('no nariz a câmera mostra de perfil',await v("Math.abs(__g.CRI.r-.95)<.1"),await v("__g.CRI.r"));await foto(2)
        await pg.click('#desf');ok('desfazer volta um passo',await v("__g.CRI.p.xnc")==9);await v("()=>document.querySelector('[data-fz=zera]').click()");ok('voltar ao normal zera só a região',await v("__g.CRI.p.xnc===0"))
        r0=await v("__g.CRI.p.nome");await v("()=>document.querySelector('[data-fz=sorte]').click()");ok('sortear a região não muda o nome',await v("__g.CRI.p.nome")==r0)
        c0=await v("[__g.CRI.zo,__g.CRI.py,__g.CRI.r]");await v("()=>{const c=document.getElementById('c'),e=(t,id,x,y)=>c.dispatchEvent(new PointerEvent(t,{pointerId:id,clientX:x,clientY:y,bubbles:true}));e('pointerdown',1,150,150);e('pointermove',1,210,150);e('pointerup',1,210,150);e('pointerdown',1,150,150);e('pointermove',1,150,210);e('pointerup',1,150,210);e('pointerdown',1,150,200);e('pointerdown',2,200,200);e('pointermove',2,290,200);e('pointerup',1,0,0);e('pointerup',2,0,0)}");c1=await v("[__g.CRI.zo,__g.CRI.py,__g.CRI.r]");ok('arrastar gira e sobe, dois dedos aproximam',c1[0]<c0[0] and c1[1]>c0[1] and c1[2]!=c0[2],(c0,c1))
        await aba('cabelo');ok('barba e cor da barba ficam com o cabelo',await v("()=>{const h=[...document.querySelectorAll('#pec h3')].map(e=>e.textContent);return h.includes('Barba')}"))
        await aba('roupa');r=[]
        for i in range(8):r.append(await v("i=>{const g=__g;document.querySelectorAll('#pec .fila button')[i].click();const p=g.CRI.p,q=g.prontoC(i,p.sx);return Object.keys(q).every(k=>p[k]===q[k])}",i))
        ok('os oito conjuntos vestem',all(r),r)
        L=await v("['#cnome','#pronto','#pe','#dado','#desf','#olho','#abas'].map(q=>{const r=document.querySelector(q).getBoundingClientRect();return[r.left,r.top,r.right,r.bottom]})");ok('tudo cabe na tela',all(a[0]>=0 and a[1]>=0 and a[2]<=W and a[3]<=H+1 for a in L),L)
        await v("()=>{const p=__g.CRI.p;Object.assign(p,{xnc:7,xql:-4,xci:5,xom:3,cb:0x9a938a});__g.CRI.ini=false;document.querySelectorAll('#pec .fila button')[0].click()}");f=await v("()=>JSON.stringify(__g.fichaA(__g.CRI.p,{}))");al=await v("__g.CRI.p.al")
        await v("()=>{document.querySelector('[data-ab=ident]').click()}");await pg.fill('#nome','Marina de Souza Lobo');await pg.click('#pronto');await pg.wait_for_function("!document.body.classList.contains('cria')",timeout=20000);await pg.wait_for_timeout(300)
        ok('Pronto guarda nome, rosto e roupa',await v("__g.S.per.nome==='Marina de Souza Lobo'&&__g.S.per.xnc===7&&__g.S.per.ch===6&&__g.S.per.ida===80"))
        ok('os outros jogadores recebem a mesma pessoa',await v("f=>JSON.stringify(__g.fichaA(__g.FICHA(__g.fichaJ()),{}))===f",f) and await v("__g.fichaJ().al")==al)
        ok('valor absurdo vindo da rede não estica ninguém',await v("()=>{const a=JSON.stringify(__g.fichaA(__g.FICHA({xnc:9999}),{})),b=JSON.stringify(__g.fichaA(__g.FICHA({xnc:10}),{}));return a===b}"))
        ok('pessoa antiga, sem as medidas, continua igual',await v("()=>__g.fichaA(__g.FICHA({tp:1}),{})[0].rx===null"))
        await v("()=>{__g.abreCria();"+Q+"}");ok('abre de novo com a mesma pessoa',await v("__g.CRI.p.nome==='Marina de Souza Lobo'&&__g.CRI.p.xnc===7&&document.querySelector('[data-id=s]').value==='Lobo'"));await v("()=>__g.fechaCria()")
        ok('sem erro',not er,er);await b.close();print(sum(R),'de',len(R))
asyncio.run(main())
