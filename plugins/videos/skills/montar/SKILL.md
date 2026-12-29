---
description: >-
  Monta o vídeo em HTML a partir das falas gravadas: escreve o gerador montar.py do vídeo (cenário, boneco,
  cartões, câmera, legendas e sons, tudo posicionado pelo tempo de cada palavra), roda o gerador e roda o
  verificador do HyperFrames até dar 0 erros, seguindo as regras de tela (personagem sempre na tela, parte de
  baixo preenchida, legenda na faixa segura, texto de 30 px ou mais). Use quando a pessoa pedir "monta o vídeo",
  "gera o vídeo", "monta as cenas", "roda o montar", "corrige o erro do check", "muda a cena", "ajusta a
  legenda", "build the video", "hyperframes". Com exemplo, monta o projeto de exemplo sem reescrever nada.
argument-hint: "<nome-do-video | exemplo>"
allowed-tools: Read, Glob, Grep, Edit(videos/**), Edit(exemplo-video/**), Bash(python3 videos/*/montar.py), Bash(python3 exemplo-video/montar.py), Bash(npx --yes hyperframes@0.10.15 check *), Bash(npx --yes hyperframes@0.10.15 snapshot *), Bash(ffprobe *)
disallowed-tools: mcp__claude-in-chrome__*, mcp__plugin_elevenlabs_elevenlabs__*
---

# Montar

Objetivo: `index.html` e `compositions/` gerados pelo `montar.py`, com o verificador em 0 erros e os quadros olhados.

## Quando usar

- Depois de `/videos:vozes`, com um `vNN.mp3` para cada fala.
- Para mudar qualquer coisa que aparece na tela: mude o `montar.py` e rode de novo.
- Com `exemplo`: montar o projeto de exemplo (pasta `exemplo-video/`).

## Qual é a pasta

- `exemplo` → `exemplo-video/`.
- `<nome>` → `videos/<nome>/`.
- Sem argumento: se só existe um vídeo em `videos/`, use esse; senão pergunte.

Abaixo, `<pasta>` é essa pasta.

## Entradas

| o que | para quê | se faltar |
|---|---|---|
| `<pasta>/falas.py` e `<pasta>/roteiro.md` | as falas e o que aparece em cada uma | rode `/videos:roteiro` |
| `<pasta>/assets/audio/vNN.mp3` | o relógio do vídeo | rode `/videos:vozes` |
| `<pasta>/assets/audio/fNN.json` | o tempo de cada palavra | sem eles o gerador estima e avisa |
| `<pasta>/assets/img/` | as imagens do boneco | sem elas o gerador desenha um boneco provisório |
| `videos/mundos.md` | não repetir cenário | rode `/videos:comecar` |

## Passos

Rode um comando por vez, sem `cd` antes e sem juntar com `;`, `&&` ou `|`. Escreva os caminhos a partir da pasta onde o Claude Code está aberto (por exemplo `python3 exemplo-video/montar.py`), nunca o caminho completo do computador.

1. Se as skills do HyperFrames estão instaladas, leia a skill `hyperframes` antes de escrever cena. Sem elas, siga o contrato do passo 3.
2. Leia `<pasta>/montar.py` inteiro, o roteiro e as falas. No `exemplo`, não reescreva: pule para o passo 5.
3. Escreva o vídeo no `montar.py`. Nunca edite o HTML gerado: ele é apagado a cada rodada.
   - **Seção 1, relógio.** Não mude a conta. Ajuste só `ANTES` (silêncio antes de uma fala) e `RABO` (quanto o último quadro fica parado, 2 s ou mais).
   - **Seção 2, batidas.** Um nome para cada momento, sempre preso a uma palavra: `CARTAO = w(3, 2)` é o começo da terceira palavra da fala 3. Nada de número de segundo escrito à mão.
   - **Seção 4, a cena.** O mundo deste vídeo, novo. O contrato do HyperFrames: cada arquivo de cena vai dentro de `<template>`, com o estilo preso em `#root`; a linha do tempo é registrada em `window.__timelines["<id>"]`; o `index.html` da raiz só tem os anfitriões de cena e os `<audio>`; elemento com hora de entrar e sair leva `class="clip"`; fonte só pelo nome (Nunito, Oswald, Inter, Montserrat, Space Mono); o que sai da tela de propósito leva `data-layout-allow-overflow`. As funções `cena`, `host`, `som` e `boca` já fazem isso.
   - **Seção 5, legendas.** Até 3 palavras por vez, uma em cor, dentro da faixa de y 1120 a 1320.
   - **Seção 6, sons.** Um som por ação, a música baixa (volume perto de 0.3) e as falas em 1.
4. Regras de tela, todas:
   - O boneco está na tela do primeiro ao último quadro.
   - A parte de baixo do quadro nunca fica vazia: chão, mesa, objeto. Nada que precise ser lido nos 300 px de baixo.
   - O que precisa ser lido fica entre y 288 e y 1248 e entre x 120 e x 888, com 30 px ou mais.
   - Alguma coisa muda a cada 2 ou 3 segundos, e o primeiro quadro já se mexe.
   - O que sai da tela termina de sair antes de o próximo entrar no mesmo lugar.
   - Clarão: no máximo 30% de branco, por até 0,1 s.
   - O último quadro fica 2 s ou mais e mostra a entrega.
   - Este cenário não repete nenhum de `videos/mundos.md`.
5. Rode `python3 <pasta>/montar.py`. Ele imprime o começo e o fim de cada fala e a duração. Erro de "as palavras não batem" quer dizer que `falas.py` e `fNN.json` estão diferentes: acerte o texto, não o áudio.
6. Rode `npx --yes hyperframes@0.10.15 check <pasta> --json --safe-zone reels`. Leia `errorCount` e os avisos.
   - Erro: corrija no `montar.py` e volte ao passo 5. Só siga com 0 erros.
   - Aviso: corrija o que é de verdade (texto fora da área, contraste baixo, último texto na tela por menos de 2 s). O aviso de "muitos elementos" no arquivo de legendas é esperado. Guarde a lista dos avisos que ficaram, com o motivo.
   - `--safe-zone reels` confere a área do Instagram. Para publicar também no TikTok ou no YouTube Shorts, rode sem essa opção e leia os avisos da direita.
7. Tire quadros e olhe: `npx --yes hyperframes@0.10.15 snapshot <pasta> --frames 8 --output <pasta>/revisao/quadros`. Abra cada imagem e confira as regras do passo 4. Corrija e repita.
8. Preencha `<pasta>/SPEC.md` (ideia, visual, como é montado). No `exemplo`, não há SPEC.
9. Mensagem final: a duração, o número de legendas e de sons, o resultado do verificador (erros, avisos e quais ficaram), o que você viu nos quadros, e o próximo comando: `/videos:boca <nome>` e depois `/videos:revisar <nome>`. No `exemplo`: `/videos:finalizar exemplo`.

## Pronto quando

- `python3 <pasta>/montar.py` roda sem erro.
- O verificador diz `errorCount` 0.
- Os quadros foram abertos e olhados, e o que você viu está na mensagem.
- `SPEC.md` está preenchido (fora do exemplo).

## Saída

- `<pasta>/index.html` e `<pasta>/compositions/*.html`, gerados.
- `<pasta>/revisao/quadros/`, com os quadros.
- `<pasta>/SPEC.md` preenchido.
- Mensagem final do passo 9.

## Guardrails

- Só o `montar.py` é editado. O HTML gerado nunca.
- Não gere imagem nem voz aqui e não gaste crédito.
- Não baixe arquivo de terceiros (fonte, música, imagem) sem a pessoa pedir.
- Não use marca, personagem ou trecho de filme, jogo ou música de outra pessoa.
- Não diga que ficou bom: diga o que o verificador mediu e o que você viu nos quadros.
- Não pare nenhum programa que você não abriu.

## Exemplo de pedido

- "/videos:montar exemplo"
- "/videos:montar cliente-das-22h"
- "o cartão da fala 3 está entrando atrasado, acerta"
- "o check deu 2 erros, corrige"
