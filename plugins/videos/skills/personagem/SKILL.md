---
description: >-
  Cria o boneco da própria pessoa para os vídeos: um desenho de cartum, exagerado, baseado nas fotos dela, feito
  de um material diferente em cada vídeo, com uma imagem gêmea para a boca aberta em cada pose em que ele fala.
  Preenche a ficha videos/personagem/personagem.md com os traços que não mudam. Tem três caminhos: desenhado em
  código (sem custo), imagens que a pessoa já tem, ou imagens geradas pelo plugin do ElevenLabs, que gastam os
  créditos dela e só rodam depois da estimativa e do sim. Use quando a pessoa pedir "cria meu personagem", "meu
  boneco", "meu avatar em desenho", "personagem para os vídeos", "boca aberta e fechada", "character", "avatar",
  "mascot". Recusa copiar outra pessoa, mascote de marca ou personagem de filme, jogo ou quadrinho.
argument-hint: "<nome-do-video>"
allowed-tools: Read, Glob, Edit(videos/**), Bash(python3 videos/*/ferramentas/boca_sync.py meia *), Bash(ffprobe *), mcp__plugin_elevenlabs_elevenlabs__account_get_usage
disallowed-tools: mcp__claude-in-chrome__*, mcp__plugin_elevenlabs_elevenlabs__agents_*, mcp__plugin_elevenlabs_elevenlabs__workspace_*, mcp__plugin_elevenlabs_elevenlabs__voices_clone_in_browser
---

# Personagem

Objetivo: o boneco da pessoa, reconhecível em qualquer material, com as imagens de boca que o vídeo precisa.

## Quando usar

- Antes do primeiro vídeo, para criar a ficha.
- Em cada vídeo novo, para fazer o boneco no material daquele vídeo.

## Entradas

| o que | para quê | se faltar |
|---|---|---|
| `videos/personagem/personagem.md` | os traços que não mudam | preencha com a pessoa no passo 2 |
| fotos em `videos/personagem/fotos/` | referência do rosto | peça 3 ou 4 fotos da própria pessoa, de frente, com boa luz, e espere ela colocar na pasta |
| `videos/<nome>/roteiro.md` | o material e as poses deste vídeo | rode `/videos:roteiro` antes |

## Passos

1. **Confirme de quem é o rosto.** Pergunte: "As fotos são suas?" Só siga se o boneco é da própria pessoa. Se for de outra pessoa, de um mascote ou de um personagem conhecido, recuse numa frase e ofereça fazer o boneco dela.
2. **Feche a ficha.** Escolha com a pessoa de três a cinco traços que não mudam (óculos, barba, boné, cor da camiseta) e o jeito dele (exagerado, zoado, sério). Grave em `videos/personagem/personagem.md`. O boneco é um cartum exagerado, nunca um retrato realista.
3. **Liste as poses do vídeo.** Leia o roteiro e escreva quais poses aparecem e em quais ele fala. Cada pose em que ele fala precisa de duas imagens iguais em tudo, menos na boca: fechada e aberta.
4. **Escolha o caminho com a pessoa**, mostrando a tabela:

   | caminho | o que acontece | custo |
   |---|---|---|
   | A. Desenhado em código | o boneco é desenhado em SVG dentro do `montar.py`, com duas ou três bocas, como o Tico do exemplo | nenhum |
   | B. Imagens que a pessoa já tem | ela coloca `boneco-fechada.png` e `boneco-aberta.png` em `videos/<nome>/assets/img/` | nenhum |
   | C. Imagens geradas pelo plugin do ElevenLabs | você gera a imagem base e a gêmea de boca aberta | gasta os créditos da conta dela |

5. **Caminho A.** Anote na ficha que o boneco deste vídeo é em código. O desenho entra na seção 4 do `montar.py`, no comando `/videos:montar`.
6. **Caminho B.** Confira que as duas imagens têm o mesmo tamanho (`ffprobe`) e olhe as duas: só a boca pode mudar.
7. **Caminho C.** Siga as instruções do próprio plugin do ElevenLabs para imagem e, além delas:
   - Antes de mandar qualquer foto, avise: "As suas fotos vão sair do computador para o serviço de imagem. Posso mandar?" Sem o sim, pare.
   - Peça a estimativa antes de gerar (a opção de só estimar da ferramenta). Diga o custo em créditos de todas as imagens do vídeo, somado, e o saldo (`account_get_usage`). Gere só depois do sim.
   - Uma chamada por imagem. Se uma imagem sair ruim, mostre à pessoa e pergunte se ela quer pagar outra. Nunca repita a chamada para tentar de novo.
   - A imagem gêmea é uma edição da imagem base: "a mesma imagem, só a boca aberta". Olhe as duas lado a lado.
   - Salve em `videos/<nome>/assets/img/` como `boneco-fechada.png` e `boneco-aberta.png`. Com várias poses: `pose1-fechada.png`, `pose1-aberta.png`, e assim por diante.
8. **Meia boca (opcional, só rosto simples).** `python3 videos/<nome>/ferramentas/boca_sync.py meia <fechada> <aberta> <saida>` mistura as duas e cria a boca meio aberta. Olhe o resultado: se aparecer uma segunda linha de lábio, aumente o fator (por exemplo 0.74) ou fique com dois níveis. Precisa da biblioteca Pillow.
9. Acrescente a linha deste vídeo na tabela "Onde ele já apareceu" da ficha. Diga quantos créditos foram gastos e o próximo comando: `/videos:vozes <nome>`.

## Pronto quando

- `videos/personagem/personagem.md` tem os traços e a linha deste vídeo.
- Cada pose em que o boneco fala tem a imagem de boca fechada e a de boca aberta, do mesmo tamanho (ou o caminho A está anotado).
- As imagens foram olhadas, não só geradas.
- Os créditos gastos foram ditos à pessoa.

## Saída

- `videos/personagem/personagem.md` atualizado.
- Imagens em `videos/<nome>/assets/img/` (caminhos B e C).
- Mensagem final: o caminho usado, as poses, os créditos gastos e o próximo comando.

## Guardrails

- O boneco é da própria pessoa. Recuse fazer boneco de outra pessoa real, de mascote de marca ou de personagem de filme, jogo ou quadrinho, mesmo "só parecido".
- Nada de retrato realista nem de imagem que possa passar por foto da pessoa.
- Foto só sai do computador com o sim da pessoa, e só para o serviço que ela escolheu.
- Crédito só é gasto depois da estimativa e do sim. Nunca repita uma geração para tentar de novo.
- Não peça senha, chave ou token e não faça login em nada.
- O material muda a cada vídeo; os traços da ficha não.

## Exemplo de pedido

- "/videos:personagem cliente-das-22h"
- "cria meu boneco de massinha para o vídeo do cliente das 22h"
- "quero o boneco desenhado em código, sem gastar crédito"
