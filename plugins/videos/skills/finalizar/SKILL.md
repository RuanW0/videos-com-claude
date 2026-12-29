---
description: >-
  Gera o arquivo final do vídeo: confere que o verificador está em 0 erros, renderiza o HTML em mp4 de 1080×1920
  a 30 quadros por segundo, acerta o volume para perto de -14 LUFS com pico em -1,5 dBTP ou menos, mede o
  resultado e faz uma folha de contato para olhar. O arquivo sai em pronto/<nome>.mp4. Use quando a pessoa pedir
  "gera o arquivo final", "renderiza", "exporta o vídeo", "gera o mp4", "finaliza o vídeo", "acerta o volume",
  "render", "export". Não posta, não envia e não publica nada: quem assiste e posta é a pessoa.
argument-hint: "<nome-do-video | exemplo>"
allowed-tools: Read, Glob, Edit(videos/**/REVIEW.md), Bash(npx --yes hyperframes@0.10.15 check *), Bash(videos/*/finalizar.sh*), Bash(exemplo-video/finalizar.sh*), Bash(python3 videos/*/ferramentas/medir.py *), Bash(python3 exemplo-video/ferramentas/medir.py *), Bash(python3 videos/*/ferramentas/folha_de_contato.py *), Bash(python3 exemplo-video/ferramentas/folha_de_contato.py *)
disallowed-tools: mcp__claude-in-chrome__*, mcp__plugin_elevenlabs_elevenlabs__*
---

# Finalizar

Objetivo: o arquivo que a pessoa posta, no tamanho e no volume certos, com as medidas ditas.

## Quando usar

- Depois de `/videos:montar` e `/videos:boca`, com o verificador em 0 erros.
- De novo, sempre que o `montar.py` mudar.

## Qual é a pasta

`exemplo` → `exemplo-video/`. `<nome>` → `videos/<nome>/`. Abaixo, `<pasta>` é essa pasta.

## Entradas

| o que | para quê | se faltar |
|---|---|---|
| `<pasta>/index.html` | o vídeo montado | rode `/videos:montar` |
| `<pasta>/finalizar.sh` | renderiza e acerta o volume | `/videos:roteiro <nome>` repõe os arquivos que faltam na pasta do vídeo sem sobrescrever; no exemplo, `/videos:comecar exemplo` |
| Node.js, ffmpeg e Python 3 | rodar o comando | `/videos:comecar` diz o que falta |

## Passos

Rode um comando por vez, sem `cd` antes e sem juntar com `;`, `&&` ou `|`. Escreva os caminhos a partir da pasta onde o Claude Code está aberto (por exemplo `python3 exemplo-video/montar.py`), nunca o caminho completo do computador.

1. **Confira antes.** `npx --yes hyperframes@0.10.15 check <pasta> --json --safe-zone reels`. Com erro, pare e mande para `/videos:montar`. Não renderize vídeo com erro.
2. **Renderize em segundo plano.** Rode `<pasta>/finalizar.sh` com a opção de segundo plano da ferramenta de comando, nunca com `&` no fim. Avise a pessoa que está gerando e espere o aviso de término. Não rode de novo enquanto o primeiro não terminar.
3. **Leia o resultado.** O fim da saída traz um JSON com tamanho, quadros por segundo, duração, volume e pico, e a lista `fora_do_alvo`. Alvos: 1080×1920, 30 quadros por segundo, volume de -15 a -13 LUFS, pico em -1,5 dBTP ou menos.
4. **Se algo ficou fora do alvo**, diga o que foi e a causa provável:
   - volume fora da faixa: alguma fala ou a música está muito alta ou muito baixa no `montar.py`; acerte lá (`/videos:montar`) e gere de novo;
   - pico acima de -1,5: baixe o volume do som mais forte no `montar.py` e gere de novo;
   - tamanho ou quadros errados: o `index.html` não está em 1080×1920; volte para `/videos:montar`.
5. **Olhe o arquivo.** O `finalizar.sh` já grava a folha de contato do arquivo final em `<pasta>/revisao/folha.jpg`, com 12 quadros. Abra a imagem e confira: boneco em todos os quadros, parte de baixo preenchida, legenda legível, último quadro com a entrega. Para uma folha de um trecho, use `folha_de_contato.py` com `--inicio` e `--fim`; se o comando pedir aprovação, é normal.
6. Se existe `<pasta>/REVIEW.md`, acrescente as medidas na rodada de hoje (ou diga para rodar `/videos:revisar`).
7. Mensagem final: o caminho do arquivo, a duração, o volume, o pico, o que você viu na folha e o que falta: "Assista no celular, com som, do começo ao fim. Se estiver bom, é você quem posta."

## Pronto quando

- `<pasta>/pronto/<nome>.mp4` existe.
- As medidas foram ditas e `fora_do_alvo` está vazia, ou a mensagem diz o que ficou fora e por quê.
- A folha de contato foi aberta e olhada.

## Saída

- `<pasta>/pronto/<nome>.mp4` (o arquivo para postar) e `<pasta>/renders/bruto.mp4` (o render sem acerto de volume).
- `<pasta>/revisao/folha.jpg`.
- Mensagem final do passo 7.

## Guardrails

- Nada é postado, enviado ou publicado por aqui. Não abra navegador nem rede social.
- Não pare nenhum programa que você não abriu. Se o render travar, diga e pergunte.
- Render sempre em segundo plano, um por vez.
- Não diga que o vídeo está aprovado: diga as medidas e peça para a pessoa assistir.
- Não prometa alcance, seguidores ou venda.

## Exemplo de pedido

- "/videos:finalizar exemplo"
- "/videos:finalizar cliente-das-22h"
- "gera o mp4 final"
