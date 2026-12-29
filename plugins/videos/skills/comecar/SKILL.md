---
description: >-
  Primeiro passo para fazer vídeos verticais de boneco falante com o Claude Code. Confere o que o computador
  precisa ter (Python, Node.js, ffmpeg), diz como instalar o que falta sem instalar nada por conta própria, cria
  a pasta videos/ com a ficha do personagem e a lista de mundos já usados, e explica o caminho dos oito comandos.
  Com o argumento exemplo, copia o projeto de exemplo pronto para a pasta exemplo-video/, para rodar tudo sem
  gastar crédito. Use quando a pessoa acabou de instalar, não sabe por onde começar ou quer ver o exemplo.
  Gatilhos: "começar", "por onde começo", "acabei de instalar", "quero fazer um vídeo", "quero testar com o
  exemplo", "o que eu preciso instalar", "start", "getting started", "setup".
argument-hint: "[exemplo]"
allowed-tools: Read, Glob, Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/ambiente.py"), Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/novo_projeto.py" base), Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/novo_projeto.py" exemplo)
disallowed-tools: mcp__claude-in-chrome__*
---

# Começar

Objetivo: deixar a pasta da pessoa pronta para o primeiro vídeo e mostrar, em linguagem de quem nunca abriu um terminal, o que falta instalar e qual é o próximo comando.

## Quando usar

- Logo depois de instalar o plugin.
- A pessoa não sabe por onde começar, ou voltou depois de um tempo.
- Argumento `exemplo`: copiar o projeto de exemplo para `exemplo-video/` e rodar o caminho inteiro sem gastar crédito.

## Entradas

| o que | para quê | se faltar |
|---|---|---|
| a pasta onde o Claude Code está aberto | é nela que `videos/` é criada | se for a pasta do próprio plugin, o script recusa: peça para abrir o Claude Code em outra pasta |
| `videos/` já existente | não é sobrescrita | mostre o que já existe e o próximo comando |

## Passos

Rode cada script num comando só, sem juntar com `;`, `&&` ou `|` e sem `cd` antes. No Windows, se `python3` não existir, use `python`.

1. Rode `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/ambiente.py"`. Ele só lê e devolve uma lista de itens com `ok`, `obrigatorio` e `como_resolver`.
2. Mostre a lista numa tabela curta: item, tem ou falta, e o que fazer quando falta (o texto de `como_resolver`). Não instale nada. Se a pessoa pedir para você instalar, diga o comando e peça o sim antes de rodar.
3. Sem o argumento `exemplo`: rode `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/novo_projeto.py" base`. Ele cria `videos/mundos.md`, `videos/personagem/personagem.md` e a pasta `videos/personagem/fotos/`, e nunca sobrescreve o que já existe.
4. Com o argumento `exemplo`: rode `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/novo_projeto.py" exemplo`. Ele cria só a pasta `exemplo-video/`.
5. Diga se o plugin do ElevenLabs está disponível nesta sessão (ferramentas com nome começando por `mcp__plugin_elevenlabs_`). Ele é opcional: serve para gerar a voz e as imagens e gasta os créditos da conta da pessoa. Sem ele, a pessoa grava as falas no celular e o boneco é desenhado em código ou trazido pronto.
6. Mensagem final, nesta ordem: o que foi criado (a lista `criado` do script), o que falta instalar (só os itens obrigatórios que faltam), e o próximo comando.
   - Sem `exemplo`: "Próximo: `/videos:roteiro` com o assunto do vídeo."
   - Com `exemplo`: "Próximo: `/videos:montar exemplo`. Depois `/videos:finalizar exemplo`." Diga que o exemplo usa uma voz de bipes feita em código, para não gastar crédito, e que ela é trocada pela voz da pessoa no vídeo de verdade.
   - Termine no próximo comando. Não feche com pergunta, a não ser que falte um item obrigatório.

## O caminho dos oito comandos

| ordem | comando | o que sai |
|---|---|---|
| 1 | `/videos:comecar` | a pasta `videos/` e a lista do que falta instalar |
| 2 | `/videos:roteiro` | `videos/<nome>/roteiro.md` e `falas.py` |
| 3 | `/videos:personagem` | a ficha do boneco e as imagens dele, com as bocas |
| 4 | `/videos:vozes` | uma tomada por fala, no mesmo volume |
| 5 | `/videos:montar` | o vídeo em HTML, com 0 erros no verificador |
| 6 | `/videos:boca` | a boca abrindo e fechando no som de cada fala |
| 7 | `/videos:revisar` | `REVIEW.md` com o que foi medido e o que ninguém conferiu |
| 8 | `/videos:finalizar` | `pronto/<nome>.mp4`, no tamanho e no volume certos |

## Pronto quando

- A lista de itens do computador foi mostrada, com o que fazer em cada item que falta.
- Sem `exemplo`: `videos/mundos.md` e `videos/personagem/personagem.md` existem.
- Com `exemplo`: `exemplo-video/montar.py` existe.
- Nada fora de `videos/` ou de `exemplo-video/` foi criado.

## Saída

- Sem `exemplo`: `videos/mundos.md`, `videos/personagem/personagem.md`, `videos/personagem/fotos/`.
- Com `exemplo`: a pasta `exemplo-video/`.
- A mensagem final do passo 6.

## Guardrails

- Não instale programa, plugin ou skill sem a pessoa pedir e confirmar.
- Não peça senha, chave ou token pela conversa e não faça login em nada.
- Não sobrescreva arquivo que já existe.
- Não prometa alcance, seguidores ou venda, nem diga quanto tempo leva.
- Não diga que o vídeo sai sem a pessoa revisar: ela aprova o roteiro, ouve as falas e assiste ao arquivo final.

## Exemplo de pedido

- "acabei de instalar, por onde começo?"
- "/videos:comecar"
- "/videos:comecar exemplo"
