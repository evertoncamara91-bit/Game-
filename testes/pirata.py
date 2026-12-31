# Pirata: convite, regras, nome, roupa, bandeira na vela, cidade contra, guarda, oficina, prancha, perdão, voto e divisão, com dois jogadores. Uso: python3 testes/pirata.py [pasta das fotos]
import sys,asyncio,os,subprocess,time,re
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D)
from pt import *
PRE=re.search(r'PRE="""(.*?)"""',open(D+'/navios.py').read(),re.S)[1]
R=[];F=sys.argv[1] if len(sys.argv)>1 else None
FT=FOTO.replace("__g.R.render(__g.den?__g.casa:__g.scene,__g.cam)","__g.pinta(.03)")
def ok(t,c,x=''):R.append(bool(c));print('ok ' if c else 'RUIM',t,'' if c else x)
async def main():
    br=subprocess.Popen(['node',D+'/correio.mjs']);time.sleep(1.5)
    try:
        async with async_playwright() as p:
            A=await abre(p);B=await abre(p);a,b=A[1],B[1];await a.evaluate(PRE,'Everton');await b.evaluate(PRE,'Zeca')
            e=lambda pg,j,*x:pg.evaluate("async k=>{const g=__g,S=g.S,esp=t=>new Promise(r=>setTimeout(r,t)),tb=()=>document.getElementById('pn').innerText,cl=s=>{const b=document.querySelector(s);if(!b||b.disabled)return 0;b.click();return 1};"+j+"}",*x)
            async def foto(pg,n):
                if F:await pg.evaluate("()=>{for(let i=0;i<14;i++)__g.pinta(.5)}");await pg.evaluate(FT);await pg.screenshot(path=f'{F}/{n}.png');await pg.evaluate("document.getElementById('foto')?.remove()")
            r=await e(a,"S.fama=0;S.sujo=0;S.proc=null;S.fez.afundou=0;g.abre('somb');const x=!!document.querySelector('[data-ob=\"pr:conv\"]');S.fama=-1;g.fecha();g.abre('somb');const y=cl('[data-ob=\"pr:conv\"]');return[x,y,S.cvt]");ok('o vulto só convida quem tem má fama',r==[False,1,1],r)
            r=await e(a,"g.ILP='tab';g.abre('ilha');const y=cl('[data-ob=\"pr:reg\"]');return[y,document.querySelectorAll('.pirr p').length]");ok('a Beata mostra as regras',r==[1,6],r);await foto(a,'regras')
            r=await e(a,"document.querySelector('.pirn input').value='Mão de Breu';const c0=S.per.rc;cl('[data-ob=\"pr:ass\"]');return[!!S.pir,S.per.nome,S.pir.nc,S.per.rc!==c0&&S.per.rc>0,g.painel||null]");ok('assinou: nome de guerra e roupa',r[:4]==[True,'Mão de Breu','Everton',True],r)
            r=await e(a,"S.h=11;S.eu.x=6;S.eu.z=214;S.bordo=null;S.fr.at=-1;S.gup=0;S.proc=null;g.GUA.x=6;g.GUA.z=209;let c=0;for(let i=0;i<30*30&&!c;i++){S.eu.x=6;S.eu.z=214;g.quadro(1/30);if(S.proc)c=1}const m=S.proc&&S.proc.m;S.din=500;for(let i=0;i<30*20&&S.proc;i++){g.quadro(1/30);if(i%30===0)await esp(60)}await esp(900);return[c,m,!!S.proc,S.din]");ok('o guarda reconhece, corre e prende',r[0]==1 and not r[2] and r[3]<500,r)
            r=await e(a,"g.trocaRp();S.gup=0;S.proc=null;for(let i=0;i<120;i++){S.eu.x=g.GUA.x+2;S.eu.z=g.GUA.z;g.quadro(1/30)}return[!!S.proc,S.per.nome]");ok('de roupa comum passa despercebido',r==[False,'Everton'],r)
            r=await e(a,"g.trocaRp();const L=[{t:'Falar com o armeiro',f:()=>1,s:.5}];S.eu.z=200;g.piraC_(L);L[0].f();const x=document.getElementById('aviso').textContent;return[x,L[0].s]");ok('loja recusa pirata',r[1]==.1 and 'Pirata' in r[0],r)
            r=await e(a,"const A=usa('explora');S.sujo=4000;S.inv.madeira=99;S.inv.lona=20;S.inv.corda=9;g.ILM_('navio');g.ILP='ofi';g.abre('ilha');const x=cl('[data-ob=\"pr:trn\"]');await esp(900);q(20);return[x,A.k,g.C.k,A.c,S.sujo]");ok('oficina transforma a explora em Corvo',r[:4]==[1,'corvo','corvo',100] and r[4]==3100,r)
            r=await e(a,"const A=usa('combate');g.ILM_('navio');g.ILP='ofi';g.abre('ilha');cl('[data-ob=\"pr:trn\"]');await esp(900);q(20);g.abre('est');return[A.k,!document.querySelector('[data-fr=\"compra:corvo\"]')]");ok('e o de combate em Carrasco; estaleiro não vende',r==['carrasco',True],r)
            r=await e(a,"g.fecha();g.ILM_('navio');S.din=999;g.ILP='ban';g.abre('ilha');cl('[data-fr=\"bnd:f3\"]');cl('[data-fr=\"bnd:c5\"]');cl('[data-fr=\"bnd:d1\"]');if(!/sim/.test(tb()))cl('[data-fr=\"bnd:v\"]');return[/sim/.test(tb()),document.querySelectorAll('.bdd button').length]");await foto(a,'editor')
            r=await e(a,"const o=cl('[data-fr=\"bnd:ok\"]');g.fecha();usa('medio',-20,352,.9);g.nauA().bh=0;S.h=10;q(30);return[o,JSON.stringify(S.bnd),!!g.C.bdM&&g.C.bdM.visible,g.C.VELA.some(m=>m.bk)]");ok('bandeira própria no mastro e na vela',r[0]==1 and r[2] and r[3],r)
            if F:
                for n,k,h,o in(('vela','medio',0,(12,9,20)),('preta','medio',2,(5,17,12)),('corvo','corvo',0,(14,9,22))):
                    await e(a,f"usa('{k}',-20,352,.9);g.nauA().bh={h};q(30)");await a.evaluate("o=>olho(...o,0,8,0)",list(o));await a.evaluate(FT);await a.screenshot(path=f'{F}/{n}.png');await a.evaluate("document.getElementById('foto')?.remove()")
            r=await e(a,"const A=usa('medio');const L=[];for(const h of[0,2,3]){A.bh=h;L.push(g.limR_())}A.bh=0;S.pop=0;S.proc=null;g.noCais(S.fr.l.findIndex(n=>n.k==='corvo'));S.bordo={x:0,z:g.C.lz,r:0,l:0};q(90);const m=!!S.proc;S.proc=null;return[L.join(),m]");ok('bandeira muda a rendição; porto reconhece o navio preto',r==['10,28,0',True],r)
            # dois jogadores: Everton capitão, Zeca pirata a bordo
            for pg in(a,b):await pg.evaluate("()=>{window.__para=true;__g.entraJJ('pirata77')}")
            async def segue(n=8):
                for _ in range(n):
                    for pg in(a,b):await pg.evaluate("()=>{for(let i=0;i<6;i++)__g.quadro(1/30)}")
                    await a.wait_for_timeout(180)
            await b.evaluate("()=>{__g.S.cvt=1;__g.assinaP('Olho de Vidro')}");await segue(22);await a.evaluate("()=>{const p=[...__g.JPS.values()][0];__g.pedeAm(p)}");await segue(8);await b.evaluate("()=>__g.respAm(1)");await segue(14)
            await a.evaluate("()=>{const A=usa('medio',-20,352,.4);A.bh=2;A.p={rum:30}}");await b.evaluate("()=>{const S=__g.S;S.bordo=null;S.fr.at=-1;Object.assign(S.eu,{x:-20,z:345})}");await segue(28)
            r=await b.evaluate("()=>{const p=[...__g.JPS.values()][0],c=p.cs&&p.cs.medio;return[p.A.bh,JSON.stringify(p.A.bn),!!(c&&c.bdM&&c.bdM.visible),!!(c&&c.VELA.some(m=>m.bk)),p.pi,p.nome]}");ok('o amigo vê a bandeira preta, a vela pintada e o nome de guerra',r[0]==2 and r[2] and r[3] and r[4]==1 and r[5]=='Mão de Breu',r)
            await b.evaluate("()=>__g.sobeCJ([...__g.JPS.values()][0])");await segue(26)
            r=await e(a,"g.abre('barco');const v=cl('[data-fr=\"vot:0\"]');g.fecha();return v");await segue(8);z=await e(b,"const L=g.acoesBd([]).filter(x=>/^Votar/.test(x.t));L[0]&&L.find(x=>/não/.test(x.t)).f();return L.length");await segue(8);w=await a.evaluate("()=>document.getElementById('aviso').textContent");ok('votação: o tripulante vota e o resultado sai',r==1 and z==2 and '1 a 1' in w,[r,z,w])
            r=await e(a,"g.abre('barco');const v=cl('[data-fr=\"div:undefined\"]')||cl('[data-fr=\"div\"]');g.fecha();return[v,g.nauA().p.rum]");x0=await b.evaluate("()=>__g.S.inv.rum||0");await segue(8);z=await b.evaluate("()=>__g.S.inv.rum||0");ok('saque dividido: 2 partes do capitão, 1 do marujo',r==[1,20] and z>=10,[r,x0,z])
            r=await e(b,"S.bordo.l=0;S.bordo.x=0;S.bordo.z=g.C.lz+1.6;const x=g.acoesBd([]).find(x=>/sair do bando/.test(x.t));x&&x.f();return!!x");await segue(8);z=await e(a,"g.abre('barco');const b_=[...document.querySelectorAll('[data-fr^=\"pra:\"]')];b_[0]&&b_[0].click();return b_.length");await segue(10)
            w=await b.evaluate("()=>{const S=__g.S;return[!!S.pir,S.per.nome,S.expi&&S.expi.n,!!__g.CAJ,S.exn.join()]}");ok('prancha: morre pirata, acorda cidadão com o nome de antes',r and z==1 and w==[False,'Zeca','Olho de Vidro',False,'Olho de Vidro'],[r,z,w])
            await segue(26);r=await a.evaluate("()=>[...__g.JPS.values()][0].exn");ok('os piratas lembram do nome dele',r=='Olho de Vidro',r)
            r=await e(b,"S.h=11;S.eu.x=g.PADRE.x+1;S.eu.z=g.PADRE.z;q(6);const L=[{t:'Falar com o armeiro',f:()=>1,s:.5}];g.piraC_(L);const ref=L[0].s===.1;let x=null;for(let i=0;i<400&&!x;i++){S.eu.x=g.PADRE.x+1;S.eu.z=g.PADRE.z;q(3);x=g.acoes().find(x=>/pedir perdão/.test(x.t))}x&&x.f();return[ref,!!x,S.expi]");ok('padre Sabiá perdoa e a cidade volta a atender',r==[True,True,None],r)
            r=await e(b,"g.salvar();return JSON.parse(localStorage.mare_v1).exn.join()");ok('fica salvo',r=='Olho de Vidro',r)
            print(sum(R),'de',len(R),A[2]+B[2])
    finally:br.kill()
asyncio.run(main())
