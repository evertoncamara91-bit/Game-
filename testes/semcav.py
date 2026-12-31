# Cavalo só de quem comprou: sem apito, sem cavalo no mundo, botões se ajustam. Uso: python3 testes/semcav.py [foto]
import sys,asyncio,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pt import *
R=[]
def ok(t,c,x=''):R.append(bool(c));print('ok ' if c else 'RUIM',t,'' if c else x)
POS="()=>{const o={};for(const k of ['fazer','cav','alf','arma','pulo','bconstr']){const r=document.getElementById(k).getBoundingClientRect();if(r.width)o[k]=[r.left+r.width/2,r.top+r.height/2,r.width/2]}return o}"
def juntos(o):
    L=list(o.items());return [(a,b) for i,(a,p) in enumerate(L) for b,q in L[i+1:] if ((p[0]-q[0])**2+(p[1]-q[1])**2)**.5<p[2]+q[2]-1]
async def main():
    async with async_playwright() as p:
        A=await abre(p);a=A[1];e=lambda j:a.evaluate("()=>{const g=__g,S=g.S;"+j+"}")
        await e("S.cvo=0;window.__para=true;g.comeca();window.gira=k=>{for(let i=0;i<k;i++)g.quadro(1/30)};S.mont=false;S.bordo=null;Object.assign(S.eu,{x:0,z:20,r:0});Object.assign(S.cav,{x:2,z:20});gira(30)");await a.wait_for_timeout(500)
        o=await a.evaluate(POS);ok('sem cavalo não há apito','cav' not in o,o);ok('nenhum botão encosta no outro',not juntos(o),[juntos(o),o])
        ok('cavalo não aparece no mundo nem no mapa',await e("return !g.cv.visible&&!g.LUG().some(l=>l.n==='Seu cavalo')"))
        ok('teclas F e Q não fazem nada',await e("document.getElementById('cav').click();return !S.mont"));ok('sem carinho no cavalo que não existe',await e("return !g.acoes().some(a=>/cavalo/.test(a.t))"))
        if len(sys.argv)>1:await a.screenshot(path=sys.argv[1]+'0.png')
        await e("g.abre('alf');document.querySelector('#pn [data-cvo]').click();g.fecha();gira(30)");await a.wait_for_timeout(500)
        o=await a.evaluate(POS);ok('ganhou o cavalo: apito volta ao lugar','cav' in o and abs(o['cav'][0]-694)<2,o);ok('e os outros abrem espaço',not juntos(o),[juntos(o),o])
        if len(sys.argv)>1:await a.screenshot(path=sys.argv[1]+'1.png')
        ok('monta nele',await e("document.getElementById('cav').click();gira(3);return S.mont&&g.cv.visible"));await e("g.tiraCv();gira(5)");ok('tirar desce e some',await e("return !S.mont&&!g.cv.visible&&document.body.classList.contains('semcav')"))
        ok('no jóquei o cavalo é emprestado',await e("S.mont=true;gira(2);const x=g.cv.visible;S.mont=false;gira(2);return x&&!g.cv.visible"))
        ok('sem erro',not A[2],A[2]);print(sum(R),'de',len(R))
asyncio.run(main())
