# Testes: o que cada um confere

Os números dos itens são os antigos do `CLAUDE.md`. Regra do dono escrita aqui vale igual.

## Testes
Uma vez: `cd testes && npm install` e `pip install playwright pillow`. Servidor na raiz: `python3 -m http.server 8771`.
- `testes/tudo.py`: 112 conferências, tem que dar todas.
- `testes/macaco.py 3`: toques ao acaso (o número muda a sequência); a lista "ruim" tem que sair vazia.
- `testes/frota.py`: 41 conferências da frota, do estaleiro e do navio inimigo ("dano recebido" é sorte: erra às vezes, repetir). `testes/macaco.py 1 mar`: toques ao acaso no mar.
- `testes/roleta.py`, `arsenal.py`, `pontaria.py`, `arm.py`: armas. `nav.py`, `mar.py`: navio. `vento.py`: velas, vento, maré.
- `testes/fisica.py`: 108 conferências de sólidos, flutuação, danos e das sete embarcações.
- `testes/nado.py`: 29 conferências do nado, do chapéu e dos bichos na água. `testes/pesca.py`: 27 da vara e da aba Criar de pesca.
- `testes/oficio.py`: 25 conferências de árvore, pedra, mina e ferramentas.
- `testes/fogo.py`: 42 conferências de fogueira, fogão, panela e pratos.
- `testes/igreja.py`: 52 da igreja, do roubo e das pessoas. `testes/tranca.py`: 45 da fechadura e dos baús, com dois dedos de verdade. `testes/clima.py`: 16. `testes/joquei.py`: 22 (o robô corre de verdade, demora uns 5 minutos).
- `testes/praia.py`: 21 de nascer na praia, mapa como item, foz dos riachos e "Encher o alforje" (antigo "Material de teste", `kitT` em nasce.js, primeiro item do alforje: completa tudo, dá $30.000, conserta e abastece o navio e libera a igreja de novo).
- `testes/lojas.py` 45, `casas.py` 35, `obra.py` 54, `fazenda.py` 22, `bordo.py` 33, `duelo.py` 23, `ilha.py` 33. `testes/revisa.py` 23: todo balcão e porta se alcança andando, ninguém dentro de parede, peso do quadro na cidade.
- `testes/arromba.py`: 28, quem está perto vê a pessoa abrindo porta, baú e cofre.
- `testes/atos.py`: 51 da gente nova, dos movimentos, pulo, escada, corda, soco e náufrago.
- `testes/relacao.py`: 75 da relação de 29/12.
- `testes/amigos.py`: 40 do caderno de amigos, com dois jogadores (aceita a pasta das fotos).
- `testes/giz.py`: 9 conferências do giz de cera. O robô desenha devagar (meio segundo por quadro).
- `testes/mapa.py`: 9 conferências do mapa.
- `testes/menus.py`: 12, nenhum menu abre espremido. Em 30/12/2026 uma classe `.cp` criada no criador espremeu todos (`.cp` é o miolo do `#pn`): antes de criar classe nova no `papel.css`, conferir se o nome já existe.
- `testes/imagem.py`: 21 conferências dos níveis da imagem.
- `testes/some.py 80 3 /tmp`: compara fotos com e sem o corte do que não se vê, em lugares ao acaso; tem que dar "com diferença 0".
- `testes/pt.py cenas.json saida.jpg`: fotos do jogo. `testes/vm.py`: fotos de modelos.
O robô acha alvo com mira perfeita, então não prova sensação de jogo.
- Pegadas: `testes/pegadas.py` (três jogadores).
- Bolsa, sacos e menu novo: `testes/bolsa.py` (25, dois jogadores). Nos outros testes `ACHA` (em `pt.py`) tira o limite da bolsa e acha o botão pelo nome antigo na ficha.
- `testes/empunho.py [foto.jpg]`: 22 do corpo armado, com dois jogadores. Não rodar `junto`, `mesmo` e `empunho` ao mesmo tempo: usam o mesmo correio e a mesma sala, e um atrapalha o outro.
- `testes/vejo.py`: 13 do que o OUTRO jogador vê de quem está armado (andar, lado, trás, correr, coice, recarga, golpes, guardar).
- `testes/som.py`: 5 dos volumes e das poças.
- `testes/cais.py`: 22 de sair do cais. `testes/prosa.py`: 12 das conversas e do passeio do padre com a freira.
- `testes/firme.py`: 13 do chão firme (forçar parede pulando, telhado, gente, pedras, árvores, farol, PC igual ao celular). Rodar sempre que mexer em andar, pular, casa ou pedra. `solido.py` tem 12 falhas antigas de arma longa contra o corpo, de antes disso, e `relacao.py` uma (batendo e andando).
- `testes/caminho.py`: 17 do cavalo ao apito, moradores desviando e iguais para dois jogadores. Rodar ao mexer em barreira, casa, ponte ou gente que anda.
- `testes/fiscal.py`: 8 do dinheiro e itens conferidos no servidor. **Mudou preço ou criou item: `python3 testes/fiscal.py grava`** (atualiza `servidor/precos.mjs`).
- `testes/google.py [foto.png]`: 9 do jogo montado como vai para os jogadores (travas do navegador, entrada com Google de mentira, modo Deus fechado).
- `testes/sfx.py`: 12 das gravações (abrem, altura, passos, dois jogadores).
- `testes/mergulho.py`: 15 do mergulho de cabeça e da queda da beira. Rodar ao mexer em pulo, queda, nado ou mastro.
- `testes/servidor.py [foto.jpg]`: 25 do servidor próprio (conta, mar aberto, rascunho, publicar, física da peça para os dois, queda e volta). Sobe o servidor sozinho; antes, `npm install` em `servidor/`. As linhas de WebSocket recusado são da queda de propósito.
- `tripula.py` (26): furos, água, mastro no mar, âncora, marujos; dois jogadores. `pirata.py` (17): vida de pirata; dois jogadores.
