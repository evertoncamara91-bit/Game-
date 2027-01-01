# monta a página da Marinha a partir da galeria das lendas
import shutil,os
B='/home/claude/game-/fonte/gente/';L=B+'galeria_lendas/';G=B+'galeria_marinha/';os.makedirs(G,exist_ok=True)
for f in os.listdir(L):
    if f not in('index.html','lendas.js','navios.json','monta.py','_esp.json'):shutil.copy(L+f,G+f)
shutil.copy(B+'marinha_pecas.js',G)
s=open(L+'index.html').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70]);s=s.replace(a,b)
R('<title>Degola: as lendas de Nassau</title>','<title>Degola: a Marinha</title>')
a=s.index('<meta name="claude:search"');b=s.index('<meta name="viewport"');s=s[:a]+'<meta name="claude:search" content="A Marinha do jogo Degola em 3D low poly: o soldado que prende bandido em terra e o oficial de bordo. A pessoa gira, vê andando e com o grilhão na mão, aprova e escreve o que quer mudar.">\n'+s[b:]
R('<script src="lenda_pecas.js"></script>','<script src="lenda_pecas.js"></script><script src="marinha_pecas.js"></script>')
R("import {LEN,NAV} from './lendas.js'","import {LEN} from './marinha.js';const NAV={}")
R("LR.arma={naMao:mao};","LR.arma={naMao:mao};if(mao){const q=LP.posa(P0,MV.pose(mov('idle-sword'),.4,P0),true).q[P0.ix['hand.L']];LR.arma.baixo=LP.qv([-q[0],-q[1],-q[2],q[3]],[0,-1,0])}")
R("'pistolaE'in g.L.v","'grilhao'in g.L.v||mao&&'luneta'in g.L.v")
R("if(i>4)return;","if(i>=LEN.length)return;")
R("[...LEN.map(L=>L.nome.split(' ').at(-1)),'Juntos']","['Em terra','No navio']")
R("B('Arma na mão'","B(L?.id==='marinha'?'Prendendo':'Arma na mão'")
R("if(document.activeElement?.id!=='nota')tela()","if(document.activeElement?.id!=='nota')tela()")
s=s.replace("collection('lendas')","collection('marinha')").replace("'lendas'","'marinha_v'").replace("collection('marinha_v')","collection('marinha')")
R("t.replaceChildren(tr,el('h1',{},L.nome)","t.replaceChildren(el('h1',{},L.nome)")
R("el('h2',{},'O que ensina em Nassau'),el('p',{},L.tema+': '+L.ens[0].toLowerCase()+L.ens.slice(1))","el('h2',{},'Como seria no jogo'),el('ul',{},...L.ens.map(x=>el('li',{},x)))")
R("L.ape+', '+L.ano","L.ape"); R("Ex.: barba maior, casaco mais escuro","Ex.: casaco vermelho, sem chapéu")
R("grid-template-columns:repeat(6,1fr)","grid-template-columns:1fr 1fr");R("#abas canvas{width:100%;max-width:58px","#abas canvas{width:100%;max-width:52px")
open(G+'index.html','w').write(s)
s=open(G+'index.html').read();R("&&z?.pts)","&&z?.pts?.length)");open(G+'index.html','w').write(s)
s=open(G+'index.html').read();R("chapeu:['tricornio',","chapeu:['tricornio','tricOf',");R("escuro(L.cab,.55)","(L.sob||escuro(L.cab,.55))");open(G+'index.html','w').write(s)
