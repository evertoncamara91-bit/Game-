# Degola: leia antes de mexer

(Até 30/12/2026 o jogo se chamava Maré Brava. O nome novo é do dono: **DEGOLA**, com a frase "Perca tudo, menos a cabeça." As chaves de salvamento `mare_*`, o repositório e o projeto no Vercel continuam com o nome antigo de propósito: trocar apagaria o jogo salvo de todo mundo.)

Jogo pirata 3D de mundo aberto no navegador, SEMPRE multiplayer. O dono joga pelo iPhone (deitado) e tem PC. É pessoal, não será vendido.

## Como falar com o dono
- Português do Brasil, resposta curta, sem termo técnico, no máximo uma pergunta no fim.
- Dizer "criei/atualizei o artifact", nunca "publiquei". Não repetir link já dado.
- Só dizer que funciona depois de testar. O que só o iPhone mostra (fluidez, sensação), avisar que falta testar.

## Decisões do dono
- **TUDO É MULTIPLAYER (30/12/2026).** O jogo não é modo história: é um mundo online que tem histórias dentro, no espírito de um GTA online. Coisa nova já nasce sincronizada: quem está na sala vê a mesma coisa, na mesma hora, no mesmo lugar. Antes de dar algo por pronto, responder: quem manda nisso (o chefe da sala, o dono do navio, cada um)? o que passa pela rede? o que vê quem entra no meio? E testar com dois jogadores (como `testes/mesmo.py`). O que só dá para fazer sozinho por enquanto tem que ser dito ao dono. Quando ele diz "V-Sync", é essa sincronia.
- 3D low poly bonito, câmera atrás do personagem. Pixel art foi testada e recusada.
- Visual do jogo (28/12/2026): desenho de giz de cera em papel, no mundo, nos menus e na abertura. É o padrão. Desde 31/12/2026 não há escolha: sempre giz e sempre economia de bateria (o antigo só com `#debug`).
- Tela com poucos botões grandes, pouco texto, peças de papel e giz (madeira e couro saíram).
- O controle da esquerda é o "guia do personagem": no centro para, mais longe anda mais rápido, com o círculo de limite.
- Mundo aberto (29/12/2026): SEM quadro de tarefa em cima, sem seta e sem marca de destino no mundo. Não trazer de volta. A hora do jogo aparece escrita ao lado do dinheiro (`#hora`). A lista `META` só corre calada.
- Roda no navegador, sem instalar. Unity fica para decidir na etapa online.
- O jogo precisa continuar leve no celular e sem funções confusas.
- Mapa futuro: uma ilha grande, da praia e porto até mangue, mata, campo (rancho), serra com vila e montanha com neve, mais ilhas pequenas.
- Imagens de referência de outros artistas servem de clima. Navio e armas têm desenho próprio, não cópia.
- Barrel Horse Game (haras): o dono decidiu esquecer em 26/12/2026. Não propor, não trazer nada dele. Os arquivos antigos ficam onde estão.
- Lida (fazenda): é a origem deste jogo e já está todo aqui dentro. O artifact antigo do Lida não se mexe.
- A pista dos três tambores SAIU em 01/01/2027, a pedido do dono (não existia na época). Não trazer de volta. O terreno ficou livre.
- Época (01/01/2027): pirataria de 1650 a 1730. Não haverá caça à baleia. Vida na costa e no interior, com as anotações dele: https://claude.ai/artifact/GGhcRRDMWSsRubsaE6SKcM
- Ainda sem resposta: se o mar é o principal e o campo vira trabalho em terra.

## Economia de trabalho (31/12/2026, pedido do dono)
- **Ler pouco:** este arquivo e só a nota do assunto (tabela abaixo). Não ler `index.html`, `fonte/base.html` nem os `.json` inteiros: procurar com `grep` e abrir só o trecho.
- **Testar o que mudou:** rodar o teste do assunto, mais `testes/mesmo.py` ou `junto.py` se passa pela rede. Se mexeu em coisa que muitos usam (`gera.py` em trecho comum, andar, câmera, salvar, `corpo.js`, `giz.js`), rodar também `testes/tudo.py`.
- **Bateria completa** (`tudo.py`, `macaco.py`, `junto.py`, `mesmo.py` e os assuntos mexidos): antes de trocar a `VERSAO` dos amigos ou quando ele pedir.
- **Teste que falhou:** consertar e repetir só ele, não todos.
- **Lote:** juntar os ajustes do mesmo pedido, montar o `index.html` uma vez no fim, testar, enviar ao GitHub e atualizar o artifact uma vez. Trabalho longo: enviar também a cada parte pronta e testada, para nada se perder.
- **Visual novo ou refeito:** mostrar uma imagem e esperar o sim antes de mexer no jogo. Ajuste pequeno e claro: fazer direto.
- **Fotos:** poucas e pequenas, só do que mudou.
- **Fim do assunto:** anotar o que ficou pendente e sugerir um chat novo para o próximo assunto.
- **Nota nova:** vai na nota do assunto, curta. Aqui só entra regra que vale para o jogo todo.

## Ao criar qualquer coisa nova
- Online desde o começo (primeira decisão do dono, acima). Recado de rede: não usar os campos `n`, `c`, `i`, `pra`.
- Botão novo: dar tecla e escrever em `AJP` (`pc.js`). Lista comprida: `barraR`. Peça de tela: usar as variáveis de papel (`visual.md`).
- Coisa que se mexe sem toque: entra em `vivoB` (`bateria.js`). Modelo que barra o personagem: `SOLK`. Coisa repetida: mudar por `poeI`.
- Lugar fixo novo: `FIX`; lote novo: `RET` (senão o relevo passa por cima). Casa nova que abrir: `achaMp`.
- Sem brilho na tela. Sem cachorro. Roupa de pirata só com a profissão. Nenhum texto do jogo fala de trancar a embarcação.

## Notas por assunto (abrir só a que precisar)
| Vai mexer em | Leia |
|---|---|
| Terreno, clima, mapa, nascer, riachos, jóquei | `notas/mundo.md` |
| Imagem, giz, telas, modelos 3D, peso, bateria, abertura | `notas/visual.md` |
| Navios, física da água, canhão, a bordo, frota | `notas/mar.md` |
| Corpo, movimentos, nado, luta, roupas, criador | `notas/gente.md` |
| Pesca, ofício, fogo, igreja, lojas, casas, ilha, trancas, baús | `notas/lugares.md` |
| Jogar junto, mesmo mundo, páreo, Vercel, teclas do PC | `notas/online.md` |
| Qual teste rodar | `notas/testes.md` |

## Onde está o quê
- **No ar:** `degola.jogodegola.workers.dev`. Cada envio ao ramo `main` vai sozinho para os jogadores em 2 minutos: só enviar o que passou nos testes (`notas/online.md`).
- Este repositório: `evertoncamara91-bit/Game-`, ramo `main`. É a fonte oficial: ao terminar um lote testado, enviar para cá e atualizar o artifact.
- Artifact do jogo: slug `eab356e4-ef73-4933-bbfb-947c500e0d6b` (arquivos `index.html`, `modelos.json`, `movimentos.json`, `arte.json`, `sons.json`, `mapa.webp` e a pasta `abre/`).
- Lista do que fazer: https://claude.ai/artifact/PzYVc9Xpy8hMCPLXFjJPDg (única lista; marcar lá o que terminar e passar para "Já pronto").

- Ideias só guardadas, fora do jogo: `IDEIAS.md`.

## Como o jogo é montado
`index.html` é GERADO. Não editar à mão.
1. `fonte/base.html`: o Lida v14, intocado.
2. `fonte/gera.py`: trocas exatas sobre a base (`rep(antigo, novo, vezes)` para com erro se a contagem não bater) e junta os arquivos .js abaixo.
3. `fonte/porto.js`: cidade, cais, mar, navio, canhões, golpes de arma branca.
4. `fonte/arsenal.js`: roleta, limite de armas, desgaste, idade da munição, ajuda da mira, balcão do armeiro.
5. `fonte/mar.js`: velas, vento, maré, ondas, correnteza, riscos na água e no ar, setas do vento no guia.
6. `fonte/frota.js`: embarcações do jogador (`S.fr`), porão, avaria, água, reparo, balas, estaleiro, licenças.
7. `fonte/inimigo.js`: navio inimigo, dano por bala, rendição dos dois lados.
18. Projeto só no papel, ler antes de fazer cada parte (o dono edita): Black Flag e equipamentos https://claude.ai/artifact/1L3qzphoKHzMgZv5kJRJ1X ; lojas, casas e fazenda https://claude.ai/artifact/1omtaNuKwd7UW4XWMWLyUg ; economia com preços testados https://claude.ai/artifact/CxEdnVguJkeFKpgwFzuhQq .
45. Roteiro de teste: SAIU do jogo em 31/12/2026 a pedido do dono (`ROTON=false` em `fonte/roteiro.js`). Não trazer de volta.
Antes de criar nome novo em um arquivo destes, conferir se já existe no `index.html`: tudo é um módulo só.

Ordem: `python3 fonte/arte/porto.py` e `python3 fonte/arte/frota.py --semcavalo` (só se mudou modelo; precisa de `pip install bpy`), depois `node fonte/arte/dieta.mjs`, depois `python3 -W ignore fonte/gera.py`, depois `node --check /tmp/chkp.mjs`.
`fonte/arte/modelos.py` e `novos.py` são do Lida. `porto.py` usa funções do primeiro. Os caminhos antigos neles não importam: não rodar direto.

## Nomes que mais aparecem no código
- `S`: tudo que é salvo (chave `mare_v1`). `S.eu`, `S.cav`, `S.nav` posições; `S.bordo` quando está no navio; `S.inv` inventário.
- `S.arm`: `tem` (corpo), `moc` (mochila), `bau` (guardadas no armeiro), `sel` (atual), `p` (balas na arma), `d` (estado 0 a 100), `q` e `pq` (idade da munição, 1 = nova).
- `MI`: mira e luta. `NAU`: física do navio. `ARMA`/`BRANCA`: tabela das armas. `alt(x,z)`: altura do chão. `mod(nome,pai)`: põe um modelo.
- Mundo: terra de -200 a 200, mar ao sul até z=440.
- `#debug` no fim do endereço libera `window.__g`; `window.__para=true` e `__g.quadro(dt)` avançam o jogo à mão.

## Números combinados
- Armas de fogo (01/01/2027): pistola, bacamarte, mosquete e mosquete longo, um tiro cada. Sem revólver, sem cartucho, sem luneta. Por dentro os nomes continuam `revolver`, `espingarda`, `carabina`, `precisao` (trocar apagaria arma de quem joga).
- Levar: 1 grande nas costas (nenhuma na mochila), 3 pequenas na cintura (até 3 pistolas), 3 na mochila. O que sobra fica no armeiro.
- Munição comprada é nova, a de bandido é velha, e envelhece por dia. Velha: alcance, força e precisão menores, e às vezes falha.
- Ajuda da mira: leve de fábrica, só perto do alvo, nunca contra o dedo. Ajuste na roleta.
- A cavalo a precisão piora com a velocidade.

## Próximo da fila
Falta das páginas: mapa grande (tamanho ainda sem resposta do dono), carroceiros e navios mercantes, contrabando com tempo e vela negra, negócio próprio, fogo de bordo, músicas (ele manda os arquivos), limite de peso para carregar, online. Também: laço e pistola.
