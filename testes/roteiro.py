# Roteiro de teste do dono: cada "Ir" leva a um lugar que funciona, e Sim, Não, Depois e Copiar guardam. Uso: python3 testes/roteiro.py [folha.jpg]
import sys,asyncio,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pt import *
J1=r"""async()=>{const g=__g,S=g.S,R=[],ok=(t,c,x='')=>R.push([t,!!c,String(x)]);window.__para=true;g.comeca();const q=n=>{for(let i=0;i<n;i++)g.quadro(1/30)},esp=t=>new Promise(r=>setTimeout(r,t)),b=k=>{const e=document.querySelector(`#rot_ [data-rt=${k}]`);if(!e)return false;e.click();return true};q(6);
ok('aparece ao começar',!g.cxRT.hidden&&g.RTI===0,g.cxRT.textContent);ok('nomes únicos',new Set(g.ROTP.map(p=>p[1])).size===g.ROTP.length,g.ROTP.length);
g.J.y=.3;q(20);g.J.y=1;q(40);g.J.y=0;await esp(1900);ok('percebe sozinho que foi feito e pergunta',g.RTM==='per',g.RTM);b('sim');ok('Sim passa para o próximo',g.ROT.r['Andar e correr']==='sim'&&g.RTI===1);b('fiz');b('nao');document.querySelector('#rot_ input').value='cabelo torto';b('nota');ok('Não guarda o que deu errado',g.ROT.r['Gente nova']==='não'&&g.ROT.n['Gente nova']==='cabelo torto');const n=g.ROTP[g.RTI][1];b('dep');ok('Depois vai para o fim',g.ROT.fim.includes(n)&&g.ROTP[g.RTI][1]!==n);ok('fica salvo fora do jogo',JSON.parse(localStorage.mare_rot).r['Andar e correr']==='sim');ok('texto do resultado',/NÃO:\n- Gente nova: cabelo torto/.test(g.textoRT())&&/FALTA/.test(g.textoRT()));b('min');ok('encolhe e abre',!!document.querySelector('#rot_ .mi')&&b('abre'));g.abre('alf');ok('some com painel aberto e tem botão no alforje',(q(2),g.cxRT.hidden)&&!!document.querySelector('[data-rot=copia]'));g.fecha();return R}"""
async def main():
    async with async_playwright() as p:
        b,pg,errs=await abre(p);await pg.wait_for_function("__g.movOk",timeout=60000);R=await pg.evaluate(J1);n=await pg.evaluate("__g.ROTP.length");L=[]
        for i in range(n):
            e0=len(errs)
            r=await pg.evaluate("""async i=>{const g=__g,S=g.S,p=g.ROTP[i];if(g.CRI)g.fechaCria();g.fecha();g.RTI=i;if(!p[4])return[p[1],true,'sem ir'];const e=[];try{g.clicaRT('ir')}catch(x){return[p[1],false,(x.stack||x)+'']}await new Promise(r=>setTimeout(r,430));try{for(let k=0;k<12;k++)g.quadro(1/30)}catch(x){return[p[1],false,(x.stack||x)+'']}const x0=S.eu.x,z0=S.eu.z;const pr=g.OBS.find(o=>o.r>0&&Math.hypot(o.x-x0,o.z-z0)<o.r*.8),f=!isFinite(x0)||!isFinite(z0);const a=g.atual&&g.atual.t;return[p[1],!f&&!(pr&&!S.bordo),[x0.toFixed(0),z0.toFixed(0),a||'',S.bordo?'a bordo':'',document.querySelector('#pn').hidden?'':'painel'].join(' ')]}""",i)
            R.append(r+[]) if len(errs)==e0 else R.append([r[0],False,errs[-1][:200]])
            print('ok  ' if R[-1][1] else 'RUIM',R[-1][0],'|',R[-1][2])
            if len(sys.argv)>1:
                await pg.evaluate("()=>{__g.cxRT.hidden=false;__g.pinta(.03);const c=__g.R.domElement;let i=document.getElementById('foto');if(!i){i=new Image();i.id='foto';i.style.cssText='position:absolute;inset:0;width:100%;height:100%;pointer-events:none';c.after(i)}__g.pinta(.03);i.src=c.toDataURL('image/jpeg',.8);return i.decode()}");await pg.screenshot(path='/tmp/rt.png');L.append(Image.open('/tmp/rt.png').convert('RGB').resize((506,234)))
        for t,c,x in R[:12]:print('ok  ' if c else 'RUIM',t,x if not c else '')
        print(sum(1 for r in R if r[1]),'de',len(R),errs[:3])
        if L:
            k=6;o=Image.new('RGB',(506*k,234*((len(L)+k-1)//k)))
            for i,m in enumerate(L):o.paste(m,(i%k*506,i//k*234))
            o.save(sys.argv[1],quality=80)
        await b.close()
asyncio.run(main())
