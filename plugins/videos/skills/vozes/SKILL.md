---
description: >-
  Faz as falas do vídeo, uma tomada por fala, com a voz da própria pessoa: gravada por ela no celular (sem custo)
  ou gerada pelo plugin do ElevenLabs com a voz que ela mesma clonou na conta dela (gasta os créditos dela, só
  depois da estimativa e do sim). Salva cada tomada em assets/audio/gen/, guarda os tempos de cada palavra, deixa
  todas as falas no mesmo volume e confere pela transcrição se a fala saiu como no roteiro. Use quando a pessoa
  pedir "gera as vozes", "grava as falas", "faz o áudio", "narração", "voz clonada", "nivelar o áudio",
  "voiceover", "text to speech", "tts". Nunca repete uma geração para tentar de novo e nunca clona a voz de
  outra pessoa.
argument-hint: "<nome-do-video> [números das falas]"
allowed-tools: Read, Glob, Edit(videos/**), Bash(python3 videos/*/ferramentas/nivelar_vozes.py *), Bash(ffprobe *), mcp__plugin_elevenlabs_elevenlabs__voices_list_mine, mcp__plugin_elevenlabs_elevenlabs__creative_list_voices, mcp__plugin_elevenlabs_elevenlabs__account_get_usage
disallowed-tools: mcp__claude-in-chrome__*, mcp__plugin_elevenlabs_elevenlabs__agents_*, mcp__plugin_elevenlabs_elevenlabs__workspace_*, mcp__plugin_elevenlabs_elevenlabs__voices_clone_in_browser
---

# Vozes

Objetivo: um arquivo de voz por fala, no mesmo volume, com o texto igual ao do roteiro e, quando der, o tempo de cada palavra.

## Quando usar

- Depois do roteiro aprovado.
- Para refazer uma fala só: passe o número dela (`/videos:vozes <nome> 4`). As outras não são tocadas.

## Entradas

| o que | para quê | se faltar |
|---|---|---|
| `videos/<nome>/falas.py` | o texto exato de cada fala | rode `/videos:roteiro` antes |
| a voz da pessoa | quem fala | veja os dois caminhos no passo 2 |
| plugin do ElevenLabs (opcional) | gerar a voz | sem ele, só o caminho A |

## Passos

Rode um comando por vez, sem `cd` antes e sem juntar com `;`, `&&` ou `|`. Escreva os caminhos a partir da pasta onde o Claude Code está aberto (por exemplo `python3 exemplo-video/montar.py`), nunca o caminho completo do computador.

1. Leia `falas.py` e mostre a lista de falas com o número de caracteres de cada uma e o total.
2. Mostre os dois caminhos e deixe a pessoa escolher:

   | caminho | o que acontece | custo |
   |---|---|---|
   | A. Gravar | a pessoa grava cada fala no celular ou no computador, um arquivo por fala | nenhum |
   | B. Gerar | você gera cada fala com a voz que a pessoa clonou na conta dela do ElevenLabs | gasta os créditos da conta dela |

3. **Caminho A, gravar.** Peça um arquivo por fala, em lugar silencioso, com o nome `f01`, `f02` e assim por diante (mp3, m4a ou wav), dentro de `videos/<nome>/assets/audio/gen/`. Arquivo que não é mp3 precisa virar mp3: diga o comando do ffmpeg e rode só com o sim. Este caminho não traz o tempo de cada palavra: as legendas são distribuídas por estimativa e a pessoa confere no vídeo.
4. **Caminho B, gerar.** Siga as instruções do próprio plugin do ElevenLabs para fala e, além delas:
   - **A voz é da pessoa.** Quem clona é ela, da própria voz, no site do ElevenLabs, com a conta dela. Você não clona voz e não abre o navegador para isso.
   - **Ache a voz pela lista.** Chame a ferramenta que lista as vozes da conta (`voices_list_mine`) e peça para a pessoa apontar a dela pelo nome. O identificador vem só dessa lista ou da pessoa, nunca de memória, e não é gravado em nenhum arquivo do projeto.
   - **Outra voz no vídeo** (um narrador, um segundo boneco): escolha na biblioteca do plugin (`creative_list_voices`) e diga o nome. Nunca imite a voz de uma pessoa real.
   - **Diga a estimativa antes.** Mostre o total de caracteres, o saldo de créditos (`account_get_usage`) e, se a ferramenta tiver a opção de só estimar, o custo. Gere só depois de um sim para o lote inteiro.
   - **Uma tomada por fala, uma chamada por tomada.** Indicação de jeito de falar vai entre colchetes no começo do texto mandado ao gerador (por exemplo `[nervoso, rápido]`); ela não entra em `falas.py`.
   - **Nunca repita uma geração para tentar de novo.** Se a ferramenta demorar, consulte o andamento. Se uma tomada sair ruim, mostre qual e pergunte se a pessoa quer pagar outra.
   - **Salve cada tomada** em `videos/<nome>/assets/audio/gen/fNN.mp3`. Se a resposta do gerador trouxer os tempos das palavras, grave-os em `gen/fNN.json` como uma lista de `{"text", "start", "end"}`, em segundos, deixando de fora as palavras entre colchetes. O texto das palavras tem de ser o de `falas.py`, palavra por palavra.
5. **Deixe tudo no mesmo volume.** Rode `python3 videos/<nome>/ferramentas/nivelar_vozes.py videos/<nome>` (com os números das falas no fim, se for refazer só algumas). Ele lê `gen/fNN.mp3`, grava `assets/audio/vNN.mp3` em -18 LUFS e copia os tempos. As tomadas em `gen/` nunca são alteradas.
6. **Confira o que foi dito.** Se houver um transcritor disponível (o comando `whisper` ou `whisper-cli` no computador, ou a transcrição do plugin do ElevenLabs, que gasta crédito e pede o sim), transcreva cada `vNN.mp3` e compare com `falas.py`. Liste o que saiu diferente. Sem transcritor, diga que esta conferência não foi feita.
7. **Peça para a pessoa ouvir.** Diga a pasta (`videos/<nome>/assets/audio/`) e peça para ela ouvir todas as falas. Você não ouve áudio: pronúncia, emoção e ruído só ela confere.
8. Mensagem final: quantas falas, a duração de cada uma (`ffprobe`), o que a transcrição achou, os créditos gastos e o próximo comando: `/videos:montar <nome>`.

## Pronto quando

- Existe `videos/<nome>/assets/audio/vNN.mp3` para cada fala de `falas.py`.
- Cada `fNN.json` que existe tem as mesmas palavras da fala.
- A pessoa foi avisada de quais conferências não foram feitas (transcrição, ouvir).
- Os créditos gastos foram ditos.

## Saída

- `assets/audio/gen/fNN.mp3` (as tomadas), `assets/audio/vNN.mp3` (niveladas) e `assets/audio/fNN.json` (tempos, quando houver).
- Mensagem final do passo 8.

## Guardrails

- A voz clonada é da própria pessoa, clonada por ela. Recuse clonar ou imitar a voz de qualquer outra pessoa.
- Crédito só é gasto depois da estimativa e do sim. Nunca repita uma chamada de geração para tentar de novo.
- O identificador da voz não vai para `SPEC.md`, `REVIEW.md` nem para nenhum arquivo.
- Não peça senha, chave ou token e não faça login em nada.
- Não diga que a fala está boa: diga o que foi medido e peça para a pessoa ouvir.

## Exemplo de pedido

- "/videos:vozes cliente-das-22h"
- "gera as falas com a minha voz"
- "/videos:vozes cliente-das-22h 4 7" (refaz só as falas 4 e 7)
- "vou gravar no celular, o que eu faço?"
