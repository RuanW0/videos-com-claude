# Ferramentas: o que instalar, para que serve e quanto custa

Tudo o que usamos para fazer os vídeos. Nada de terceiros está copiado neste repositório: cada item tem o endereço oficial e o passo oficial de instalação.

A coluna "conferido" diz o que nós rodamos de verdade ao montar este pacote (num Mac). O que não rodamos está marcado, para você saber onde pode ser diferente.

## O que é obrigatório

| ferramenta | para que serve | custo | instalação oficial | conferido |
|---|---|---|---|---|
| **Claude Code** | é onde os 8 comandos rodam | pede uma assinatura do Claude, paga à Anthropic | página oficial: [claude.com/claude-code](https://claude.com/claude-code) | usamos a versão 2.1.358; não refizemos a instalação do zero |
| **Node.js** 22.19 ou mais novo | roda o HyperFrames pelo comando `npx` | de graça | [nodejs.org](https://nodejs.org), botão da versão LTS | o HyperFrames 0.10.15 pede 22.19 ou mais novo; usamos a 24 |
| **Python 3** 3.9 ou mais novo | roda o gerador `montar.py` e as ferramentas deste pacote | de graça | [python.org/downloads](https://www.python.org/downloads/) | usamos a 3.9.6 |
| **ffmpeg** (traz o `ffprobe`) | mede e acerta o volume, corta quadros, converte áudio | de graça, de código aberto | [ffmpeg.org/download.html](https://ffmpeg.org/download.html). No Mac com Homebrew: `brew install ffmpeg`. No Windows: `winget install ffmpeg` | usamos a 8.1.2 no Mac; o comando do Windows não foi rodado por nós |
| **HyperFrames** (linha de comando) | transforma o HTML em vídeo e traz o verificador | de graça, de código aberto (Apache 2.0) | não precisa instalar: `npx --yes hyperframes@0.10.15` baixa na primeira vez. Código: [github.com/heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | rodamos `check`, `snapshot` e `render` na versão 0.10.15 |

Por que a versão 0.10.15 fixa: foi a versão em que os vídeos e o exemplo foram feitos e conferidos. Uma versão mais nova pode mudar os avisos do verificador. Para testar outra, rode `HYPERFRAMES_VERSAO=<versão> ./finalizar.sh`.

Na primeira vez que você gera um vídeo, o HyperFrames pode baixar um navegador para renderizar. Precisa de internet. Num computador novo, esse primeiro passo não foi conferido por nós.

## O que é recomendado

| ferramenta | para que serve | custo | instalação oficial | conferido |
|---|---|---|---|---|
| **Skills do HyperFrames** para o Claude Code | ensinam ao Claude as regras do HyperFrames; ajudam quando ele escreve uma cena nova | de graça | no terminal, fora do Claude Code: `npx hyperframes skills`. Para só conferir, sem mudar nada: `npx hyperframes skills check`. Alternativa: `npx skills add heygen-com/hyperframes --all` | os comandos vêm da ajuda oficial da versão 0.10.15; nós já tínhamos as skills e não rodamos a instalação de novo |

Sem essas skills, o projeto de exemplo roda igual. Elas fazem diferença quando o Claude cria um cenário do zero.

## O que é opcional e gasta crédito

| ferramenta | para que serve | custo | instalação oficial | conferido |
|---|---|---|---|---|
| **Plugin do ElevenLabs** para o Claude Code | gera a voz, as imagens do boneco, a música e os efeitos | o plugin é de graça; cada geração gasta os créditos da sua conta do ElevenLabs | no terminal: `claude plugin marketplace add elevenlabs/plugin` e depois `claude plugin install elevenlabs@elevenlabs`. Site: [elevenlabs.io](https://elevenlabs.io) | o catálogo e o nome do plugin foram conferidos numa instalação existente (versão 0.5.0); não refizemos a instalação nem a entrada na conta |
| **Clonagem da sua voz** | deixa a voz gerada com o seu timbre | depende do plano do ElevenLabs | é feita por você, no site do ElevenLabs, com gravações da sua própria voz | qual plano libera a clonagem não foi conferido por nós: veja no site |

Sem o plugin, você grava as falas no celular e o boneco é desenhado em código ou trazido pronto. O método é o mesmo.

Regras que os comandos seguem ao gastar crédito:

1. Dizem a estimativa antes e esperam o seu sim.
2. Fazem uma chamada por tomada ou por imagem.
3. Não repetem uma geração para tentar de novo. Se saiu ruim, mostram e perguntam.
4. Dizem no fim quanto foi gasto.

## O que é opcional e de graça

| ferramenta | para que serve | custo | instalação oficial | conferido |
|---|---|---|---|---|
| **Whisper** (transcrição no seu computador) | escreve o que foi falado em cada fala, para comparar com o roteiro | de graça, de código aberto | duas formas: o whisper.cpp ([github.com/ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp); no Mac, `brew install whisper-cpp`, comando `whisper-cli`, e pede baixar um modelo) ou o pacote da OpenAI ([github.com/openai/whisper](https://github.com/openai/whisper); `pip install -U openai-whisper`, comando `whisper`) | usamos o `whisper-cli` nos nossos vídeos; os passos de instalação não foram refeitos por nós |
| **Pillow** (biblioteca do Python) | só para criar a boca meio aberta com `boca_sync.py meia` | de graça | `python3 -m pip install Pillow` | usamos a 11.3.0 |

A transcrição também pode ser feita pelo plugin do ElevenLabs. Aí gasta crédito, e o comando pergunta antes.

## As ferramentas deste pacote

Elas vêm dentro do plugin e são copiadas para a pasta `ferramentas/` de cada vídeo. Usam só Python e ffmpeg.

| arquivo | o que faz |
|---|---|
| `montar.py` (molde) | o gerador do vídeo: lê as falas e o som e escreve o HTML |
| `boca_sync.py` | lê o volume de uma fala e diz, quadro a quadro, se a boca está fechada, meio aberta ou aberta |
| `nivelar_vozes.py` | deixa todas as falas no mesmo volume (-18 LUFS) sem alterar as tomadas originais |
| `folha_de_contato.py` | junta quadros do vídeo lado a lado numa imagem, para olhar de uma vez |
| `tira_da_boca.py` | corta o rosto a cada 0,1 s de uma fala e imprime a boca que o som pede em cada quadro |
| `medir.py` | mede tamanho, quadros por segundo, duração, volume e pico do arquivo final |
| `finalizar.sh` | gera o vídeo, acerta o volume para perto de -14 LUFS, chama o `medir.py` e grava a folha de contato |

## Como saber que está tudo instalado

1. **Abra o Claude Code** na pasta dos seus vídeos.
2. **Digite** `/videos:comecar` e aperte Enter.
3. **Leia a tabela.** Cada item aparece como "tem" ou "falta", com o que fazer.

Como saber que deu certo: nenhum item obrigatório aparece como faltando.
