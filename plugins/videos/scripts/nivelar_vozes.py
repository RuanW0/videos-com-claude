#!/usr/bin/env python3
"""Levels the voice takes of a project, so every line plays at the same loudness.

    python3 nivelar_vozes.py <project-folder> [line numbers...]

Reads   assets/audio/gen/fNN.mp3   (the take as it came from the recorder or the voice generator)
        assets/audio/gen/fNN.json  (word timings, when the generator gave them)
Writes  assets/audio/vNN.mp3       (levelled to -18 LUFS; the file the video plays)
        assets/audio/fNN.json      (copied)

With line numbers, only those lines are redone and nothing else is touched. The takes in gen/
are never changed, so a line can be levelled again without generating it again.

Needs: ffmpeg.
"""
import glob
import os
import re
import shutil
import subprocess
import sys

ALVO = -18.0


def lufs(arquivo):
    e = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', arquivo, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    achado = re.findall(r'I:\s+(-?[\d.]+) LUFS', e)
    return float(achado[-1]) if achado else None


if __name__ == '__main__':
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    audio = os.path.join(sys.argv[1], 'assets', 'audio')
    so = {int(x) for x in sys.argv[2:]}
    tomadas = sorted(glob.glob(os.path.join(audio, 'gen', 'f[0-9][0-9].mp3')))
    if not tomadas:
        sys.exit('nenhuma tomada em %s/gen/ (esperado: f01.mp3, f02.mp3, ...)' % audio)
    for f in tomadas:
        n = int(os.path.basename(f)[1:3])
        if so and n not in so:
            continue
        medido = lufs(f)
        if medido is None or medido < -60:
            print('fala %02d: sem som para medir, pulada' % n)
            continue
        ganho = round(ALVO - medido, 2)
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f, '-af', 'volume=%sdB,alimiter=limit=0.84' % ganho, '-ar', '48000',
                        '-c:a', 'libmp3lame', '-q:a', '2', os.path.join(audio, 'v%02d.mp3' % n)], check=True)
        tempos = f[:-4] + '.json'
        if os.path.exists(tempos):
            shutil.copy(tempos, os.path.join(audio, 'f%02d.json' % n))
        print('fala %02d: %.1f LUFS, ganho %+.2f dB%s' % (n, medido, ganho, '' if os.path.exists(tempos) else ' (sem tempos de palavra)'))
