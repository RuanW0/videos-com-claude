# Vídeos com o Claude

O passo a passo para fazer vídeos verticais de boneco falante com o Claude Code. É de graça.

Você escreve o assunto em português. O Claude Code escreve o roteiro com você, monta o vídeo em HTML, coloca a legenda, faz a boca do boneco mexer no som da sua voz e gera o arquivo no tamanho e no volume certos. Você aprova o roteiro, ouve as falas, assiste ao arquivo e posta.

Versão 0.1.0.

## O que vem aqui

| você quer | abra | comando no Claude Code |
|---|---|---|
| O passo a passo completo, do assunto ao arquivo final | [guias/passo-a-passo.md](guias/passo-a-passo.md) | os 8 comandos abaixo |
| Saber o que instalar e o que cada ferramenta custa | [guias/ferramentas.md](guias/ferramentas.md) | `/videos:comecar` |
| As regras de tela que deixam o vídeo com cara de pronto | [guias/regras-de-tela.md](guias/regras-de-tela.md) | `/videos:montar` e `/videos:revisar` |
| Fechar o vídeo mostrando o que a pessoa recebe | [guias/fechamento-que-mostra-a-entrega.md](guias/fechamento-que-mostra-a-entrega.md) | `/videos:roteiro` |
| Ver tudo funcionando antes de fazer o seu | [plugins/videos/exemplo/LEIA.md](plugins/videos/exemplo/LEIA.md) | `/videos:comecar exemplo` |

Os 8 comandos para o Claude Code:

| ordem | comando | o que ele faz |
|---|---|---|
| 1 | `/videos:comecar` | confere o computador, diz o que falta instalar e cria a pasta `videos/` |
| 2 | `/videos:roteiro` | escreve o roteiro: gancho, história com personagem e fechamento que mostra a entrega |
| 3 | `/videos:personagem` | cria o seu boneco, com a boca fechada e a boca aberta |
| 4 | `/videos:vozes` | faz uma tomada por fala com a sua voz e deixa todas no mesmo volume |
| 5 | `/videos:montar` | monta o vídeo em HTML e roda o verificador até dar 0 erros |
| 6 | `/videos:boca` | faz a boca abrir e fechar no som de cada fala |
| 7 | `/videos:revisar` | mede, olha quadro a quadro e escreve o que foi e o que não foi conferido |
| 8 | `/videos:finalizar` | gera o mp4 de 1080×1920 com o volume certo |

## Instalar em 4 passos

Você precisa de quatro coisas antes: o Claude Code (com uma assinatura do Claude), o Node.js (22.19 ou mais novo), o Python 3 (3.9 ou mais novo) e o ffmpeg. O guia [guias/ferramentas.md](guias/ferramentas.md) mostra onde baixar cada um. Se faltar algum, o comando `/videos:comecar` avisa qual.

1. **Abra o terminal.** No Mac, aperte Command e espaço, digite `Terminal` e aperte Enter. No Windows, abra o menu Iniciar, digite `PowerShell` e aperte Enter.
2. **Adicione o catálogo.** Cole a linha abaixo e aperte Enter:

   ```
   claude plugin marketplace add RuanW0/videos-com-claude
   ```

   Deu certo quando aparecer "Successfully added marketplace: videos-com-claude".
3. **Instale o plugin.** Cole a linha abaixo e aperte Enter:

   ```
   claude plugin install videos@videos-com-claude
   ```

   Deu certo quando aparecer "Successfully installed plugin".
4. **Abra o Claude Code numa pasta vazia.** Crie uma pasta chamada `meus-videos` em Documentos. No terminal, digite `cd` e um espaço, arraste a pasta para a janela e aperte Enter. Depois digite `claude` e aperte Enter.

Como saber que deu certo: na caixa de mensagem do Claude Code, digite `/videos:`. Aparece a lista com os 8 comandos.

## Teste em 3 passos, com o projeto de exemplo

Na pasta `meus-videos`, com o Claude Code aberto:

1. **Digite** `/videos:comecar exemplo` e aperte Enter. Ele confere o computador e cria a pasta `exemplo-video/`, com um vídeo de 14 segundos já roteirizado e com o som pronto.
2. **Digite** `/videos:montar exemplo` e aperte Enter. Ele gera o vídeo em HTML e roda o verificador. Deu certo quando a resposta disser "0 erros".
3. **Digite** `/videos:finalizar exemplo` e aperte Enter. Ele gera o arquivo e mede o volume.

Como saber que deu certo: o arquivo `exemplo-video/pronto/exemplo-video.mp4` existe e abre no seu player. Ele tem 1080×1920, cerca de 14 segundos e volume perto de -14 LUFS.

O exemplo não gasta crédito e não pede conta em nenhum serviço. A voz dele é feita de bipes, em código, e o boneco é desenhado em código. Na primeira vez, o computador baixa o HyperFrames da internet.

Quer rodar sem o Claude, só pelo terminal? Veja [plugins/videos/exemplo/LEIA.md](plugins/videos/exemplo/LEIA.md).

## O que ele faz e o que não faz

- **Faz quando você pede.** Você digita o comando, ele trabalha e devolve o resultado para você conferir.
- **Não decide por você.** Você aprova o roteiro, ouve cada fala e assiste ao arquivo antes de postar. Ele diz o que mediu e o que ninguém conferiu.
- **Não posta nada.** Nenhum comando entra em rede social, envia mensagem ou publica vídeo. Quem posta é você.
- **Não gasta sem perguntar.** Voz e imagem geradas gastam os créditos da sua conta do ElevenLabs. Antes, ele diz a estimativa e espera o seu sim. Ele não repete uma geração para tentar de novo.
- **Não faz boneco nem voz de outra pessoa.** O boneco é o seu, das suas fotos. A voz é a sua, clonada por você na sua conta. Ele recusa copiar outra pessoa, mascote de marca ou personagem de filme, jogo ou quadrinho.
- **Não pede senha.** Nenhuma senha, chave ou token passa pela conversa.
- **Não promete resultado.** Ele ajuda a fazer o vídeo. Alcance, seguidores e venda dependem de muita coisa que não está aqui.

## O que é de graça e o que é pago

| item | custo |
|---|---|
| Este repositório, os 8 comandos, os guias e o projeto de exemplo | de graça |
| HyperFrames, ffmpeg, Python e Node.js | de graça, de código aberto |
| Gravar as falas no celular e desenhar o boneco em código | de graça |
| Os efeitos e a trilha do exemplo, feitos em código | de graça, pode usar nos seus vídeos |
| Claude Code | pede uma assinatura do Claude, paga à Anthropic |
| Voz gerada pelo plugin do ElevenLabs | gasta os créditos da sua conta do ElevenLabs |
| Clonar a sua voz | é feito por você, da sua própria voz, no site do ElevenLabs; confira lá qual plano libera a clonagem |
| Imagens do boneco geradas pelo plugin do ElevenLabs | gastam créditos, e são a parte mais cara |
| Música e efeitos gerados pelo plugin do ElevenLabs | gastam créditos |

Para ter uma ideia: num dos vídeos que fizemos com este método, de 43 segundos, foram cerca de 5.400 créditos do ElevenLabs. Quase tudo foi imagem (16 imagens, cerca de 4.700 créditos). As falas gastaram cerca de 330, a música 375 e os efeitos 24. O seu número muda com o tamanho do vídeo, com o modelo de imagem e com o plano.

## Dúvida ou problema

Mande no grupo de WhatsApp, com o comando que você digitou e a mensagem que apareceu. O link do grupo chega junto com a mensagem do Instagram. Antes de mandar, tire senha, chave e dados de cliente.

## Licença

Uso gratuito. Leia [LICENSE](LICENSE).
