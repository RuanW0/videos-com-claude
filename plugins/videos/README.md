# videos

Oito comandos para fazer um vídeo vertical de boneco falante com o Claude Code, do assunto ao arquivo final. Você aprova o roteiro, ouve as falas, assiste ao arquivo e posta. Nenhum comando publica nada.

| ordem | comando | o que ele faz |
|---|---|---|
| 1 | `/videos:comecar` | confere o computador, diz o que falta instalar e cria a pasta `videos/`; com `exemplo`, copia o projeto de exemplo |
| 2 | `/videos:roteiro` | escreve o roteiro: gancho, história com personagem e fechamento que mostra a entrega |
| 3 | `/videos:personagem` | cria o seu boneco, com a boca fechada e a boca aberta |
| 4 | `/videos:vozes` | faz uma tomada por fala com a sua voz e deixa todas no mesmo volume |
| 5 | `/videos:montar` | monta o vídeo em HTML e roda o verificador do HyperFrames até dar 0 erros |
| 6 | `/videos:boca` | faz a boca abrir e fechar no som de cada fala |
| 7 | `/videos:revisar` | mede, olha quadro a quadro e escreve o que foi e o que não foi conferido |
| 8 | `/videos:finalizar` | gera o mp4 de 1080×1920 com o volume perto de -14 LUFS |

## Instalar

No terminal:

```
claude plugin marketplace add RuanW0/videos-com-claude
claude plugin install videos@videos-com-claude
```

## O que precisa

Claude Code, Node.js 22.19 ou mais novo, Python 3.9 ou mais novo e ffmpeg. O comando `/videos:comecar` confere e diz o que falta. O plugin do ElevenLabs é opcional: gera voz e imagem e gasta os créditos da sua conta, sempre depois da estimativa e do seu sim.

## O que tem na pasta

| pasta | o que é |
|---|---|
| `skills/` | os oito comandos |
| `scripts/` | as ferramentas em Python e ffmpeg: boca no som, nivelar as falas, folha de contato, tira da boca, medir, finalizar |
| `templates/` | os moldes de roteiro, SPEC.md, REVIEW.md e do gerador `montar.py` |
| `exemplo/` | um vídeo de 14 segundos que roda sem gastar crédito; leia [exemplo/LEIA.md](exemplo/LEIA.md) |

O passo a passo completo e os guias estão na raiz do repositório: https://github.com/RuanW0/videos-com-claude
