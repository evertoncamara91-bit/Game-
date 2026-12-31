# Servidor do Degola

`nucleo.mjs` tem todas as regras e não conhece empresa nenhuma. Só o encaixe muda: `cloudflare.mjs` ou `node.mjs`. Empresa nova = encaixe novo, o núcleo e o jogo ficam iguais.

## Cloudflare (jogo e servidor no mesmo endereço)
1. Painel > Workers & Pages > Create application > GitHub > repositório `Game-` > Deploy. A configuração está em `wrangler.jsonc`, na raiz do repositório: não precisa preencher nada.
2. Cada envio ao ramo `main` atualiza o jogo sozinho: só enviar o que passou nos testes.
3. Depois do primeiro envio: Settings > Variables and Secrets > segredo `CODIGO_DONO` (uma frase longa, só do dono). Sem ele ninguém vira dono.
4. O jogo aberto em `*.workers.dev` já acha o servidor sozinho. Em outro endereço, pôr a url em `fonte/servidor.json`, rodar `gera.py`, e pôr o endereço do jogo em `ORIGENS`.
5. O dono entra na conta e abre o jogo com `#dono` no fim do endereço: aparece o campo do código em Ajustes > Conta.

## Máquina alugada (qualquer empresa)
`npm install && PORTA=8080 BANCO=/dados/degola.db PASTA=../publica/public CODIGO_DONO=... ORIGENS=https://... node node.mjs`, atrás de um proxy com https (`ATRAS_DE_PROXY=1`). Cópia de segurança = copiar o arquivo do banco.
Limite deste encaixe: uma máquina só. O da Cloudflare já divide as salas e as contas sozinho.

## Mudar de empresa
1. Subir o servidor novo, vazio, com o mesmo `CODIGO_DONO`.
2. Pôr o mesmo `CODIGO_COPIA` (24 letras ou mais, segredo) nos dois e avisar os jogadores para sair: o que mudar durante a cópia pode ficar para trás.
3. `DE=https://antigo PARA=https://novo CODIGO_COPIA=... node copia.mjs`: leva contas, jogos salvos e mundo, e confere item por item.
4. Trocar a linha de `fonte/servidor.json` e tirar o `CODIGO_COPIA` dos dois. Sem ele a cópia não existe.

## Testes
`node teste.mjs node`, `node teste.mjs cloudflare` (44 cada), `node teste-copia.mjs` (mudança de um para o outro) e `../testes/servidor.py` (25, jogo com jogadores).
