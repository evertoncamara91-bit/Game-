# Caminho: o cavalo vem ao apito contornando tudo e só passa água pela ponte ou onde dá pé; gente desvia de casa, poço e uns dos outros; igual para dois jogadores.
# Uso: python3 testes/caminho.py   (http://localhost:8771)
import asyncio,os,sys,subprocess,time
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pt import *
D=os.path.dirname(os.path.abspath(__file__));R=[]
def ok(t,v,x=''):R.append(bool(v));print('ok  ' if v else 'RUIM',t,x)
BASE="""()=>{window.__para=true;const g=__g,S=g.S;g.comeca();S.cli={k:'sol',h:9999};S.chuva=0;S.h=9.5;S.band=S.dia+9;S.mont=false;if(g.ganhaCv)g.ganhaCv();S.cvo=S.cvo||1;for(let i=0;i<5;i++)g.quadro(.03);
 window.C={vem(px,pz,cx,cz,n=2400){S.eu.x=px;S.eu.z=pz;Object.assign(S.cav,{x:cx,z:cz,r:0});for(let i=0;i<3;i++)g.quadro(.03);S.eu.x=px;S.eu.z=pz;if(g.chama_)return{erro:1};g.assobio();const r={fundo:0,dentro:0,parado:0,salto:0,t:0,min:9};let p=[S.cav.x,S.cav.z],q=0;for(let i=0;i<n&&g.chama_;i++){S.vida=S.fome=S.sede=100;g.quadro(.033);const c=S.cav,m=Math.hypot(c.x-p[0],c.z-p[1]);if(m>1)r.salto++;if(m<.01)r.parado++;p=[c.x,c.z];r.t+=.033;if(g.aguaC(c.x,c.z)>1)r.fundo++;const f=g.folgaC(c.x,c.z);r.min=Math.min(r.min,f);if(f<.3)r.dentro++}r.d=+Math.hypot(S.cav.x-S.eu.x,S.cav.z-S.eu.z).toFixed(1);r.t=+r.t.toFixed(1);r.min=+r.min.toFixed(2);return r}}}"""
async def main():
    async with async_playwright() as p:
        b,pg,er=await abre(p);v=pg.evaluate;await v(BASE)
        r=await v("""()=>{const g=__g,o=[];let s=7;const R=()=>(s=(s*16807)%2147483647)/2147483647;for(let i=0;i<26;i++){let a,b,k=0;do{a=[-45+R()*75,176+R()*50];b=[a[0]+(R()-.5)*90,a[1]+(R()-.5)*90]}while(++k<400&&!(g.livreC(...a,.9)&&g.livreC(...b,1)&&Math.hypot(a[0]-b[0],a[1]-b[1])>18&&Math.hypot(a[0]-b[0],a[1]-b[1])<66));o.push({...C.vem(...a,...b),a,b})}return o}""")
        ok('cavalo chega ao apito pela cidade',all(q['d']<3.2 for q in r),[q for q in r if q['d']>=3.2][:3]);ok('sem passar por dentro de nada',sum(q['dentro'] for q in r)==0,[q for q in r if q['dentro']][:3]);ok('sem entrar em água funda',sum(q['fundo'] for q in r)==0,[q for q in r if q['fundo']][:3]);ok('demora pouco',max(q['t'] for q in r)<30,[max(q['t'] for q in r),sum(q['t'] for q in r)/len(r)])
        r=await v("()=>C.vem(72,12,118,14)");ok('do outro lado do rio, vem pela ponte',r['d']<3.2 and r['fundo']==0 and r['salto']==0,r)
        r=await v("()=>{const g=__g,z=60,x=g.rioX(z);return C.vem(x-24,z,x+24,z)}") if await v("()=>!!__g.rioX") else {'d':0,'fundo':0};ok('longe da ponte, também sem nadar',r['d']<3.2 and r['fundo']==0,r)
        r=await v("()=>C.vem(1.5,190,-60,40,4000)");ok('de muito longe aparece fora da vista e vem',r['d']<3.2 and r['salto']<=1,r)
        # moradores
        r=await v("""()=>{const g=__g,S=g.S,L=g.POVC(),r={par:{},dentro:{},parado:{},anda:0,troca:0,pior:0};S.eu.x=-6;S.eu.z=203.5;S.cav.x=-3;S.cav.z=170;S.h=9.6;const P=L.map(o=>({x:o.x,z:o.z,t:0,d:0}));for(let i=0;i<9000;i++){S.vida=S.fome=S.sede=100;if(S.h>19.5||S.h<8.4)S.h=9.6;S.eu.x=-6;S.eu.z=226;const h=S.h;g.quadro(.033);const V=L.filter(o=>o.g.visible&&!g.naIg(o.x,o.z,.9));
 L.forEach((o,k)=>{const p=P[k],m=Math.hypot(o.x-p.x,o.z-p.z);if(o.g.visible&&!g.naIg(o.x,o.z,.9)&&(o.R&&o.R.length||o===g.VELHO&&o.v>.3)){r.anda++;p.t+=.033;p.d+=m;if(p.t>8){if(p.d<.5)r.parado[o.nome]=(r.parado[o.nome]||0)+1;p.t=p.d=0}const f=g.folgaC(o.x,o.z);if(f<.05&&!o.ajud&&!o.freira){r.dentro[o.nome]=(r.dentro[o.nome]||0)+1}}else p.t=p.d=0;p.x=o.x;p.z=o.z});
 for(let a=0;a<V.length;a++)for(let b=a+1;b<V.length;b++){const d=Math.hypot(V[a].x-V[b].x,V[a].z-V[b].z);if(d<.42){const k=V[a].nome+'+'+V[b].nome;r.par[k]=(r.par[k]||0)+1}}}return r}""");ok('morador não fica empurrando parede',sum(r['parado'].values())==0,r['parado']);ok('morador não anda por dentro de casa, poço ou barraca',sum(r['dentro'].values())<=r['anda']*.002,r['dentro']);ok('ninguém passa por dentro de ninguém',sum(r['par'].values())<=60,r['par']);ok('eles andam bastante',r['anda']>9000,r['anda'])
        r=await v("""()=>{const g=__g,o={x:-9,z:192.5,g:{}},A=[17,205],r={dentro:0};let i=0;for(;i<2500&&Math.hypot(o.x-A[0],o.z-A[1])>.5;i++){g.quadro(.033);g.andaC(o,...A,1.6,.3,.033);if(g.dentroE(o.x,o.z,0)&&g.folgaC(o.x,o.z)<-.1)r.dentro++}r.t=i*.033;r.d=Math.hypot(o.x-A[0],o.z-A[1]);return r}""");ok('qualquer pessoa nova vai de um ponto a outro',r['d']<.6 and r['dentro']==0,r)
        r=await v("""()=>{const g=__g;let u=null;g.pedeC(2,214,-13,-104,1.2,1,(L,p,d)=>u={n:L.length,p,d});let i=0,m=0;while(!u&&i<900){const t=performance.now();g.filaC();m=Math.max(m,performance.now()-t);i++}return{...u,quadros:i,pior:m}}""");ok('charrete acha caminho do porto até a mina',r.get('n') and not r['p'],r)
        ok('sem erro',not er,er);await b.close()
        br=subprocess.Popen(['node',D+'/correio.mjs']);time.sleep(1.5)
        try:
            A=await abre(p);B=await abre(p);a,b=A[1],B[1]
            for q,n in((a,'Everton'),(b,'Zeca')):await q.evaluate("n=>{const g=__g;window.__para=true;g.comeca();g.S.per={...(g.S.per||{bb:5,cc:0x2b1c14}),nome:n};if(g.ganhaCv)g.ganhaCv();g.S.cvo=g.S.cvo||1;g.JJB.splice(0,9,'ws://localhost:8790');g.S.h=n==='Zeca'?16:10;g.S.dia=n==='Zeca'?3:7;g.S.cli={k:'sol',h:99};window.gira=(k=3)=>{for(let i=0;i<k;i++){g.S.vida=g.S.fome=g.S.sede=100;g.quadro(1/30);g.corpoTeste()}};Object.assign(g.S.eu,n==='Zeca'?{x:2,z:214}:{x:0,z:212});Object.assign(g.S.cav,{x:-30,z:170});gira(4);g.entraJJ('polvo99')}",n)
            async def segue(n,k=4,ps=125):
                for _ in range(n):
                    await asyncio.gather(*[q.evaluate(f"gira({k})") for q in(a,b)]);await a.wait_for_timeout(ps)
            await a.wait_for_timeout(2500);await segue(120)
            J="()=>__g.POVC().map(o=>[o.nome,o.x,o.z,o.g.visible,!!o.sent])";pior=[]
            for _ in range(5):
                await segue(24);x,y=await a.evaluate(J),await b.evaluate(J);pior.append(max([((i[1]-j[1])**2+(i[2]-j[2])**2)**.5 for i,j in zip(x,y) if i[3] and j[3]] or [0]))
            ok('os dois veem os moradores no mesmo lugar',max(pior)<4.5,[round(q,1) for q in pior])
            await b.evaluate("()=>{const S=__g.S;Object.assign(S.cav,{x:-30,z:176});__g.assobio()}");m=[]
            for _ in range(14):
                await segue(3);u=await b.evaluate("[__g.S.cav.x,__g.S.cav.z]");w=await a.evaluate("(()=>{const p=[...__g.JPS.values()][0];return p&&p.cv?[p.cv.g.visible,p.cv.g.position.x,p.cv.g.position.z]:null})()");m.append(None if not w or not w[0] else ((w[1]-u[0])**2+(w[2]-u[1])**2)**.5)
            await segue(20);u=await b.evaluate('[__g.S.cav.x,__g.S.cav.z]');w=await a.evaluate('(()=>{const p=[...__g.JPS.values()][0].cv.g.position;return[p.x,p.z]})()');m.append(((w[0]-u[0])**2+(w[1]-u[1])**2)**.5)
            ok('o amigo vê o seu cavalo vindo',all(q is not None for q in m[2:]) and max(m[2:])<6 and m[-1]<1.5,[None if q is None else round(q,1) for q in m]);ok('sem erro nos dois',not A[2] and not B[2],[A[2],B[2]])
        finally:br.kill()
    print(sum(R),'de',len(R))
if __name__=='__main__':asyncio.run(main())
