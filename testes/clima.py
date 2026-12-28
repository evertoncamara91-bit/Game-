# Clima: estações, tempo, chuva, neblina e raio. Uso: python3 testes/clima.py
import sys,asyncio,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pt import *
JS=r"""async()=>{const g=__g,S=g.S,R=[],ok=(t,c,x='')=>R.push([t,!!c,String(x)]);window.__para=true;g.comeca();const q=(n=3)=>{for(let i=0;i<n;i++)g.quadro(1/30)};S.gado.length=0;q();
ok('começa na primavera',g.estacao(1)===0);ok('muda a cada 6 dias e dá a volta',[1,6,7,13,19,25].map(d=>g.estacao(d)).join()==='0,0,1,2,3,0');
const conta={};for(const [d,n] of [[2,'p'],[8,'v'],[14,'o'],[20,'i']]){S.dia=d;const c=conta[n]={};for(let i=0;i<1200;i++){S.cli={k:'sol',h:1};S.h=i%24;g.sorteiaC();c[S.cli.k]=(c[S.cli.k]||0)+1}}
ok('temporal só no verão',conta.v.temporal>100&&!conta.p.temporal&&!conta.o.temporal&&!conta.i.temporal,JSON.stringify(conta));ok('neblina no inverno, e nunca neve',conta.i.neblina>50&&!Object.values(conta).some(c=>c.neve));
S.dia=8;S.h=12;for(let i=0;i<200;i++){g.poeC('chuva',.5);g.sorteiaC();if(S.chuva>0)break}ok('depois da chuva sempre abre',!(S.chuva>0));
// em 24 dias de jogo, chove uma parte razoável do tempo
S.dia=1;S.h=0;S.cli=null;let ch=0,n=0;for(let i=0;i<24*24*4;i++){const f=S.fome;S.fome=S.sede=S.ene=90;g.passa(.25,true);n++;if(S.chuva>0)ch++}ok('chove entre 5% e 25% do tempo',ch/n>.05&&ch/n<.25,(ch/n*100).toFixed(1)+'%');
const cl=(k,h=6)=>{g.poeC(k,h);for(let i=0;i<260;i++)g.climaT(.05)};S.dia=2;S.h=12;cl('sol');q();const f0=g.scene.fog.far;ok('sol: sem chuva e sem nuvem',g.CLV.r===0&&g.CLV.n===0);
cl('garoa');const r1=g.CLV.r;cl('temporal');ok('temporal é mais forte que garoa',r1>.2&&g.CLV.r>r1*2,r1+' '+g.CLV.r);S.eu.x=-6;S.eu.z=150;S.vida=100;g.CLV.rt=0;q(3);ok('cai raio',g.CLV.bolt);for(let i=0;i<30;i++)g.quadro(1/30);ok('e o raio some logo',!g.CLV.bolt);
cl('neblina');ok('neblina encurta a vista',g.scene.fog.far<110,g.scene.fog.far+' de '+f0);cl('sol');ok('e a vista volta',Math.abs(g.scene.fog.far-f0)<3);
const cor=d=>{S.dia=d;for(let i=0;i<200;i++)g.climaT(.1);return g.MATV.color.getHex()};ok('a mata muda de cor em cada estação',new Set([2,8,14,20].map(cor)).size===4);
S.dia=2;g.poeC('chuva',.4);for(let i=0;i<10;i++){S.fome=S.sede=90;g.passa(.1)}ok('a chuva passa sozinha',!(S.chuva>0));
g.poeC('temporal',3);g.salvar();ok('fica salvo',JSON.parse(localStorage.mare_v1).cli.k==='temporal');delete S.cli;S.chuva=2;g.passa(.1);ok('jogo salvo antigo com chuva continua chovendo',S.cli&&S.cli.k==='chuva'&&S.chuva>1.5);
return R}"""
async def main():
    async with async_playwright() as p:
        b,pg,e=await abre(p);R=await pg.evaluate(JS)
        for t,c,x in R:print('ok ' if c else 'RUIM',t,x if not c or len(x)<90 else '')
        print(sum(c for _,c,_ in R),'de',len(R),e);await b.close()
asyncio.run(main())
