---
description: >-
  Revisa o vídeo com medida, não com opinião: roda o verificador do HyperFrames, tira quadros e uma folha de
  contato, mede duração, volume e pico do arquivo final, confere a boca em tiras de quadros e as falas por
  transcrição, e grava tudo em REVIEW.md, incluindo o que ninguém conferiu. Use quando a pessoa pedir "revisa o
  vídeo", "confere o vídeo", "está pronto para postar?", "folha de contato", "mede o volume", "checklist do
  vídeo", "review", "quality check". Só lê e mede: não muda a cena, não gasta crédito e não aprova no lugar
  da pessoa.
argument-hint: "<nome-do-video | exemplo>"
allowed-tools: Read, Glob, Grep, Edit(videos/**), Edit(exemplo-video/revisao/**), Bash(npx --yes hyperframes@0.10.15 check *), Bash(npx --yes hyperframes@0.10.15 snapshot *), Bash(python3 videos/*/ferramentas/folha_de_contato.py *), Bash(python3 exemplo-video/ferramentas/folha_de_contato.py *), Bash(python3 videos/*/ferramentas/medir.py *), Bash(python3 exemplo-video/ferramentas/medir.py *), Bash(python3 videos/*/ferramentas/tira_da_boca.py *), Bash(python3 exemplo-video/ferramentas/tira_da_boca.py *), Bash(ffprobe *)
disallowed-tools: mcp__claude-in-chrome__*, mcp__plugin_elevenlabs_elevenlabs__agents_*, mcp__plugin_elevenlabs_elevenlabs__workspace_*, mcp__plugin_elevenlabs_elevenlabs__creative_generate_*, mcp__plugin_elevenlabs_elevenlabs__creative_edit_image
---

# Revisar

Objetivo: um `REVIEW.md` que diz, com número, o que foi conferido neste vídeo e, com a mesma clareza, o que não foi.

## Quando usar

- Antes de `/videos:finalizar`, para achar o que corrigir (usa quadros tirados do HTML).
- Depois de `/videos:finalizar`, para medir o arquivo que vai ser postado.

## Qual é a pasta

`exemplo` → `exemplo-video/`. `<nome>` → `videos/<nome>/`. Abaixo, `<pasta>` é essa pasta.

## Entradas

| o que | para quê | se faltar |
|---|---|---|
| `<pasta>/index.html` | o vídeo montado | rode `/videos:montar` |
| `<pasta>/pronto/*.mp4` | o arquivo final | revise pelos quadros e diga que as medidas do arquivo ficaram para depois |
| `<pasta>/roteiro.md` e `falas.py` | comparar com o que foi feito | siga sem a comparação e anote |
| `videos/mundos.md` | conferir que o mundo não repete | anote que não foi conferido |

## Passos

Rode um comando por vez, sem `cd` antes e sem juntar com `;`, `&&` ou `|`. Escreva os caminhos a partir da pasta onde o Claude Code está aberto (por exemplo `python3 exemplo-video/montar.py`), nunca o caminho completo do computador.

1. **Verificador.** `npx --yes hyperframes@0.10.15 check <pasta> --json --safe-zone reels`. Anote erros, avisos e quais avisos são. Com erro, pare e mande para `/videos:montar`.
2. **Quadros.** Sem arquivo final: `npx --yes hyperframes@0.10.15 snapshot <pasta> --frames 12 --output <pasta>/revisao/quadros`. Com arquivo final: `python3 <pasta>/ferramentas/folha_de_contato.py <pasta>/pronto/<arquivo>.mp4 <pasta>/revisao/folha.jpg --quadros 12`. Para um trecho, use `--inicio` e `--fim` em segundos (o fechamento merece uma folha só dele).
3. **Olhe cada quadro** e responda, um por um:
   - O boneco está no quadro?
   - A parte de baixo está preenchida? Tem algo para ler nos 300 px de baixo?
   - A legenda está na faixa (y 1120 a 1320), inteira e legível sobre o fundo?
   - Algum cartão cobre o rosto ou a legenda?
   - O menor texto tem 30 px ou mais?
   - O último quadro mostra a entrega?
4. **Medidas do arquivo final.** `python3 <pasta>/ferramentas/medir.py <pasta>/pronto/<arquivo>.mp4`. Anote tamanho, quadros por segundo, duração, volume em LUFS (alvo: de -15 a -13) e pico em dBTP (alvo: -1,5 ou menos).
5. **Boca.** Para pelo menos duas falas, corte a tira (`tira_da_boca.py`, como em `/videos:boca`), abra e compare as letras com as bocas. Anote as falas conferidas.
6. **Falas.** Se houver um transcritor (o comando `whisper` ou `whisper-cli`, ou a transcrição do plugin do ElevenLabs, que gasta crédito e pede o sim), transcreva o áudio e compare com `falas.py`. Anote o que saiu diferente. Sem transcritor, anote "não conferido".
7. **Roteiro.** Compare o que está na tela com `roteiro.md` e anote o que mudou.
8. **Grave `<pasta>/REVIEW.md`** pelo molde: uma seção por rodada, a mais nova em cima, com a data de hoje. Marque na lista de regras só o que você viu. Em "Não verificado", escreva sempre o que nenhuma medida cobre: ninguém ouviu o áudio, ninguém assistiu em velocidade normal no celular.
9. **Registre o mundo.** Se o vídeo é novo, acrescente a linha dele em `videos/mundos.md` (cenário, material, cores, como abre). No `exemplo`, não registre.
10. Mensagem final: os números, o que não passou (com o comando que corrige), o que não foi verificado e o pedido: "Assista ao arquivo no celular, com som, antes de postar."

## Pronto quando

- `REVIEW.md` tem a rodada de hoje com todos os campos de "Medido" preenchidos ou marcados como não medidos.
- Todo quadro da folha foi olhado.
- A seção "Não verificado" não está vazia.
- `videos/mundos.md` tem a linha do vídeo (fora do exemplo).

## Saída

- `<pasta>/REVIEW.md`.
- `<pasta>/revisao/folha.jpg` ou `<pasta>/revisao/quadros/`, e as tiras da boca.
- Linha nova em `videos/mundos.md`.
- Mensagem final do passo 10.

## Guardrails

- Só lê e mede. Achou problema: diga qual comando corrige, não corrija aqui.
- Não escreva "aprovado". Quem aprova é a pessoa, depois de assistir e ouvir.
- Não esconda aviso do verificador: liste os que ficaram e o motivo.
- Número que você não mediu não entra no `REVIEW.md`.
- Não gaste crédito sem o sim e não publique nada.

## Exemplo de pedido

- "/videos:revisar exemplo"
- "/videos:revisar cliente-das-22h"
- "o vídeo está pronto para postar?"
