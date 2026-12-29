#!/usr/bin/env python3
"""Strip of close-up frames of one line, 0.1 s apart, next to the mouth level the sound asks for.

    python3 tira_da_boca.py pronto/meu-video.mp4 assets/audio/v03.mp3 12.4 revisao/tira-fala-3.jpg \
        --caixa 300,700,480,480 [--niveis 2]

    12.4            second of the video where this line starts (montar.py prints it)
    --caixa x,y,l,a the square around the face, in pixels of the 1080x1920 frame

Prints one letter per frame, in the order of the strip: _ closed, o half, O open. Compare the
letters with the mouths in the image: they must agree. This is the check that catches a mouth
that opens late or stays open in a pause. Use it on lines where the camera is still: when the
camera moves, the face leaves the box.

Needs: ffmpeg, ffprobe and boca_sync.py in the same folder.
"""
import argparse
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from boca_sync import envelope, estados  # noqa: E402

if __name__ == '__main__':
    ap = argparse.ArgumentParser(description='Tira de quadros da boca de uma fala.')
    ap.add_argument('video')
    ap.add_argument('audio')
    ap.add_argument('inicio', type=float)
    ap.add_argument('saida')
    ap.add_argument('--caixa', default='240,560,600,600')
    ap.add_argument('--niveis', type=int, default=3, choices=(2, 3))
    ap.add_argument('--colunas', type=int, default=13)
    a = ap.parse_args()
    x, y, larg, alt = (int(v) for v in a.caixa.split(','))
    ev = estados(a.audio, niveis=a.niveis)
    n = int(len(envelope(a.audio)) / 30 / 0.1) + 1
    pasta = os.path.dirname(os.path.abspath(a.saida))
    os.makedirs(pasta, exist_ok=True)
    marca, letras, temporarios = ('_O' if a.niveis == 2 else '_oO'), '', []
    for j in range(n):
        t = round((a.inicio + 0.1 * j) * 30) / 30                       # the frame whose timestamp is t
        f = os.path.join(pasta, '.tira-%03d.png' % j)
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', '%.4f' % max(0, t - 0.004), '-i', a.video, '-frames:v', '1',
                        '-vf', 'crop=%d:%d:%d:%d,scale=200:200' % (larg, alt, x, y), f], check=True)
        temporarios.append(f)
        # montar.py rounds every mouth change to the hundredth of a second; do the same here
        nivel = ([v for tt, v in ev if round(a.inicio + tt, 2) <= t + 1e-6] or [0])[-1]
        letras += marca[nivel]
    linhas = (n + a.colunas - 1) // a.colunas
    entradas = []
    for f in temporarios:
        entradas += ['-i', f]
    filtro = ''.join('[%d:v]' % i for i in range(n)) + 'concat=n=%d:v=1:a=0,tile=%dx%d:padding=4:color=0x202020' % (n, a.colunas, linhas)
    subprocess.run(['ffmpeg', '-y', '-v', 'error'] + entradas + ['-filter_complex', filtro, '-frames:v', '1', '-q:v', '3', a.saida], check=True)
    for f in temporarios:
        os.remove(f)
    print('tira:', a.saida)
    for i in range(0, n, a.colunas):
        print('linha %d: %s' % (i // a.colunas + 1, letras[i:i + a.colunas]))
