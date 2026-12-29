---
description: >-
  Faz a boca do boneco abrir e fechar no som de verdade de cada fala: lê o volume do arquivo de voz quadro a
  quadro e troca a imagem da boca (fechada, meio aberta, aberta) no momento certo, sem adivinhar pelo texto.
  Mostra a agenda da boca ao lado do som, liga a função boca() no montar.py para cada fala e, com o vídeo já
  gerado, corta uma tira de quadros a cada 0,1 s para conferir. Use quando a pessoa pedir "sincroniza a boca",
  "a boca não mexe", "a boca está atrasada", "boca fora de sincronia", "lip sync", "mouth sync". Não gera imagem
  e não gasta crédito.
argument-hint: "<nome-do-video | exemplo> [número da fala]"
allowed-tools: Read, Glob, Grep, Edit(videos/**), Edit(exemplo-video/**), Bash(python3 videos/*/ferramentas/boca_sync.py *), Bash(python3 exemplo-video/ferramentas/boca_sync.py *), Bash(python3 videos/*/ferramentas/tira_da_boca.py *), Bash(python3 exemplo-video/ferramentas/tira_da_boca.py *), Bash(python3 videos/*/montar.py), Bash(python3 exemplo-video/montar.py), Bash(npx --yes hyperframes@0.10.15 check *)
disallowed-tools: mcp__claude-in-chrome__*, mcp__plugin_elevenlabs_elevenlabs__*
---

# Boca

Objetivo: em toda fala, a boca abre quando tem som e fecha nas pausas, no mesmo quadro que o som pede.

## Quando usar

- Depois de `/videos:montar`, antes de revisar.
- Quando a boca parece atrasada, parada ou aberta numa pausa.

## Qual é a pasta

`exemplo` → `exemplo-video/`. `<nome>` → `videos/<nome>/`. Abaixo, `<pasta>` é essa pasta.

## Entradas

| o que | para quê | se faltar |
|---|---|---|
| `<pasta>/assets/audio/vNN.mp3` | o som que manda na boca | rode `/videos:vozes` |
| as imagens de boca do boneco | duas (fechada, aberta) ou três (mais a meio aberta) | rode `/videos:personagem` |
| `<pasta>/montar.py` | onde a boca é ligada | rode `/videos:montar` |
| `<pasta>/pronto/*.mp4` | só para a tira do passo 6 | rode `/videos:finalizar` e volte |

## Passos

Rode um comando por vez, sem `cd` antes e sem juntar com `;`, `&&` ou `|`. Escreva os caminhos a partir da pasta onde o Claude Code está aberto (por exemplo `python3 exemplo-video/montar.py`), nunca o caminho completo do computador.

1. **Conte as bocas.** Veja quantas imagens de boca o boneco tem e acerte `NIVEIS` no `montar.py`: 2 ou 3. Rosto detalhado, com cara de gente, fica com 2: a boca meio aberta misturada costuma criar uma segunda linha de lábio. Boneco simples, de formas chapadas, pode ter 3.
2. **Olhe a agenda de uma fala.** Rode `python3 <pasta>/ferramentas/boca_sync.py ver <pasta>/assets/audio/v01.mp3` (acrescente `2` no fim para dois níveis). Sai uma linha por décimo de segundo, com o volume e a boca escolhida. Confira: fechada no silêncio do começo e do fim, e nas pausas entre as frases.
3. **Ligue a boca no gerador.** No `montar.py`, cada fala usa `boca(n)`, que devolve pares de momento e nível lidos do `vNN.mp3`, com o relógio começando em `T[n]`. Cada boneco que fala tem as próprias imagens, com os identificadores `boca-0`, `boca-1` (e `boca-2`). Com dois bonecos, dê um prefixo a cada um e uma agenda para cada.
4. **Use o mesmo arquivo que toca.** A agenda vem do `vNN.mp3` que entra no vídeo, não da tomada em `gen/`. Se a fala foi nivelada ou cortada de novo, a boca é refeita ao rodar o gerador.
5. Rode `python3 <pasta>/montar.py` e depois `npx --yes hyperframes@0.10.15 check <pasta> --json --safe-zone reels`. Tem de continuar em 0 erros.
6. **Confira no vídeo gerado.** Com o arquivo em `<pasta>/pronto/`, rode, para pelo menos duas falas:
   `python3 <pasta>/ferramentas/tira_da_boca.py <pasta>/pronto/<arquivo>.mp4 <pasta>/assets/audio/vNN.mp3 <começo da fala em segundos> <pasta>/revisao/tira-fala-N.jpg --caixa x,y,largura,altura --niveis 2`
   Escolha falas em que a câmera está parada: com a câmera se mexendo, o rosto sai da caixa e a tira não serve. O começo da fala é o `T[n]` que o `montar.py` imprime. A caixa é o quadrado em volta do rosto, em pixels do quadro de 1080×1920. O comando imprime uma letra por quadro (`_` fechada, `o` meio, `O` aberta) e grava a tira. Abra a imagem e compare letra por letra.
7. Mensagem final: quantos níveis, quantas trocas de boca por fala, o que as tiras mostraram (falas conferidas e se as letras bateram com as imagens) e o que não foi conferido.

## Pronto quando

- Toda fala de `falas.py` tem a boca ligada no `montar.py`.
- O verificador continua em 0 erros.
- Pelo menos duas tiras foram abertas e comparadas (quando já existe o arquivo final), ou a mensagem diz que essa conferência ficou para depois de `/videos:finalizar`.

## Saída

- `montar.py` com `NIVEIS` certo e a boca de cada fala.
- `<pasta>/revisao/tira-fala-N.jpg`, quando o arquivo final existe.
- Mensagem final do passo 7.

## Guardrails

- A boca vem do som, nunca do texto nem de um intervalo fixo.
- Antes da fala começar e depois de terminar, a boca fica fechada.
- Não gere nem edite imagem aqui. Faltou imagem de boca: `/videos:personagem`.
- Não diga que a sincronia está perfeita: diga quantas falas foram conferidas na tira e peça para a pessoa assistir com som.

## Exemplo de pedido

- "/videos:boca exemplo"
- "/videos:boca cliente-das-22h 6"
- "a boca do boneco fica aberta na pausa da fala 3"
