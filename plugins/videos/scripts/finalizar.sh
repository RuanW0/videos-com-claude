#!/bin/bash
# Render the video, re-encode the picture and level the sound for Instagram.
#
#   ./finalizar.sh [name-of-the-output]
#
# Runs inside the project folder (the one with index.html). Writes:
#   renders/bruto.mp4        the raw render
#   pronto/<name>.mp4        the file you post: H.264, 1080x1920, sound at about -14 LUFS
#   revisao/folha.jpg        contact sheet: 12 frames of the final file, to look at
# The loudness filter is asked for a true peak of -2.0 dB because one pass overshoots a little;
# the goal is a peak at or under -1.5 dB. The last lines print what the final file measures.
#
# Needs: Node (for npx), ffmpeg and Python 3. Nothing here posts or uploads anything.
set -e
cd "$(dirname "$0")"
VERSAO="${HYPERFRAMES_VERSAO:-0.10.15}"
NOME="${1:-$(basename "$PWD")}"
OUT="pronto/$NOME.mp4"
mkdir -p pronto renders
npx --yes "hyperframes@$VERSAO" render --output renders/bruto.mp4
ffmpeg -y -v error -i renders/bruto.mp4 \
  -c:v libx264 -crf 19 -preset medium -pix_fmt yuv420p \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 \
  -af "loudnorm=I=-14:TP=-2.0:LRA=9" -ar 48000 -c:a aac -b:a 192k \
  -movflags +faststart "$OUT"
if [ -f ferramentas/medir.py ]; then
  python3 ferramentas/medir.py "$OUT" || echo "atenção: a medição ficou fora do alvo, veja a lista 'fora_do_alvo' acima"
else
  ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,duration -of csv=p=0 "$OUT"
fi
if [ -f ferramentas/folha_de_contato.py ]; then
  python3 ferramentas/folha_de_contato.py "$OUT" revisao/folha.jpg --quadros 12 || echo "atenção: não consegui gravar a folha de contato"
fi
echo "arquivo: $PWD/$OUT"
