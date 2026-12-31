# Saúde: coração sempre à vista, micróbio só doente, fome e sede tiram vida aos poucos e matam. Uso: python3 testes/saude.py [foto.png]
import sys,asyncio,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pt import *
JS=r"""async()=>{const g=__g,S=g.S,R=[],ok=(t,c,x='')=>R.push([t,!!c,String(x)]);window.__para=true;g.comeca();const esp=t=>new Promise(r=>setTimeout(r,t)),q=(n=3)=>{for(let i=0;i<n;i++)g.quadro(1/30)},bem=()=>{S.fome=S.sede=S.ene=90;S.vida=100;S.doe=0},ve=s=>{const e=document.querySelector(s);return e&&e.offsetWidth>0},D=s=>[...document.querySelectorAll('#st>div')].map(d=>d.getBoundingClientRect().left);
S.cli={k:'sol',h:9999};S.chuva=0;S.ini=S.dia+9;bem();q(5);
ok('coração à vista com a vida cheia',ve('#b_vida'));{const d=D();ok('ordem: vida, fome, sede, estamina',d[0]<d[1]&&d[1]<d[2]&&d[2]<d[3],d)}ok('sem doença não há micróbio',!ve('#mal'));
S.doe=6;q(20);ok('passando mal aparece o micróbio',ve('#mal')&&document.querySelector('#b_doe').style.getPropertyValue('--v')>48,S.doe+' '+document.querySelector('#b_doe').style.getPropertyValue('--v')+' '+ve('#mal'));const v0=S.vida;for(let i=0;i<8;i++){g.passa_(.25);q(8)}ok('doente perde vida de verdade',S.vida<v0-5,S.vida);S.doe=.05;g.passa_(.25);q(20);ok('melhorou, o micróbio some',!ve('#mal'));
bem();S.vida=50;g.MI.sd=9;q(30);ok('de barriga cheia a vida volta',S.vida>55,S.vida);
const gasta=(f,s)=>{bem();S.fome=f;S.sede=s;S.vida=100;for(let i=0;i<8;i++)g.passa_(.25);return 100-S.vida};const a=gasta(0,90),b=gasta(90,0),c=gasta(0,0),n=gasta(15,15);ok('só o zero tira vida',n===0,n);ok('sede mata mais rápido que fome, os dois somam',a>5&&b>a&&Math.abs(c-a-b)<.01,[a,b,c]);
bem();S.fome=0;S.vida=60;g.MI.sd=9;q(60);ok('com fome no zero a vida não volta',S.vida<=60,S.vida);
bem();S.sede=0;S.vida=5;for(let i=0;i<40;i++)g.passa_(.25,true);ok('dormindo não morre',S.vida===1,S.vida);
bem();S.sede=0;S.vida=.5;S.din=100;S.eu.x=-3;S.eu.z=100;const x=[S.eu.x,S.eu.z],h=[];g.passa_(.25);ok('chegou a zero',S.vida===0);q(2);await esp(900);q(3);ok('morre de sede e acorda em outra praia',Math.hypot(S.eu.x-x[0],S.eu.z-x[1])>40&&S.vida>=60&&S.sede>40,[S.eu.x,S.eu.z,S.vida,S.sede]);ok('perde $30 uma vez só',S.din===70,S.din);ok('conta do quê morreu',/sede/.test(document.querySelector('#aviso').textContent),document.querySelector('#aviso').textContent);
if(g.nauA()){bem();g.noCais(0);S.bordo={x:0,z:0,r:0,l:0};q(3);S.fome=0;S.vida=0;q(2);await esp(900);q(3);ok('morrer a bordo tira do navio',!S.bordo&&S.vida>=60,[!!S.bordo,S.vida])}
bem();S.vida=70;S.fome=45;S.sede=18;S.doe=7;q(3);return R}"""
async def main():
    async with async_playwright() as p:
        b,pg,er=await abre(p);r=await pg.evaluate(JS)
        for t,c,x in r:print('ok ' if c else 'RUIM',t,'' if c else x)
        if len(sys.argv)>1:await pg.evaluate("()=>{window.__para=false}");await pg.wait_for_timeout(3500);await pg.screenshot(path=sys.argv[1])
        print(sum(c for _,c,_ in r),'de',len(r),er);await b.close()
asyncio.run(main())
