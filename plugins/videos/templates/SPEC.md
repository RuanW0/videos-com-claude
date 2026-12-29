# SPEC: __NOME__

O que este vídeo é e como ele é feito. Quem abrir esta pasta daqui a um mês entende o vídeo por este arquivo.

Roteiro: `roteiro.md`. Arquivo final: `pronto/__NOME__.mp4` (1080×1920, 30 quadros por segundo).

## Ideia

Em três ou quatro frases: a dor, a história, a virada e o que a pessoa recebe no fim.

## Fechamento

- Fala A, o que a pessoa recebe:
- Fala B, como ela pega:
- Fala C, o que ela faz com isso:
- Último quadro (2 segundos):

## Visual

- Mundo e material:
- Cores:
- Como a câmera se mexe:
- Legendas: faixa de y 1120 a 1320, até 3 palavras por vez, uma palavra em cor.

## Como é montado

- `falas.py`: as falas, na ordem.
- `montar.py`: gera `index.html` e `compositions/`. O relógio vem dos tempos de palavra em `assets/audio/fNN.json`.
- Boca: `ferramentas/boca_sync.py` lê o volume de cada fala (`assets/audio/vNN.mp3`). Níveis usados:
- `finalizar.sh`: gera o vídeo, acerta o volume e mede o arquivo.

## Vozes

- Fala de quem, por onde foi feita (gravada no celular, ou voz clonada pelo próprio dono no ElevenLabs), uma tomada por fala.
- Não escreva aqui o identificador da voz.

## Regras mantidas

- Personagem na tela o tempo todo; a boca mexe quando ele fala.
- Parte de baixo do quadro sempre preenchida; nada importante nos 300 px de baixo.
- Texto de 30 px ou mais; clarão de no máximo 30% de branco por 0,1 s.
- Sem promessa de resultado. Nada é postado por aqui.
