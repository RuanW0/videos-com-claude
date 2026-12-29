# Projeto de exemplo

Um vídeo de 14 segundos, 1080×1920, 30 quadros por segundo, feito do jeito que este pacote ensina. Ele roda inteiro sem gastar crédito e sem conta em nenhum serviço.

## O que tem aqui

| arquivo | o que é |
|---|---|
| `falas.py` | as três falas, na ordem |
| `fazer_audio.py` | faz o som do exemplo em código: a voz de bipes, três efeitos e a trilha |
| `assets/audio/` | o som já pronto: `v01.mp3` a `v03.mp3` (falas), `f01.json` a `f03.json` (o tempo de cada palavra), `pop.mp3`, `vupt.mp3`, `visto.mp3` e `trilha.mp3` |
| `montar.py` | o gerador: lê as falas e o som e escreve `index.html` e `compositions/` |
| `finalizar.sh` | gera o vídeo, acerta o volume, mede e grava a folha de contato (copiado para cá pelo `/videos:comecar exemplo`) |
| `ferramentas/` | boca no som, folha de contato, tira da boca, medir, nivelar (copiadas para cá pelo `/videos:comecar exemplo`) |

O boneco do exemplo, o Tico, é desenhado em código dentro do `montar.py`. A voz dele é feita de bipes, um por sílaba, para o exemplo não depender de voz de ninguém. No seu vídeo, a voz é a sua e o boneco é o seu.

## Rodar pelo Claude Code

1. **Digite** `/videos:montar exemplo` e aperte Enter. Deu certo quando a resposta disser "0 erros".
2. **Digite** `/videos:finalizar exemplo` e aperte Enter. Deu certo quando aparecer o caminho `exemplo-video/pronto/exemplo-video.mp4`.

## Rodar pelo terminal, sem o Claude

Dentro da pasta `exemplo-video`:

```
python3 montar.py
npx --yes hyperframes@0.10.15 check --safe-zone reels
./finalizar.sh
```

Na primeira vez, o `npx` baixa o HyperFrames da internet.

## O que deve sair

- `python3 montar.py` imprime `duracao: 14.01 s | 10 legendas | 17 sons`.
- O verificador diz 0 erros. Fica 1 aviso, esperado: o arquivo de legendas tem muitos elementos.
- `pronto/exemplo-video.mp4`: 1080×1920, 30 quadros por segundo, cerca de 14 s, volume perto de -14 LUFS.
- `revisao/folha.jpg`: 12 quadros do arquivo final, lado a lado, para você olhar.

## O que olhar no `montar.py`

1. **Seção 1.** O relógio do vídeo sai do som: `T[n]` é quando a fala `n` começa.
2. **Seção 2.** Cada coisa que acontece está presa a uma palavra: `w(2, 7)` é o começo da oitava palavra da fala 2.
3. **Seção 4.** O cenário e o boneco. A parte de baixo do quadro é a mesa: nunca fica vazia.
4. **Seção 5.** As legendas: até 3 palavras por vez, uma em amarelo, na faixa de y 1120 a 1320.
5. **A boca.** `boca(n)` lê o volume de `vNN.mp3` e troca entre as três bocas do Tico.

Para mudar as falas do exemplo: edite `falas.py`, rode `python3 fazer_audio.py` e depois `python3 montar.py`. O número das palavras em `CORTES`, `ARQ` e `VISTOS`, na seção 2, precisa existir nas falas novas.
