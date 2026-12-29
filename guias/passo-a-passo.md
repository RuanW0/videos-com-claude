# Passo a passo: do assunto ao arquivo final

Este é o caminho inteiro de um vídeo, na ordem. São 8 comandos. Cada seção diz o que fazer, o que digitar e como saber que deu certo.

Antes de começar, instale o plugin pelo [README](../README.md#instalar-em-4-passos) e abra o Claude Code na pasta dos seus vídeos.

Em todos os comandos, `<nome>` é o nome curto do vídeo, em minúsculas e com hífen. Exemplo: `cliente-das-22h`. Para o projeto de exemplo, o nome é `exemplo`.

O que fica onde:

| pasta | o que tem |
|---|---|
| `videos/mundos.md` | a lista dos cenários e materiais que você já usou |
| `videos/personagem/` | a ficha do seu boneco e as suas fotos |
| `videos/<nome>/` | um vídeo: roteiro, falas, som, imagens, gerador e arquivo final |
| `exemplo-video/` | o projeto de exemplo, quando você pede |

## 1. `/videos:comecar`: conferir o computador

1. **Digite** `/videos:comecar` na caixa de mensagem do Claude Code e aperte Enter. Ele confere o Python, o Node.js e o ffmpeg e mostra uma tabela com o que tem e o que falta.
2. **Instale o que falta.** A tabela traz, para cada item que falta, onde baixar. Ele não instala nada por conta própria. Depois de instalar, digite `/videos:comecar` de novo.
3. **Leia o próximo passo** no fim da resposta.

Como saber que deu certo: a tabela não tem item obrigatório faltando, e a pasta `videos/` existe com `mundos.md` e `personagem/personagem.md`.

Quer ver tudo funcionando antes? Digite `/videos:comecar exemplo` e siga o [teste do README](../README.md#teste-em-3-passos-com-o-projeto-de-exemplo).

## 2. `/videos:roteiro`: escrever o roteiro

1. **Escolha uma dor de verdade.** Pegue uma mensagem que você recebeu, um comentário ou uma situação do seu dia. O que não conta: tema genérico, como "dicas de tráfego".
2. **Digite** `/videos:roteiro <nome>` seguido do assunto e aperte Enter. Exemplo: `/videos:roteiro cliente-das-22h o cliente que manda mensagem às dez da noite perguntando da campanha`.
3. **Responda às perguntas.** Ele pergunta para quem é o vídeo e o que você entrega no fim. Diga o nome real da entrega e como a pessoa pega.
4. **Leia a tabela do roteiro** que aparece na conversa. Cada linha tem a fala e o que aparece na tela.
5. **Peça os ajustes** em português: "troca a fala 3", "o gancho está fraco". Quando estiver bom, diga "aprovado".

Como saber que deu certo: o arquivo `videos/<nome>/roteiro.md` existe, a primeira fala tem a dor nas primeiras palavras e o fim mostra o que a pessoa recebe.

O roteiro segue três blocos: gancho, história com personagem e [fechamento que mostra a entrega](fechamento-que-mostra-a-entrega.md).

## 3. `/videos:personagem`: criar o seu boneco

1. **Coloque 3 ou 4 fotos suas** na pasta `videos/personagem/fotos/`. De frente, com boa luz. O que não conta: foto de outra pessoa. O boneco é o seu.
2. **Digite** `/videos:personagem <nome>` e aperte Enter.
3. **Escolha os traços** que não mudam: de três a cinco. Exemplo: óculos, barba curta, boné. Eles ficam na ficha e valem para todos os vídeos.
4. **Escolha o caminho** na tabela que ele mostra:

   | caminho | o que acontece | custo |
   |---|---|---|
   | Desenhado em código | o boneco é feito de formas simples, como o do exemplo | nenhum |
   | Imagens que você já tem | você traz o desenho com a boca fechada e com a boca aberta | nenhum |
   | Imagens geradas | o plugin do ElevenLabs gera o boneco no material do vídeo | gasta os seus créditos |

5. **No caminho das imagens geradas, leia a estimativa** e responda sim ou não. Ele também pergunta antes de mandar as suas fotos para o serviço de imagem.
6. **Olhe as imagens.** Cada pose em que o boneco fala tem duas imagens iguais, que só mudam na boca.

Como saber que deu certo: em `videos/<nome>/assets/img/` existem `boneco-fechada.png` e `boneco-aberta.png`, do mesmo tamanho (ou a ficha diz que o boneco deste vídeo é desenhado em código).

O boneco muda de material a cada vídeo: massinha num, papel recortado no outro. Os traços da ficha são os mesmos.

## 4. `/videos:vozes`: gravar ou gerar as falas

1. **Digite** `/videos:vozes <nome>` e aperte Enter. Ele mostra as falas e os dois caminhos.
2. **Escolha o caminho.**

   | caminho | o que acontece | custo |
   |---|---|---|
   | Gravar | você grava cada fala no celular, um arquivo por fala | nenhum |
   | Gerar | o plugin do ElevenLabs fala o texto com a voz que você clonou na sua conta | gasta os seus créditos |

3. **Se for gravar:** grave um arquivo por fala, num lugar silencioso, e salve em `videos/<nome>/assets/audio/gen/` com os nomes `f01`, `f02` e assim por diante.
4. **Se for gerar:** aponte a sua voz na lista que ele mostra, leia a estimativa e responda sim. A clonagem da sua voz é feita antes, por você, no site do ElevenLabs. O que não conta: voz de outra pessoa.
5. **Ouça todas as falas** na pasta `videos/<nome>/assets/audio/`. Ele não ouve áudio. Pronúncia e emoção só você confere.
6. **Peça para refazer só a fala ruim:** `/videos:vozes <nome> 4` refaz a fala 4. No caminho de gerar, cada tomada nova gasta crédito, e ele pergunta antes.

Como saber que deu certo: existe um arquivo `v01.mp3`, `v02.mp3` e assim por diante para cada fala, todos no mesmo volume, e você ouviu todos.

## 5. `/videos:montar`: montar o vídeo

1. **Digite** `/videos:montar <nome>` e aperte Enter. Ele escreve o gerador do vídeo, o arquivo `montar.py`, com o cenário, o boneco, os cartões, a legenda e os sons.
2. **Espere o verificador.** Ele roda o gerador e o verificador do HyperFrames e corrige até dar 0 erros.
3. **Leia o que ele viu nos quadros.** Ele tira 8 quadros do vídeo e descreve cada um.
4. **Peça os ajustes** em português: "o cartão da fala 3 entra atrasado", "troca a cor do fundo". Ele muda o gerador e roda de novo.

Como saber que deu certo: a resposta diz "0 erros" e a pasta `videos/<nome>/revisao/quadros/` tem os quadros para você abrir.

As regras que ele segue estão em [regras-de-tela.md](regras-de-tela.md). A mais importante: o tempo de tudo vem da voz. Cada cartão entra numa palavra, não num segundo escrito à mão.

## 6. `/videos:boca`: sincronizar a boca

1. **Digite** `/videos:boca <nome>` e aperte Enter. Ele lê o volume de cada fala e marca, quadro a quadro, quando a boca abre e quando fecha.
2. **Leia a agenda** que ele mostra: boca fechada no silêncio, aberta no som.
3. **Depois do passo 8, volte aqui** para conferir no arquivo final: ele corta uma tira de quadros a cada décimo de segundo e compara com o som.

Como saber que deu certo: no vídeo, a boca fecha nas pausas e abre nas sílabas fortes. Na tira, as letras impressas batem com as bocas da imagem.

A boca vem do som de verdade, não do texto. Por isso funciona com qualquer voz.

## 7. `/videos:revisar`: conferir com medida

1. **Digite** `/videos:revisar <nome>` e aperte Enter.
2. **Leia o relatório.** Ele roda o verificador, olha 12 quadros um por um, mede o arquivo e grava tudo em `videos/<nome>/REVIEW.md`.
3. **Leia a parte "Não verificado".** É o que nenhuma medida cobre e fica com você: ouvir o áudio e assistir em velocidade normal.
4. **Corrija o que não passou** com o comando que ele indicar e revise de novo.

Como saber que deu certo: `REVIEW.md` tem a rodada de hoje com os números, e você sabe o que ainda falta conferir.

## 8. `/videos:finalizar`: gerar o arquivo

1. **Digite** `/videos:finalizar <nome>` e aperte Enter. Ele gera o vídeo e acerta o volume. Isso roda em segundo plano; espere o aviso de término.
2. **Leia as medidas:** tamanho de 1080×1920, 30 quadros por segundo, volume perto de -14 LUFS e pico em -1,5 dBTP ou menos.
3. **Assista no celular, com som, do começo ao fim.** O que não conta: olhar só a folha de quadros.
4. **Poste você mesmo.** Nenhum comando publica nada.

Como saber que deu certo: o arquivo `videos/<nome>/pronto/<nome>.mp4` existe, as medidas estão dentro do alvo e você assistiu.

## Depois do primeiro vídeo

- **Cada vídeo é um mundo novo.** Antes do próximo roteiro, abra `videos/mundos.md`. O cenário e o material não se repetem.
- **O começo sempre muda.** Os primeiros segundos de dois vídeos seus não podem parecer iguais.
- **O fechamento sempre mostra a entrega.** Veja [fechamento-que-mostra-a-entrega.md](fechamento-que-mostra-a-entrega.md).
