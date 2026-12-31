# Conversas, amizade e o passeio do padre com a freira. Uso: python3 testes/prosa.py [foto.jpg]
import sys,asyncio,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pt import *
R=[]
def ok(t,c,x=''):R.append((t,bool(c)));print('ok ' if c else 'RUIM',t,x if not c else '')
async def main():
    async with async_playwright() as p:
        b,pg,e=await abre(p);ev=lambda js:pg.evaluate("()=>{const g=__g,S=g.S,q=n=>{for(let i=0;i<n;i++)g.quadro(1/30)};"+js+"}")
        await ev("window.__para=true;g.comeca();S.gado.length=0;S.cli={k:'sol',h:9999};S.chuva=0;S.h=6.1;S.fome=S.sede=S.ene=90;S.eu.x=-14;S.eu.z=203;S.pr={}")
        r=await ev("S.h=6.35;let m=0,ju=0,an=0,ig=0,p=[g.PADRE.x,g.PADRE.z];for(let i=0;i<1150;i++){q(1);S.fome=S.sede=90;if(i<330)continue;m++;if(Math.hypot(g.PADRE.x-g.FREI.x,g.PADRE.z-g.FREI.z)<2.2)ju++;an+=Math.hypot(g.PADRE.x-p[0],g.PADRE.z-p[1]);p=[g.PADRE.x,g.PADRE.z];if(g.naIg(...p))ig++}return[ju/m,an,ig,S.h]")
        ok('de manhã o padre e a freira passeiam juntos',r[0]>.8 and r[1]>12 and r[2]==0,r)
        if len(sys.argv)>1:
            await ev("S.h=7;S.eu.x=g.PADRE.x+3;S.eu.z=g.PADRE.z+3.4;g.gzM.fill(255);g.CAM.yaw=Math.atan2(-3,-3.4);q(8);g.CAM.d=6;for(let i=0;i<8;i++){q(1);g.pinta(.03)}");await pg.screenshot(path=sys.argv[1])
        r=await ev("S.h=8.2;q(1000);return[g.PADRE.obj,g.naIg(g.PADRE.x,g.PADRE.z),g.FREI.obj]");ok('na hora do culto cada um volta ao seu lugar',r==['pulpito',True,'banco'],r)
        r=await ev("S.h=11.25;q(700);return[g.PADRE.obj,g.FREI.obj]");ok('na sopa ela serve e ele fica na igreja',r==['pulpito','sopa'],r)
        r=await ev("S.h=20.1;q(900);const j=[g.PADRE.obj,g.FREI.obj,Math.hypot(g.PADRE.x-g.FREI.x,g.PADRE.z-g.FREI.z),S.h];S.h=22.2;q(900);return[...j,g.PADRE.obj]");ok('depois do culto da noite também passeiam, e vão dormir',r[0]==r[1]=='par' and r[2]<3 and r[4]=='casa',r)
        r=await ev("""const P=g.PROSA['Padre Sabiá'],T=n=>{const c={d:0,p:0,n:0,l:0};for(let i=0;i<400;i++){S.pr={'Padre Sabiá':{n,d:S.dia,i:i,j:i,v:0}};const t=g.prosa('Padre Sabiá',()=>'comum');c[P.d.includes(t)?'d':P.p.includes(t)?'p':P.n.includes(t)?'n':'l']++}return c};return[T(0),T(3),T(8)]""")
        ok('o padre: com estranho nem sempre conversa e nunca dá dica',r[0]['d']==0 and r[0]['n']>150,r);ok('com amigo ele fala nas entrelinhas quase sempre',r[2]['d']>220 and r[2]['l']==0,r);ok('conhecido fica no meio',40<r[1]['d']<160,r)
        r=await ev("S.pr={};S.dia+=1;const D=[];for(let d=0;d<6;d++){for(let i=0;i<4;i++)g.prosa('Rosa',()=>'x');D.push(g.amizP('Rosa'));S.dia++}return D");ok('a amizade cresce um pouco por dia, não por toque',r==[0,1,1,1,2,2],r)
        r=await ev("const T=Object.values(g.PROSA).flatMap(o=>[...o.p,...o.d,...(o.n||[])]);return[T.length,T.filter(t=>/tranc|cadead|embarca|barco aberto|navio aberto/i.test(t)),Math.max(...T.map(t=>t.length))]");ok('nenhuma fala conta o que não pode',not r[1] and r[2]<105,r)
        r=await ev("S.h=15;S.pr={};const o=g.FIEL[0];S.eu.x=-12;S.eu.z=200;let n=0,t='';const a=document.querySelector('#aviso');for(let i=0;i<9000&&n<1;i++){S.h=15;S.fome=S.sede=S.ene=90;S.eu.x=o.x+2;S.eu.z=o.z+1;a.textContent='';q(1);if(/^(Rosa|Zeca|Dona|Tonho|Seu|Irmã|Padre|Capitã|Amaro|Beto)[^:]*:/.test(a.textContent)){n++;t=a.textContent}}return[n,t]");ok('de vez em quando alguém solta uma sozinho',r[0]==1,r);print(r)
        ok('créditos fora da tela',await ev("return !/game-icons|CC BY/.test(document.body.innerText)"));ok('sem erro',not e,e);await b.close();print(sum(c for _,c in R),'de',len(R),[t for t,c in R if not c])
asyncio.run(main())
