#!/usr/bin/env python3
"""Measures a finished video and says whether it is inside the targets.

    python3 medir.py pronto/meu-video.mp4

Prints JSON: size, frame rate, duration, integrated loudness (LUFS), true peak (dBTP) and a list
of what is outside the target. Targets: 1080x1920, 30 fps, -15 to -13 LUFS, true peak at or
under -1.5 dBTP, 20 to 90 seconds (shorter is fine for a test, it only warns).

Needs: ffmpeg and ffprobe.
"""
import json
import re
import subprocess
import sys


def medir(arquivo):
    s = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height,r_frame_rate',
                        '-show_entries', 'format=duration', '-of', 'json', arquivo], capture_output=True, text=True)
    if s.returncode:
        sys.exit('não consegui ler o arquivo: ' + arquivo)
    d = json.loads(s.stdout)
    v = d['streams'][0]
    num, den = v['r_frame_rate'].split('/')
    fps = round(int(num) / int(den), 2)
    dur = round(float(d['format']['duration']), 2)
    e = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', arquivo, '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    resumo = e[e.rfind('Summary:'):]
    lufs = re.search(r'I:\s+(-?[\d.]+) LUFS', resumo)
    pico = re.search(r'Peak:\s+(-?[\d.]+) dBFS', resumo)
    lufs = float(lufs.group(1)) if lufs else None
    pico = float(pico.group(1)) if pico else None
    fora = []
    if (v['width'], v['height']) != (1080, 1920):
        fora.append('tamanho %dx%d (o alvo é 1080x1920)' % (v['width'], v['height']))
    if fps != 30:
        fora.append('%s quadros por segundo (o alvo é 30)' % fps)
    if lufs is None:
        fora.append('sem som para medir')
    elif not -15.0 <= lufs <= -13.0:
        fora.append('volume %.1f LUFS (o alvo é perto de -14)' % lufs)
    if pico is not None and pico > -1.5:
        fora.append('pico %.1f dBTP (o alvo é -1,5 ou menos)' % pico)
    avisos = []
    if dur < 20:
        avisos.append('vídeo de %.1f s: curto para postar, normal para um teste' % dur)
    if dur > 90:
        avisos.append('vídeo de %.1f s: longo para um reel' % dur)
    return {'arquivo': arquivo, 'largura': v['width'], 'altura': v['height'], 'fps': fps, 'duracao_s': dur,
            'volume_lufs': lufs, 'pico_dbtp': pico, 'fora_do_alvo': fora, 'avisos': avisos, 'ok': not fora}


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    r = medir(sys.argv[1])
    print(json.dumps(r, ensure_ascii=False, indent=2))
    sys.exit(0 if r['ok'] else 1)
