# Igreja: entrar, culto, sino, roubo do cofre, denúncia, freira e velho doido. Uso: python3 testes/igreja.py
import sys,asyncio,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pt import *
JS=r"""async()=>{const g=__g,S=g.S,R=[],ok=(t,c,x='')=>R.push([t,!!c,String(x)]);window.__para=true;g.comeca();const q=(n=3)=>{for(let i=0;i<n;i++)g.quadro(1/30)},t=()=>g.atual&&g.atual.t;S.gado.length=0;S.bic.length=0;S.cav.x=-190;S.cav.z=-190;
const hora=h=>{S.h=h;S.chuva=0;if(S.cli){S.cli={k:'sol',h:99}}S.fome=S.sede=S.ene=90;q(2)},vai=(x,z,r=0)=>{S.mont=false;S.eu.x=x;S.eu.z=z;S.eu.r=r;q(9)},I=(a,b)=>g.locI(a,b),anda=(x,z,n=200)=>{for(let i=0;i<n;i++){const dx=x-S.eu.x,dz=z-S.eu.z,d=Math.hypot(dx,dz);if(d<.3)break;const p={x:S.eu.x+dx/d*.15,z:S.eu.z+dz/d*.15};g.bate(p,.35);g.empurraS(p,.35);S.eu.x=p.x;S.eu.z=p.z}return Math.hypot(x-S.eu.x,z-S.eu.z)<.5};
const todos=[...g.FIEL,g.PADRE,g.FREI,...g.AJUD],sent=()=>[...g.FIEL,g.FREI,...g.AJUD].filter(o=>o.sent).length;
hora(12.8);vai(-22,194);q(40);vai(-22,194);ok('entra pela porta e vai até o púlpito',anda(...I(0,-2.6)),[S.eu.x,S.eu.z]);ok('dá a volta no púlpito e chega ao cofre',anda(...I(1.6,-3.2))&&anda(...I(1.5,-5.4))&&anda(...I(0,-5.6)),[S.eu.x,S.eu.z]);
S.eu.x=I(0,0)[0];S.eu.z=I(0,0)[1];ok('não atravessa a parede',!anda(...I(6,0),80));vai(...I(0,4));const den=()=>{const [a,b]=g.denI(g.cam.position.x,g.cam.position.z);return Math.abs(a)<4.3&&Math.abs(b)<7.3&&g.cam.position.y<g.IGM.alto.position.y+4.2};ok('lá dentro, paredes e telhado fechados',g.IGM.alto.visible&&g.IGM.den.visible);let fo=0;for(const [a,b] of [[0,6],[0,0],[.5,-2.6],[4,-3],[-4,-6],[1.5,-5.5],[0,-5.6]])for(let y=0;y<6.3;y+=.6){vai(...I(a,b));g.CAM.yaw=y;q(25);if(!den())fo++}ok('a câmera nunca sai da igreja',!fo,fo);vai(-6,194);g.CAM.yaw=0;q(60);ok('do lado de fora fica inteira',g.IGM.alto.visible&&!g.IGM.den.visible);
hora(16);q(3);hora(12.8);q(3);ok('na hora do almoço a igreja fica vazia',!todos.some(o=>g.naIg(o.x,o.z)));
// caminhada de verdade até o culto
hora(7.95);vai(-14,197);let n0=g.sinoN;hora(7.99);for(let i=0;i<60;i++)g.quadro(1/30);ok('o sino chama às 8',g.sinoN>4,g.sinoN);const h0=S.h;for(let i=0;i<1900&&S.h<9.6;i++)g.quadro(1/30);ok('todos sentados quando o culto começa',sent()===7,sent()+' de 7, hora '+S.h.toFixed(1));ok('padre no púlpito',Math.hypot(g.PADRE.x-I(0,-4.95)[0],g.PADRE.z-I(0,-4.95)[1])<.4);
vai(...I(.7,.8));ok('oferece o banco',t()==='Sentar no banco',t());g.atual&&g.atual.f();q(12);const sb=g.SBI;ok('senta de frente para o altar',sb&&Math.abs(Math.sin(S.eu.r-g.IGR.r-Math.PI))<.01&&!todos.some(o=>o.sent&&Math.hypot(o.x-S.eu.x,o.z-S.eu.z)<.6));q(90);ok('continua sentado assistindo',g.SBI&&Math.hypot(S.eu.x-sb.p[0],S.eu.z-sb.p[1])<.01);S.ene=50;ok('sentado, pode rezar no culto',t()==='Rezar',t());g.atual&&g.atual.f();ok('rezar descansa, uma vez por dia',S.ene>=74&&S.reza===S.dia);q(12);ok('depois o botão é levantar',t()==='Levantar',t());g.J.y=1;q(2);g.J.y=0;ok('mexer no guia levanta',!g.SBI);{const [a]=g.denI(S.eu.x,S.eu.z);ok('levanta no corredor, sem ficar preso',Math.abs(a)<1&&anda(...I(0,-2.6)))}ok('os nomes novos',g.PADRE.nome==='Padre Sabiá'&&g.FREI.nome==='Irmã Marry');
S.inv.gazua=5;vai(...I(0,-5.7));S.cof=0;let a=g.acoes().find(a=>/cofre/i.test(a.t));ok('no culto alguém vê',a&&g.quemVe());
S.h=10.95;for(let i=0;i<1500;i++)g.quadro(1/30);ok('depois do culto todos saem',sent()===0&&![...g.FIEL,...g.AJUD].some(o=>g.naIg(o.x,o.z)),sent());ok('os do porto voltam ao posto',g.AJUD.every(o=>Math.hypot(o.x-o.lar[0],o.z-o.lar[1])<1),g.AJUD.map(o=>[o.x|0,o.z|0]).join('/'));
// sopa
hora(13);vai(-13,195);const mesa=()=>{const p={x:-13,z:192.6};g.empurraS(p,.35);return[g.IGM.mesa.visible,Math.hypot(p.x+13,p.z-192.6)>.1].join()};ok('com a freira na rua, a mesa está lá',mesa()==='true,true',mesa());hora(18.5);q(5);ok('sem a freira, a mesa some e não atrapalha',mesa()==='false,false',mesa());ok('e os pobres vão embora junto',!g.POBR.some(o=>o.g.visible)&&!g.acoes().some(a=>/Seu Jó|Sebastiana/.test(a.t)));hora(13);q(5);ok('com ela, os pobres voltam',g.POBR.every(o=>o.g.visible));ok('padre baixo, branco e careca',g.PADRE.per.al<.9&&g.PADRE.per.cab===0&&g.PADRE.per.ch===0&&g.PADRE.per.pe>0xf00000);S.din=10;S.fome=30;q(9);ok('pobre toma sopa',t()==='Tomar um prato de sopa',t());g.atual.f();ok('a sopa mata a fome, uma vez por dia',S.fome>=69&&S.sopa===S.dia);S.din=80;q(9);ok('quem tem dinheiro pode doar',t()==='Dar $5 para a sopa',t());g.atual.f();ok('doou',S.din===75);
// velho doido
const V=g.VELHO;S.vida=100;vai(1,212);V.x=1;V.z=213.2;V.cd=0;V.at=0;for(let i=0;i<40;i++)g.quadro(1/30);ok('o velho bate com a muleta',S.vida<100&&S.vida>85,S.vida);S.vida=5;V.cd=0;V.x=S.eu.x;V.z=S.eu.z+1;for(let i=0;i<60;i++)g.quadro(1/30);ok('mas não derruba ninguém',S.vida>=1&&S.eu.z>205,S.vida);S.vida=100;
// roubo sem ninguém
hora(23);q(20);vai(...I(0,-5.7));ok('de madrugada não há ninguém',!g.quemVe());S.inv.gazua=0;q(9);ok('sem gazua, trancado',t()==='Cofre trancado',t());S.inv.gazua=6;q(9);ok('com gazua, arromba',t()==='Arrombar o cofre',t());g.atual.f();ok('abre a tela da agulha',g.GZN&&g.GZN.n===5);
g.GZN.a=g.GZN.al+3;g.giraZ();ok('errar quebra a gazua',S.inv.gazua===5&&g.GZN.ok===0);const d0=S.din;for(let i=0;i<5&&g.GZN;i++){g.GZN.a=g.GZN.al;g.giraZ()}ok('cinco acertos abrem o cofre',S.din>=d0+70&&!g.GZN,S.din-d0);for(let i=0;i<300;i++)g.quadro(1/30);ok('sem testemunha não há denúncia',!S.proc);q(9);ok('cofre fica vazio por dias',t()==='Cofre vazio',t());
// visto
S.igr=-9;S.dia+=1;hora(12.9);vai(...I(0,-5.7));for(const o of g.FIEL){o.x=-24.6;o.z=194;o.R=[];o.obj='rua';o.esp=99}q(2);const w=g.quemVe();ok('quem está na porta vê o cofre',!!w);g.flagra(w||g.FIEL[0]);ok('a testemunha corre',(w||g.FIEL[0]).foge);for(let i=0;i<900&&!S.proc;i++)g.quadro(1/30);ok('e denuncia',S.proc&&S.proc.m>=40,JSON.stringify(S.proc));
vai(12,187);q(9);{const L=g.acoes().filter(a=>/armeiro/.test(a.t));vai(...[8.6,185]);const M=g.acoes().find(a=>/armas do armeiro/.test(a.t));g.fecha();if(M)M.f();ok('comércio não atende procurado',M&&document.querySelector('#pn').hidden,M?M.t:'não achou')}
hora(16);vai(...I(0,-2.7));q(30);{const m=g.acoes().find(a=>/^Confessar/.test(a.t));S.din=S.proc.m+5;m&&m.f();ok('confessar limpa o nome',m&&!S.proc&&S.din===5)}
// barulho chama
S.igr=-9;hora(12.9);vai(...I(0,-5.7));for(const o of g.FIEL){o.x=-20;o.z=196;o.R=[];o.obj='rua';o.esp=99}S.inv.gazua=9;g.abreGz(5,1.2,()=>{});g.GZN.a=g.GZN.al+3;g.giraZ();const cur=g.FIEL.find(o=>o.olha>0);ok('o barulho atrai alguém',cur);for(let i=0;i<600&&!S.proc&&!g.FIEL.some(o=>o.foge);i++)g.quadro(1/30);ok('e quem vem olhar flagra',g.FIEL.some(o=>o.foge)||S.proc);
for(let i=0;i<700;i++)g.quadro(1/30);g.salvar();ok('fica salvo',JSON.parse(localStorage.mare_v1).proc);S.proc.d=S.dia;q(2);ok('com os dias a cidade esquece',!S.proc);
// noite: some gente; cemitério passa a pé
hora(23.2);ok('de noite as ruas esvaziam',(()=>{for(let i=0;i<900;i++)g.quadro(1/30);S.h=23;return todos.filter(o=>!o.ajud&&o.g.visible).length===0})(),todos.filter(o=>o.g.visible).map(o=>o.nome));
S.eu.x=I(6,-8)[0];S.eu.z=I(6,-8)[1];ok('dá para entrar no cemitério',anda(...I(5.4,-10.2)),[S.eu.x,S.eu.z]);
return R}"""
async def main():
    async with async_playwright() as p:
        b,pg,e=await abre(p);R=await pg.evaluate(JS)
        for t,c,x in R:print('ok ' if c else 'RUIM',t,x if not c or len(x)<90 else '')
        print(sum(c for _,c,_ in R),'de',len(R),e);await b.close()
asyncio.run(main())
