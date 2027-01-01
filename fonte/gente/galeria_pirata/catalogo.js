// Nome, para quem, onde veste, tintas e uma linha de história. Tudo aqui é só de quem tem a profissão de pirata.
const N={cru:'#f1e7d0',giz:'#fbf6ea',nog:'#7a4f30',nogE:'#543522',azul:'#3f5f86',azulE:'#2c4462',sang:'#8f2b22',sangE:'#651d17',ocre:'#c9973f',ocreE:'#9a6f2a',musgo:'#5f6d3e',musgoE:'#454f2c',preto:'#2b282a',pretoE:'#1b191b',roxo:'#5b3a5e',roxoE:'#412844',couro:'#94592f',couroE:'#6d3f20',ouro:'#d9a436',osso:'#e6dcc2',areia:'#d8c79c',areiaE:'#b9a676'};
const c=(base,det,o={})=>({base,det,sombra:o.s||det,metal:N.ouro,osso:N.osso,faixa:N.sang,linho:N.giz,...o});
const CAP=[c(N.preto,N.sang,{s:'#8f2b22'}),c(N.sang,N.preto,{s:'#d8c79c'}),c(N.azul,N.cru,{s:'#d8c79c'}),c(N.musgo,N.ocre,{s:'#454f2c'}),c(N.roxo,N.preto,{s:'#c9973f'})],COU=[c(N.nogE,'#3a2417'),c(N.couro,N.couroE),c(N.preto,'#3f3a3c',{s:N.pretoE})],LIN=[c(N.cru,'#d9cbb0',{s:'#cdbfa3'}),c(N.preto,N.pretoE,{linho:N.cru}),c('#a9432f','#87321f',{s:'#87321f'})],ch=(b,s,f,o={})=>({base:b,sombra:s,det:s,faixa:f,metal:N.ouro,osso:N.osso,linho:N.giz,...o});
const LA=(o={})=>[{base:'#c9d0d4',aco:'#c9d0d4',aco2:'#8f999f',metal:N.ouro,metal2:'#a87a22',cabo:'#3a2417',cabo2:'#6d3f20',osso:N.osso,sangue:'#8f2b22',det:N.ouro,...o},{base:'#4a4d52',aco:'#5b5f65',aco2:'#33363a',metal:'#8d8f92',metal2:'#5f6163',cabo:'#651d17',cabo2:'#8f2b22',osso:N.osso,sangue:'#c23a2e',det:'#8f2b22',...o}];
export const CAT={
camisaP:['Camisa de babado','hm','cima',LIN,'Peito aberto com três babados e renda no punho. Saque de navio rico.'],
camisaL:['Camisa listrada','hm','cima',[c(N.cru,N.sang,{s:'#cdbfa3'}),c(N.cru,N.azul,{s:'#cdbfa3'}),c(N.cru,N.preto,{s:'#cdbfa3'})],'Listra larga de marujo, para ser visto em cima do mastro.'],
camisaR:['Camisa sem manga','hm','cima',[...LIN,c(N.azul,N.azulE)],'A manga foi arrancada na primeira abordagem. Ninguém costurou de volta.'],
casacaP:['Casaca do capitão','hm','sobre',CAP,'Gola alta, galão de ouro e punho enorme. Quem veste manda na luta.'],
sobretudo:['Sobretudo rasgado','hm','sobre',CAP,'Comprido até a canela e desfiado embaixo. De quem já viu muito temporal.'],
coleteP:['Colete de couro','hm','sobre',[...COU,c(N.sang,N.sangE)],'Curto, aberto no peito e preso com corrente.'],
corseteP:['Espartilho de fivela','m','sobre',[...COU,c(N.sang,N.sangE,{faixa:N.preto})].map(p=>({...p,faixa:p.faixa===N.sang?'#3a2417':p.faixa})),'Couro com três correias. Segura o corpo e o golpe.'],
bombachaP:['Calça bufante listrada','hm','baixo',[c(N.preto,N.sang),c(N.cru,N.azul,{s:'#b9a676'}),c(N.musgo,N.areia),c(N.sang,N.ocre,{faixa:N.preto})],'Larga no joelho e presa embaixo, para subir no mastro sem rasgar.'],
rasgada:['Calça rasgada','hm','baixo',[c(N.nog,N.nogE),c(N.preto,N.pretoE),c(N.azul,N.azulE),c(N.areia,N.areiaE,{faixa:N.azul})],'Desfiada no meio da canela, com remendo no joelho.'],
saiaP:['Saia aberta','m','baixo',[c(N.sang,N.preto,{faixa:'#3a2417'}),c(N.preto,N.sang,{faixa:'#3a2417'}),c(N.azul,N.cru,{faixa:'#3a2417'}),c(N.roxo,N.preto,{faixa:'#3a2417'})],'Curta de um lado e comprida do outro. Dá para correr e lutar.'],
tricornio:['Chapéu de três pontas','hm','cabeca',[ch(N.preto,N.pretoE,N.sang),ch(N.nogE,'#3a2417',N.ocre),ch(N.sang,N.sangE,N.preto),ch(N.azul,N.azulE,N.cru)],'Aba virada com galão. A chuva escorre pelas pontas.'],
tricPena:['Três pontas com pena','hm','cabeca',[ch(N.preto,N.pretoE,N.sang,{pena:'#b3322a',pena2:'#8f2b22'}),ch(N.nogE,'#3a2417',N.ocre,{pena:'#e6dcc2',pena2:'#cbbf9f'}),ch(N.sang,N.sangE,N.preto,{pena:'#2b282a',pena2:'#454045'}),ch(N.azul,N.azulE,N.cru,{pena:'#d9a436',pena2:'#b98420'})],'Com caveira de ouro e pena comprida. É o chapéu do capitão.'],
bicornio:['Chapéu de caveira','hm','cabeca',[ch(N.preto,N.pretoE,N.sang),ch(N.sang,N.sangE,N.preto),ch(N.nogE,'#3a2417',N.ocre)],'Aba alta na frente, com a caveira e o osso. Serve de aviso.'],
bandana:['Lenço com nó','hm','cabeca',[c(N.sang,N.cru),c(N.preto,N.sang),c(N.azul,N.cru),c(N.ocre,N.sang)],'Amarrado do lado, com as pontas no ombro.'],
capuz:['Capuz de carrasco','hm','cabeca',[c(N.preto,N.sang),c(N.sang,N.pretoE),c(N.nogE,'#3a2417')],'Esconde o rosto na cidade e combina com o navio.'],
botaCano:['Bota de cano virado','hm','pes',[c(N.nogE,N.nog,{laco:N.sang}),c(N.preto,'#3f3a3c',{laco:N.cru}),c(N.couro,N.couroE,{laco:N.cru})],'Até o joelho, com o cano dobrado e duas correias.'],
faixaCin:['Faixa de pano','hm','cinta',[c(N.sang,N.sangE),c(N.ocre,N.ocreE),c(N.azul,N.azulE),c(N.preto,N.sang)],'Enrolada na cintura com as pontas soltas. Segura faca e moeda.'],
cintoP:['Cinto de caveira','hm','cinta',COU,'Fivela grande e três bolsas para munição.'],
talabarte:['Talabarte','hm','cinta',COU,'A correia larga que atravessa o peito e carrega a espada.'],
tapaOlho:['Tapa-olho','hm','enf',[c(N.preto,'#3f3a3c'),c(N.nogE,N.nog),c(N.sang,N.ouro)],'Perdeu o olho ou só quer ver melhor no escuro do porão.'],
brincos:['Argolas de ouro','hm','enf',[c(N.ouro,N.ocreE),c('#b9c0c4','#8f999f',{metal:'#b9c0c4'})],'Dizem que paga o enterro de quem morrer longe de casa.'],
colar:['Colar de dentes','hm','enf',[c(N.osso,N.ouro,{faixa:'#3a2417'}),c(N.osso,N.sang,{faixa:N.preto,metal:'#b9c0c4'})],'Um dente por tubarão, uma moeda por navio.'],
dragonas:['Ombreiras de ouro','hm','enf',[c(N.ouro,N.sang),c(N.ouro,N.azul),c('#b9c0c4',N.preto,{metal:'#b9c0c4'})],'Arrancadas do casaco de um oficial da marinha.'],
bracadeira:['Braçadeira do bando','hm','enf',[c(N.sang,N.cru)],'Mostra de quem é a pessoa. O capitão muda a bandeira, e a do bando inteiro muda junto.'],
luvasP:['Luvas de punho largo','hm','enf',COU,'Protegem do corte e da corda.'],
ganchoM:['Mão de gancho','hm','enf',[c(N.couro,N.nogE,{aco:'#c9d0d4'}),c(N.preto,N.pretoE,{aco:N.ouro})],'No lugar da mão esquerda. Puxa corda, abre barril e assusta.'],
papagaio:['Papagaio','hm','enf',[{base:'#3f8a4a',det:'#c23a2e',asa:'#2f5f9a',metal:N.ocre,furo:'#1b191b',linho:N.giz},{base:'#c23a2e',det:'#c23a2e',asa:'#d9a436',metal:N.ocre,furo:'#1b191b',linho:N.giz},{base:'#2f6fa8',det:'#d9a436',asa:'#24507c',metal:N.ocre,furo:'#1b191b',linho:N.giz}],'Fica no ombro e repete o que não devia.'],
cuteloP:['Cutelo de abordagem','hm','arma',LA(),'Curto, largo e pesado. Feito para o convés apertado.'],
sabreP:['Sabre do capitão','hm','arma',LA(),'Comprido e curvo, com arco de ouro na mão.'],
degola:['Degola','hm','arma',LA({metal:N.osso}),'Cabo de duas mãos, guarda de ossos e caveira no pomo. A lâmina que dá nome ao jogo.'],
tubarao:['Dente de Tubarão','hm','arma',LA({metal:'#8d8f92'}),'Dentes presos dos dois lados. Rasga vela e homem.'],
onda:['Maré','hm','arma',LA(),'Fio em onda, que dança na luz. Saque de um navio do Oriente.'],
adagaP:['Adagas gêmeas','hm','arma',LA(),'Uma em cada mão. Golpe rápido e de perto.']};
export const CONJ=[
['Capitão','h',2,5,2,{camisaP:0,casacaP:0,bombachaP:0,faixaCin:0,talabarte:0,botaCano:1,tricPena:0,dragonas:0,sabreP:0},1],
['Capitã','m',8,0,1,{camisaP:0,corseteP:0,casacaP:1,saiaP:1,cintoP:2,botaCano:1,tricPena:2,brincos:0,sabreP:0},1],
['Carrasco','h',0,3,0,{camisaR:1,coleteP:2,rasgada:1,cintoP:2,luvasP:2,botaCano:1,capuz:0,degola:1},2],
['Corsária','m',6,0,3,{bracadeira:0,camisaP:1,corseteP:1,rasgada:0,faixaCin:0,talabarte:1,botaCano:0,bandana:0,brincos:0,colar:0,adagaP:0},1],
['Contramestre','h',3,4,4,{bracadeira:0,camisaL:0,coleteP:0,bombachaP:1,faixaCin:1,talabarte:0,botaCano:0,tricornio:1,tapaOlho:0,cuteloP:0},2],
['Lobo do mar','h',4,5,1,{camisaP:0,sobretudo:3,rasgada:0,cintoP:0,botaCano:2,bicornio:2,papagaio:0,ganchoM:0,cuteloP:0},2],
['Vigia','h',2,0,3,{bracadeira:0,camisaR:3,rasgada:3,faixaCin:0,bandana:2,colar:0,adagaP:0},0],
['Bruxa da maré','m',10,0,4,{camisaR:1,corseteP:2,saiaP:3,faixaCin:3,colar:1,brincos:0,botaCano:1,sobretudo:4,onda:0},0],
['Artilheiro','h',1,2,5,{bracadeira:0,camisaR:0,bombachaP:2,cintoP:1,luvasP:1,botaCano:2,bandana:1,brincos:0,tubarao:0},2],
['Marujo novo','h',2,0,1,{bracadeira:0,camisaL:1,rasgada:2,faixaCin:3,bandana:0,cuteloP:0},0],
['Marinheira','m',5,0,2,{bracadeira:0,camisaL:2,coleteP:1,bombachaP:0,faixaCin:0,botaCano:0,tricornio:0,cuteloP:0},1],
['Fantasma','h',0,1,0,{camisaP:1,sobretudo:0,bombachaP:0,cintoP:2,talabarte:2,botaCano:1,bicornio:0,tapaOlho:0,degola:1},1]];
export const PELES=['#f0c9a4','#e0a87e','#d99a73','#c4875a','#8f5a38','#5d3a28'],CABS=['#3a2620','#7a4526','#1f1a1a','#c98a3a','#8c8279'],SLOT=[['conj','Conjuntos'],['bando','Bando'],['arma','Espadas'],['cima','Camisas'],['sobre','Por cima'],['baixo','De baixo'],['cabeca','Cabeça'],['cinta','Cintura'],['enf','Enfeites'],['pes','Pés']];
