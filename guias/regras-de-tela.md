# Regras de tela

São as regras que deixam o vídeo com cara de pronto no celular. O comando `/videos:montar` segue todas e o `/videos:revisar` confere uma por uma.

O quadro tem 1080 px de largura por 1920 px de altura. A posição vertical é contada de cima para baixo: `y 0` é o topo e `y 1920` é o fundo.

## O mapa do quadro

| faixa | de y | até y | o que vai aqui |
|---|---|---|---|
| topo do aplicativo | 0 | 288 | só cenário; o aplicativo cobre com nome e botões |
| cartões | 288 | cerca de 540 | os cartões e os títulos, acima da cabeça do boneco |
| boneco | cerca de 540 | 1380 | o boneco, sempre |
| legenda | 1120 | 1320 | as legendas, sobre o corpo do boneco |
| base | 1380 | 1920 | chão, mesa, objetos; nada para ler nos 300 px de baixo |

Na largura, o que precisa ser lido fica entre `x 120` e `x 888`. À direita disso ficam os botões de curtir e comentar.

## As regras

1. **O boneco está sempre na tela.** Do primeiro ao último quadro. Um vídeo só de texto e cartão não é este formato.
2. **A boca mexe quando ele fala.** Ela abre no som e fecha na pausa, lida do áudio de verdade (`/videos:boca`).
3. **A parte de baixo nunca fica vazia.** Sempre tem chão, mesa ou objeto de y 1380 para baixo. Uma faixa lisa embaixo dá cara de vídeo inacabado.
4. **Nada essencial nos 300 px de baixo.** Ali o aplicativo põe a descrição e o nome do perfil. Cenário pode; texto e rosto, não.
5. **A legenda fica na faixa de y 1120 a 1320.** Até 3 palavras por vez, uma em cor, com contorno escuro. Ela começa no alto da faixa.
6. **Texto de 30 px ou mais.** Menor que isso não se lê no celular. Faltou espaço: corte palavras, não diminua a letra.
7. **Alguma coisa muda a cada 2 ou 3 segundos.** Um cartão, um corte, um empurrão de câmera, uma cor. O primeiro quadro já se mexe.
8. **Cada ação tem um som.** Entrou cartão, tem som. A música fica baixa, a voz na frente.
9. **Cada vídeo num cenário diferente.** Outro lugar, outro material, outras cores, e os primeiros segundos diferentes. A lista do que já foi usado fica em `videos/mundos.md`.
10. **Clarão suave e curto.** No máximo 30% de branco, por até 0,1 segundo. Clarão forte incomoda e pode fazer mal a quem é sensível a luz piscando.
11. **O que sai termina de sair antes de o próximo entrar** no mesmo lugar. Dois textos um por cima do outro não se leem.
12. **O último quadro fica 2 segundos** e mostra a entrega.
13. **Som no alvo.** Volume perto de -14 LUFS (de -15 a -13) e pico em -1,5 dBTP ou menos. O `/videos:finalizar` acerta e mede.

## O que o verificador mede e o que ele não mede

O verificador do HyperFrames (`check`) roda o vídeo num navegador e aponta erro e aviso. O método só segue com **0 erros**.

| ele mede | ele não mede |
|---|---|
| texto fora da área que o aplicativo deixa livre | se o boneco está na tela |
| contraste baixo entre texto e fundo | se a parte de baixo está preenchida |
| texto por cima de texto | se a boca está no som |
| último texto na tela por menos de 2 s | se o cenário repete um anterior |
| elemento saindo do quadro sem aviso | se a fala saiu com a pronúncia certa |

O que ele não mede, o `/videos:revisar` confere nos quadros, e você confere assistindo.

## Sobre a área segura e os avisos

O verificador conhece a área que o Instagram, o TikTok e o YouTube Shorts deixam livre: de y 288 a y 1248 e de x 120 a x 888. Abaixo de y 840, o TikTok aperta a direita para x 780.

- **Este método confere pela régua do Instagram:** `check --safe-zone reels`. É o comando que as skills usam.
- **A legenda começa no alto da faixa (y 1120).** Assim, uma legenda de uma linha termina antes de y 1248 e passa pela régua. Uma legenda de duas linhas passa de y 1248: o verificador avisa. Nos nossos vídeos, aceitamos esse aviso e mantivemos a faixa até 1320. Se quiser zero aviso, deixe as legendas em uma linha.
- **Para publicar também no TikTok ou no Shorts,** rode o verificador sem `--safe-zone reels`. Ele vai avisar das legendas largas, que passam de x 780. Aí vale diminuir para 2 palavras por legenda.
- **Um aviso é esperado sempre:** o de "muitos elementos" no arquivo de legendas. Legenda é isso mesmo: muitos textos curtos, um depois do outro.

Aviso que ficou vai para o `REVIEW.md`, com o motivo. Aviso escondido não vale.

## Como conferir você mesmo

1. **Abra a folha de contato** em `videos/<nome>/revisao/folha.jpg`. São 12 quadros lado a lado.
2. **Passe o olho em cada quadro** e pergunte: o boneco está aqui? A base está cheia? A legenda está inteira?
3. **Assista no celular, com som.** É o único jeito de conferir ritmo, pronúncia e volume de verdade.

Como saber que deu certo: nenhum quadro da folha quebra uma regra, e nada incomodou você assistindo no celular.
