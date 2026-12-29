#!/usr/bin/env python3
"""Contact sheet: frames of a video side by side in one image, to review it at a glance.

    python3 folha_de_contato.py pronto/meu-video.mp4 revisao/folha.jpg
    python3 folha_de_contato.py pronto/meu-video.mp4 revisao/fecho.jpg --inicio 38 --fim 52 --quadros 12

Frames are taken at even steps between --inicio and --fim (default: the whole video), 6 per row,
each 360x640. Look at the sheet: is the character there in every frame, is the bottom of the frame
filled, is the caption readable, does anything cover the face?

Needs: ffmpeg and ffprobe. No other library.
"""
import argparse
import os
import subprocess
import sys


def duracao(arquivo):
    s = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', arquivo], capture_output=True, text=True)
    if s.returncode or not s.stdout.strip():
        sys.exit('não consegui ler o arquivo: ' + arquivo)
    return float(s.stdout)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description='Folha de contato de um vídeo.')
    ap.add_argument('video')
    ap.add_argument('saida')
    ap.add_argument('--quadros', type=int, default=12)
    ap.add_argument('--inicio', type=float, default=0.0)
    ap.add_argument('--fim', type=float, default=None)
    ap.add_argument('--colunas', type=int, default=6)
    a = ap.parse_args()
    fim = a.fim if a.fim is not None else duracao(a.video)
    if fim <= a.inicio or a.quadros < 1:
        sys.exit('confira --inicio, --fim e --quadros')
    passo = (fim - a.inicio) / a.quadros
    tempos = [a.inicio + passo * (i + 0.5) for i in range(a.quadros)]
    pasta = os.path.dirname(os.path.abspath(a.saida))
    os.makedirs(pasta, exist_ok=True)
    temporarios = []
    for i, t in enumerate(tempos):
        f = os.path.join(pasta, '.folha-%02d.png' % i)
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', '%.3f' % t, '-i', a.video, '-frames:v', '1', '-vf', 'scale=360:640', f], check=True)
        temporarios.append(f)
    linhas = (a.quadros + a.colunas - 1) // a.colunas
    entradas = []
    for f in temporarios:
        entradas += ['-i', f]
    filtro = ''.join('[%d:v]' % i for i in range(len(temporarios))) + 'concat=n=%d:v=1:a=0,tile=%dx%d:padding=6:color=0x202020' % (len(temporarios), a.colunas, linhas)
    subprocess.run(['ffmpeg', '-y', '-v', 'error'] + entradas + ['-filter_complex', filtro, '-frames:v', '1', '-q:v', '3', a.saida], check=True)
    for f in temporarios:
        os.remove(f)
    print('folha:', a.saida)
    print('tempos (s):', ' '.join('%.1f' % t for t in tempos))
