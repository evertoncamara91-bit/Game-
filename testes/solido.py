# Gente sólida: ninguém entra em ninguém, arma longa fora do corpo em qualquer porte, cabelo e saia que balançam, cabelos crespos.
import asyncio,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from playwright.async_api import async_playwright
AQ=os.path.dirname(os.path.abspath(__file__));R=[]
def ok(t,v,x=''):R.append(bool(v));print('ok  ' if v else 'RUIM',t,x if not v or x else '')
DEN="""([k,p])=>{const g=__g,S=g.S,M=g.MI;S.mont=false;S.per=g.poeConj(g.FICHA({...S.per,...p}),p.k);g.vesteEU();if(M.on)g.guarda();S.arm.tem=['revolver',k];S.arm.sel=k;S.arm.p[k]=1;g.sacar();g.CAM.yaw=Math.PI;const r=[];for(const pit of [0,-.35,.4]){M.p=pit;for(let i=0;i<25;i++)g.quadro(.03);
 const W=g.AW[k],a=g.EU.av,L=g.comPose(()=>{g.scene.updateMatrixWorld(true);const iv=g.EU.g.matrixWorld.clone().invert(),V=g.EU.g.position.constructor,o=[];for(let z=-.12;z<g.ARMA[k].cano;z+=.04)o.push(W.localToWorld(new V(0,.03,z)).applyMatrix4(iv).toArray());return o});
 // dentro do tronco? conta quantas vezes um raio atravessa a malha
 const Y=a.Y,I=a.M.idx,s=a.M.src,b=(i)=>[Y[s[i]*3],Y[s[i]*3+1],Y[s[i]*3+2]],hy=a.P[1]+.06,ty=a.P[g.IXA.neck*3+1]-.03,ax=Math.abs(a.P[g.IXA['upper_arm.L']*3]-a.P[g.IXA['upper_arm.R']*3])/2*.8;let n=0;for(const q of L){if(q[1]<hy||q[1]>ty||Math.abs(q[0])>ax)continue;let c=0;for(let t=0;t<I.length;t+=3){const A=b(I[t]),B=b(I[t+1]),C=b(I[t+2]),e1=[B[0]-A[0],B[1]-A[1]],e2=[C[0]-A[0],C[1]-A[1]],d=e1[0]*e2[1]-e1[1]*e2[0];if(Math.abs(d)<1e-10)continue;const u=((q[0]-A[0])*e2[1]-(q[1]-A[1])*e2[0])/d,v=((q[1]-A[1])*e1[0]-(q[0]-A[0])*e1[1])/d;if(u<0||v<0||u+v>1)continue;const z=A[2]+u*(B[2]-A[2])+v*(C[2]-A[2]);if(z>q[2])c++}if(c%2)n++}r.push(n)}g.guarda();return r}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]);c=await b.new_context(viewport={"width":640,"height":320});pg=await c.new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]))
        async def rt(r):
            u=r.request.url;i=u.find('three@');await r.fulfill(path=AQ+"/node_modules/three/"+u[i:].split('/',1)[1].split('?')[0],content_type='text/javascript')
        await c.route("https://cdn.jsdelivr.net/**",rt);await pg.goto("http://localhost:8771/index.html#debug");await pg.wait_for_function("window.pronto&&window.__g&&__g.MOVI['idle-a']",timeout=240000);v=pg.evaluate
        await v("()=>{window.__para=true;const g=__g;g.S.per=g.FICHA({sx:0});g.comeca();g.S.cli={k:'sol',h:9999};g.S.chuva=0;g.S.h=10;for(let i=0;i<5;i++)g.quadro(.03)}")
        for nm,q in (('homem magro',{'sx':0,'po':0,'k':1}),('homem forte de casaco',{'sx':0,'po':2,'k':7,'xpe':10,'xci':10}),('mulher',{'sx':1,'po':1,'k':0}),('mulher de peito grande',{'sx':1,'po':2,'k':6,'xpe':10})):
            for k in ('espingarda','carabina','precisao'):
                r=await v(DEN,[k,q]);ok(f'{k} fora do corpo: {nm}',sum(r)==0,r)
        r=await v("""()=>{const g=__g,S=g.S,o=[];for(const [c,h] of [[3,1],[7,0],[1,1],[12,1]]){S.per=g.poeConj(g.FICHA({sx:0}),c);g.vesteEU();S.arm.tem=['revolver','espingarda'];g.quadro(.03);const M=g.EU.av.M,A=M.anc,z=[];for(let i=0;i<M.nv;i++)z.push(M.R[i*3+2]);const c1=g.IXA['chest-1']*3;let costa=0;for(let i=0;i<M.nv;i++)if(Math.abs(M.R[i*3])<.12&&Math.abs(M.R[i*3+1]-M.J[c1+1]-.08)<.09)costa=Math.min(costa,M.R[i*3+2]);const gz=g.COSW.espingarda.position.z+M.J[c1+2];o.push([gz<=costa+.012,g.COSW.espingarda.visible,g.coldre.children[1].visible===!!h])}return o}""");ok('arma das costas fica por fora da roupa, e a casaca esconde o coldre',all(all(q) for q in r),r)
        # ninguém entra em ninguém
        r=await v("""()=>{const g=__g,S=g.S,L=[...g.AVS].filter(o=>o!==g.EU&&o.av&&o.av.M&&o.g.parent===g.EU.g.parent),o=L.sort((a,b)=>Math.hypot(a.g.position.x,a.g.position.z)-Math.hypot(b.g.position.x,b.g.position.z))[0];if(!o)return null;o.g.visible=true;const p=o.g.position,r=[];for(const a of [0,1.5,3,4.5]){S.eu.x=p.x+Math.sin(a)*.05;S.eu.z=p.z+Math.cos(a)*.05;g.EU.g.position.set(S.eu.x,p.y,S.eu.z);for(let i=0;i<8;i++)g.solidoH();r.push(Math.hypot(S.eu.x-p.x,S.eu.z-p.z)-g.raioH(g.EU)-g.raioH(o))}return r.map(x=>+x.toFixed(3))}""")
        ok('encostar em alguém empurra para fora',r and min(r)>-.03,r)
        r=await v("()=>{const g=__g,a=g.modeloA(...g.fichaA(g.poeConj(g.FICHA({sx:1}),4),{})),b=g.modeloA(...g.fichaA(g.poeConj(g.FICHA({sx:1}),10),{}));return[a.raio,b.raio]}");ok('saia rodada ocupa mais lugar que calça',r[0]>r[1]+.02,r)
        # cabelo e saia mexem
        for nm,q,t in (('rabo de cavalo',{'sx':1,'cab':8,'bt':0},0),('dreads',{'sx':0,'cab':14,'bt':0},0),('saia',{'sx':1,'cab':1,'bt':3},1)):
            r=await v("([q,t])=>{const g=__g,S=g.S;S.per=g.poeConj(g.FICHA(q),q.bt===3?0:q.sx?10:1);g.vesteEU();S.eu.x=6;S.eu.z=30;for(let i=0;i<20;i++){g.quadro(.03);g.pinta(.03)}const m=()=>Math.hypot(...(g.EU.av.ml?.[t].d||[0,0,0])),a=m();g.K.KeyW=1;let M=0;for(let i=0;i<25;i++){g.quadro(.03);g.pinta(.03);M=Math.max(M,m())}g.K.KeyW=0;for(let i=0;i<60;i++){g.quadro(.03);g.pinta(.03)}return[a,M,m(),g.EU.av.Y.every(Number.isFinite)]}",[q,t]);ok(nm+' balança ao andar e sossega parado',r[1]>.03 and r[1]<.21 and r[2]<.03 and r[3],[round(x,3) for x in r[:3]])
        r=await v("()=>{const g=__g;return g.CABL.length===16&&!g.CABL.includes(12)&&[13,14,15,16].every(c=>[0,1].every(sx=>g.modeloA(...g.fichaA(g.FICHA({sx,cab:c}),{})).tri>900))}");ok('os quatro cabelos crespos existem para os dois',r)
        r=await v("()=>{const g=__g;g.S.per=g.FICHA({cab:14});return g.FICHA(g.fichaJ()).cab}");ok('o cabelo vai para os outros jogadores',r==14)
        ok('sem erro',not er,er);await b.close();print(sum(R),'de',len(R))
asyncio.run(main())
