// Nome, para quem, onde veste, tintas da época e uma linha de história
const N={cru:'#f1e7d0',giz:'#fbf6ea',nog:'#7a4f30',nogE:'#543522',azul:'#4a6f94',azulE:'#345272',ruiva:'#b2402f',ruivaE:'#872e22',ocre:'#c9973f',ocreE:'#9a6f2a',musgo:'#74824a',musgoE:'#566234',cinza:'#8b8c86',cinzaE:'#66675f',preto:'#3a3634',pretoE:'#282523',areia:'#d8c79c',areiaE:'#b9a676',palha:'#e9c777',palhaE:'#cfa24e',rosa:'#c98577',couro:'#94592f',couroE:'#6d3f20'};
const c=(base,det,o={})=>({base,det,sombra:o.s||det,...o}),PANO=[c(N.nog,N.nogE),c(N.azul,N.azulE),c(N.ruiva,N.ruivaE),c(N.musgo,N.musgoE),c(N.ocre,N.ocreE),c(N.cinza,N.cinzaE),c(N.preto,N.pretoE)],LINHO=[c(N.cru,'#d9cbb0',{s:'#cdbfa3',linho:N.giz}),c('#e2d3b2','#c7b48c',{s:'#b7a57f',linho:N.cru}),c('#c9d3da','#a7b5bf',{s:'#96a4ae',linho:N.giz}),c('#e6c9b4','#cba78f',{s:'#b5937d',linho:N.giz})],PE=[c(N.couro,N.couroE,{laco:N.ruiva}),c(N.nogE,'#3a2417',{laco:N.cru}),c(N.preto,N.pretoE,{laco:N.cru})],ch=(b,s,f)=>({base:b,sombra:s,det:s,faixa:f});
const l2=(a,b,f)=>c(a,b,{faixa:f||a,linho:N.giz});
export const CAT={
camisa:['Camisa de linho','hm','cima',LINHO,'A peça de todo mundo. Larga, franzida no punho, sem renda, enfiada no calção.'],
camisaX:['Camisa xadrez','hm','cima',[l2(N.cru,'#9fb3c4'),l2(N.cru,'#cf9a86'),l2(N.cru,'#b9a676'),l2(N.cru,'#9caa84')],'Camisa de quem trabalha: xadrez miúdo ou listra, com a manga arregaçada.'],
camisola:['Camisa de baixo','m','cima',LINHO,'A primeira peça da mulher: linho solto, manga até o cotovelo com babado.'],
bata:['Bata de ombro','m','cima',LINHO,'Blusa branca de gola larga e manga bufante, das ruas do Brasil colonial.'],
colete:['Colete comprido','h','sobre',PANO.map(p=>({...p,sombra:p.base})),'Vai por cima da camisa e desce até a coxa, com abas de bolso e muitos botões.'],
jaqueta:['Jaqueta curta','h','sobre',PANO,'O casaco do homem comum: só até a cintura, fácil de trabalhar.'],
casaca:['Casaca de lã','h','sobre',PANO.map(p=>({...p,sombra:'#c4b186'})),'Lã lisa até o joelho, punho grande virado. De quem tem um pouco mais.'],
corpete:['Corpete de amarrar','m','sobre',PANO.map(p=>({...p,linho:N.giz})),'De alça, justo e amarrado na frente, por cima da camisa de baixo.'],
jaquetaF:['Jaqueta de abas','m','sobre',PANO.map((p,i)=>({...p,laco:i===2?N.cru:N.ruiva})),'Justa em cima e aberta no quadril, fechada com laços.'],
calcao:['Calção no joelho','hm','baixo',PANO,'O calção preso embaixo do joelho, com meia comprida.'],
larga:['Calça larga curta','h','baixo',[PANO[1],PANO[0],c(N.areia,N.areiaE),PANO[5]],'De porto e de barco: larga, curta e fresca, para não prender o passo.'],
comprida:['Calça de lona','hm','baixo',[c(N.areia,N.areiaE),PANO[1],PANO[0],PANO[5]],'Comprida e com a barra dobrada, de serviço pesado.'],
saia:['Saia de pregas','m','baixo',PANO,'Até o meio da canela, sempre com o sapato aparecendo.'],
saiaDupla:['Saia dupla','m','baixo',[c(N.musgo,N.ocre),c(N.azul,N.areia),c(N.ruiva,N.cinza),c(N.nog,N.areia)],'Duas saias: a de cima fica arrepanhada para trás e mostra a de baixo.'],
saiaRodada:['Saia rodada','m','baixo',[c(N.ruiva,N.ocre,{linho:N.giz}),c(N.giz,N.azul,{linho:N.giz}),c(N.ocre,N.nog,{linho:N.giz}),c(N.azul,N.cru,{linho:N.giz})],'Muito pano e barra colorida, da Bahia colonial.'],
feltro:['Chapéu de feltro','hm','cabeca',[ch(N.nogE,'#3a2417',N.ruiva),ch(N.preto,N.pretoE,N.nog),ch(N.cinza,N.cinzaE,N.preto)],'Redondo e de aba reta. O de três pontas era raro entre gente comum.'],
palha:['Palha com laço','hm','cabeca',[N.ruiva,N.azul,N.musgo,N.preto].map(f=>({base:N.palha,trama:N.palhaE,sombra:N.palhaE,det:N.palhaE,faixa:f})),'Palha trançada com fita larga e laço atrás.'],
palhaLarga:['Palha de aba larga','m','cabeca',[N.azul,N.ruiva,N.cru,N.musgo].map(f=>({base:N.palha,trama:N.palhaE,sombra:N.palhaE,det:N.palhaE,faixa:f})),'Aba bem larga e copa baixa, presa no queixo. Para o sol do campo.'],
gorro:['Gorro de lã','hm','cabeca',[c(N.ruiva,N.ruivaE),c(N.azul,N.azulE),c(N.musgo,N.musgoE),c(N.cinza,N.cinzaE)],'Tricô com a barra dobrada, de quem passa frio no porto.'],
toucaH:['Barrete de linho','h','cabeca',LINHO,'O homem usava em casa e na oficina.'],
touca:['Touca de linho','m','cabeca',LINHO.map((p,i)=>({...p,faixa:[N.ruiva,N.nog,N.azul,N.ruiva][i]})),'Cobre o cabelo todo, com babado em volta do rosto.'],
lencoCab:['Lenço na cabeça','hm','cabeca',[c(N.ruiva,N.cru),c(N.azul,N.cru),c(N.cru,N.ruiva),c(N.ocre,N.nog)],'O jeito mais simples de cobrir a cabeça.'],
turbante:['Turbante','m','cabeca',[c(N.giz,'#e6d9ba',{s:'#c9bb9c'}),c(N.ocre,N.ruiva,{s:N.ocreE}),c(N.azul,N.cru,{s:N.azulE})],'Pano enrolado alto, das mulheres da Bahia colonial.'],
sapato:['Sapato de fivela','hm','pes',PE,'Couro, língua alta, salto baixo e fivela de latão.'],
sapatoLaco:['Sapato de amarrar','hm','pes',PE,'O mais comum: duas tiras amarradas em cima do pé.'],
chinela:['Chinela','m','pes',[...PE,c(N.ruiva,N.ocre)],'Aberta atrás, com saltinho.'],
bota:['Bota de trabalho','hm','pes',PE.map(p=>({...p,linho:N.areia})),'De montar e de roça. Na cidade quase ninguém usava.'],
avental:['Avental xadrez','m','extra',[l2(N.cru,'#9fb3c4',N.cru),l2(N.cru,'#cf9a86',N.cru),l2(N.giz,N.cru,N.giz)],'Quase toda mulher que trabalhava usava um.'],
aventalCouro:['Avental de couro','h','extra',[c(N.couro,N.couroE,{faixa:N.nogE}),c(N.nogE,'#3a2417',{faixa:N.couro})],'Este pode esperar as profissões: ferreiro, carpinteiro.'],
lencoPesc:['Lenço de pescoço','hm','extra',[c(N.ruiva,N.ruivaE),c(N.azul,N.azulE),c(N.cru,'#d9cbb0'),c(N.ocre,N.ocreE)],'Enrolado e com nó, no lugar da gravata de renda.'],
lencoCruz:['Lenço cruzado','m','extra',[c(N.cru,N.ruiva),c(N.cru,N.azul),c(N.ocre,N.nog)],'Cobre os ombros e cruza na frente.'],
pano:['Pano da costa','m','extra',[c(N.azul,N.giz,{linho:N.giz}),c(N.ruiva,N.giz,{linho:N.giz}),c(N.nog,N.ocre,{linho:N.cru})],'Pano listrado jogado em um ombro só.'],
oculos:['Óculos de nariz','hm','extra',[c('#2c2826','#2c2826'),c(N.nogE,N.nogE),c(N.ocre,N.ocre)],'Dois aros grossos presos no nariz. Haste atrás da orelha veio depois.']};
// conjuntos de gente comum: [nome, sexo, cabelo, barba, pele, {peça: tinta}]
export const CONJ=[
['Moça do porto','m',8,0,2,{camisola:0,corpete:1,saia:2,chinela:0}],
['Moço do porto','h',2,0,1,{camisaX:0,larga:0,gorro:0,sapatoLaco:0}],
['Feirante','m',10,0,3,{camisola:0,corpete:0,saia:1,avental:0,lencoCruz:0,palhaLarga:0,sapatoLaco:0}],
['Homem da vila','h',1,2,2,{camisa:0,colete:4,calcao:1,feltro:0,sapato:1}],
['Baiana','m',10,0,5,{bata:0,saiaRodada:0,pano:0,turbante:0,chinela:3}],
['Homem do campo','h',4,4,3,{camisa:1,calcao:0,palha:0,lencoPesc:0,bota:0}],
['Dona de casa','m',6,0,0,{camisola:0,jaquetaF:3,saiaDupla:0,touca:0,sapato:0}],
['De posses','h',7,0,0,{camisa:0,colete:4,casaca:3,calcao:0,feltro:1,sapato:2}],
['Trabalhador','h',3,5,4,{camisa:0,jaqueta:1,comprida:0,toucaH:0,lencoPesc:3,sapatoLaco:1}],
['Moça da roça','m',9,0,1,{camisa:1,saia:3,palha:0,sapatoLaco:1}],
['Ajudante','m',5,0,4,{camisaX:1,comprida:1,lencoCab:0,bota:0}],
['Aprendiz','h',5,0,5,{camisaX:2,calcao:5,oculos:0,sapatoLaco:0}]];
export const PELES=['#f0c9a4','#e0a87e','#d99a73','#c4875a','#8f5a38','#5d3a28'],CABS=['#3a2620','#7a4526','#1f1a1a','#c98a3a','#8c8279'],SLOT=[['conj','Conjuntos'],['cima','Camisas'],['sobre','Por cima'],['baixo','De baixo'],['cabeca','Cabeça'],['pes','Pés'],['extra','Extras']];
