# Servidor do Degola

`nucleo.mjs` tem todas as regras e não conhece empresa nenhuma. Só o encaixe muda: `cloudflare.mjs` ou `node.mjs`. Empresa nova = encaixe novo, o núcleo e o jogo ficam iguais.

## Cloudflare (jogo e servidor no mesmo endereço)
1. Painel > Workers & Pages > Create > ligar o repositório `Game-`, ramo `main`.
2. Nome do projeto: `degola` (tem que ser igual ao do `wrangler.jsonc`). Pasta raiz: `servidor`. Comando de envio: `npx wrangler deploy`.
3. Depois do primeiro envio: Settings > Variables and Secrets > segredo `CODIGO_DONO` (uma frase longa, só do dono). Sem ele ninguém vira dono.
4. O jogo aberto em `*.workers.dev` já acha o servidor sozinho. Em outro endereço, pôr a url em `fonte/servidor.json`, rodar `gera.py`, e pôr o endereço do jogo em `ORIGENS`.
5. O dono entra na conta e abre o jogo com `#dono` no fim do endereço: aparece o campo do código em Ajustes > Conta.

## Máquina alugada (qualquer empresa)
`npm install && PORTA=8080 BANCO=/dados/degola.db PASTA=../publica/public CODIGO_DONO=... ORIGENS=https://... node node.mjs`, atrás de um proxy com https (`ATRAS_DE_PROXY=1`). Cópia de segurança = copiar o arquivo do banco.
Limite deste encaixe: uma máquina só. O da Cloudflare já divide as salas e as contas sozinho.

## Mudar de empresa
O jogo troca mudando uma linha (`fonte/servidor.json`). Os dados são pares chave/valor iguais nos dois encaixes, mas a ferramenta que copia tudo de um para o outro AINDA NÃO EXISTE: fazer antes de precisar mudar.

## Testes
`node teste.mjs node`, `node teste.mjs cloudflare` (44 cada) e `../testes/servidor.py` (25, jogo com jogadores).
