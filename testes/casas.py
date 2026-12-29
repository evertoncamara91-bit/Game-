# Casas da cidade que abrem: porta, senha, gazua, cômodo fechado, procurar, testemunha e saída. Uso: python3 testes/casas.py [pasta para fotos]
import sys,asyncio,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pt import *
JS=r"""async()=>{const g=__g,S=g.S,R=[],ok=(t,c,x='')=>R.push([t,!!c,String(x)]);window.__para=true;g.comeca();const q=(n=3)=>{for(let i=0;i<n;i++)g.quadro(1/30)},t=()=>g.atual&&g.atual.t;S.gado.length=0;S.bic.length=0;S.cli={k:'sol',h:9999};S.chuva=0;S.h=3;S.vig=100;q(30);const C=g.CASC;ok('seis casas abrem',C.length===6);
const vai=(x,z)=>{S.mont=false;S.cav.x=-190;S.cav.z=-190;S.eu.x=x;S.eu.z=z;S.eu.r=0;S.ene=S.fome=S.sede=100;q(12)};
for(const s of C){const [x,z]=s.saida();vai(x,z);ok('dá para parar na porta '+s.id,Math.hypot(S.eu.x-x,S.eu.z-z)<.7&&t()==='Porta trancada',t()+' '+(S.eu.x-x).toFixed(2)+' '+(S.eu.z-z).toFixed(2))}
const s=C[0];S.h=12;const some=()=>{for(const o of [...g.FIEL,g.PADRE,g.FREI,...g.GP2,...g.AJUD])o.foge=1};{const [x,z]=s.saida();vai(x,z)}some();g.portaC(s);ok('painel da senha',document.querySelectorAll('#pn [data-sn^=m]').length===3);
const k=g.segC(s);const bt=v=>{const b=document.querySelector(`#pn [data-sn="${v}"]`);if(!b||b.disabled)return false;b.click();return true};
const poe=(i,n)=>{let c=0;while(g.SENN[i]!==n&&c++<12)bt('m'+i)};poe(0,k[0]);poe(1,(k[1]+1)%10);poe(2,(k[2]+1)%10);bt('ok');ok('diz quantos acertou',/1 número certo/.test(document.querySelector('.snm').textContent),document.querySelector('.snm').textContent);bt('ok');poe(1,k[1]);poe(2,k[2]);ok('abre com a senha certa e entra',bt('ok')&&g.SL===s&&g.abertaC(s));
q(20);ok('a casa de fora some e a de dentro aparece',!s.fora()[0].visible&&s.m?.visible);
// paredes fechadas: anda em todas as direções e nunca sai
let fora=0,cf=0;for(let i=0;i<16;i++){for(let n=0;n<30;n++){const a=i*.39;S.eu.x+=Math.sin(a)*.16;S.eu.z+=Math.cos(a)*.16;g.CAM.yaw=a+Math.PI*(i%2);g.quadro(1/30);const [u,v]=g.denS(s,S.eu.x,S.eu.z);if(Math.abs(u)>s.w||Math.abs(v)>s.p)fora++;const [e,f]=g.denS(s,g.cam.position.x,g.cam.position.z);if(Math.abs(e)>s.w+.01||Math.abs(f)>s.p+.01||g.cam.position.y>s.y+s.h)cf++}}ok('ninguém atravessa a parede',!fora&&g.SL===s,fora);ok('a câmera não sai do cômodo',!cf,cf);
const alc=[];for(const [n,a,b] of s.vasc){const [x,z]=g.locS(s,a,b);S.eu.x=x;S.eu.z=z;q(12);alc.push(g.acoes&&t())}ok('alcança armário, baú e cama',s.vasc.every((v,i)=>alc[i]===(i===1?'Baú trancado':v[0])),alc.join());
const F=()=>g.atual?g.atual["f"]():ok('faltou botão '+JSON.stringify([g.denS(s,S.eu.x,S.eu.z),g.SL&&g.SL.id,S.h]),0);const n0=JSON.stringify(S.inv);{const [,a,b]=s.vasc[0],[x,z]=g.locS(s,a,b);S.eu.x=x;S.eu.z=z;q(12);F()}await new Promise(r=>setTimeout(r,300));ok('procurar rende algo',JSON.stringify(S.inv)!==n0);q(12);ok('não rende duas vezes',t()!==s.vasc[0][0],t());
{const [x,z]=g.locS(s,0,s.p-.6);S.eu.x=x;S.eu.z=z;q(12);ok('botão de sair',t()==='Sair',t());g.atual?.f()}q(12);ok('sai pela porta',!g.SL&&s.fora()[0].visible&&!s.m?.visible);ok('continua aberta por um dia',t()==='Entrar na casa',t());
S.dia+=3;q(12);some();ok('depois tranca de novo',t()==='Porta trancada',t());ok('três tentativas por dia',g.tenC(s)===3);g.portaC(s);poe(0,(k[0]+1)%10);bt('ok');bt('ok');bt('ok');ok('acabaram as tentativas',!bt('ok'));S.inv.gazua=0;g.fecha();g.portaC(s);ok('sem gazua o botão fica apagado',!bt('gz'));S.inv.gazua=2;g.fecha();g.portaC(s);ok('gazua abre a fechadura de cinco pinos',bt('gz')&&g.GZN&&g.GZN.P.length===5&&g.GZN.tipo==='porta');g.GZN.f();ok('fechadura vencida: entra',g.SL===s);
// quem está passando vê
g.saiS();q(6);S.dia+=3;const o=g.FIEL[0];o.foge=0;o.g.visible=true;const [px,pz]=s.saida();o.x=px+3;o.z=pz+1;o.r=Math.atan2(px-o.x,pz-o.z);S.eu.x=px;S.eu.z=pz;S.inv.gazua=1;g.portaC(s);bt('gz');ok('se alguém está olhando, corre para contar',o.foge&&!g.GZN,o.foge);S.proc=null;g.fecha();
// noite: morador em casa
g.entraS(s);S.h=23;{const [,a,b]=s.vasc[1],[x,z]=g.locS(s,a,b);S.eu.x=x;S.eu.z=z;for(let n=0;n<60&&!S.proc;n++){csL=g.csS(s).r;for(const i in csL)delete csL[i];q(5);g.atual&&g.atual.t==='Baú trancado'&&g.atual.f();{const k=g.segC({id:'b'+s.id});poe(0,k[0]);poe(1,k[1]);poe(2,k[2]);bt('ok')}}}await new Promise(r=>setTimeout(r,1100));ok('de noite o morador acorda e denuncia',S.proc&&!g.SL,JSON.stringify(S.proc));S.proc=null;S.h=12;
for(const c of C){g.entraS(c);q(4);ok('entra e sai: '+c.id,g.SL===c&&(g.saiS(),q(4),!g.SL&&Math.hypot(S.eu.x-c.saida()[0],S.eu.z-c.saida()[1])<1.2))}
g.entraS(s);S.eu.x=-150;S.eu.z=240;q(3);ok('se o jogo leva a pessoa para longe, a casa fecha',!g.SL&&S.eu.x<-140);g.entraS(s);g.salvar();ok('salva sem erro',!!localStorage.mare_v1);g.saiS();
return R}"""
async def main():
    async with async_playwright() as p:
        b,pg,e=await abre(p);await pg.evaluate("()=>{window.csL=null}");R=await pg.evaluate(JS)
        for t,c,x in R:print('ok ' if c else 'RUIM',t,x if not c or len(x)<90 else '')
        print(sum(c for _,c,_ in R),'de',len(R),e);await b.close()
asyncio.run(main())
