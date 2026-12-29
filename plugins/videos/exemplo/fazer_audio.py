#!/usr/bin/env python3
"""Makes the sound of the example with no paid service: a cartoon "blip" voice, three effects and a music bed.

The voice here is not a person: each syllable is a short musical tone, so the example costs nothing
and still shows the real method (the mouth follows the loudness of the sound, the captions follow
the word timings). In a real video you swap these files for the takes of your own voice.

Writes, in assets/audio/:
    v01.mp3 ...  one file per line, the same file the video plays
    f01.json ... word timings of each line: [{"text", "start", "end"}], the format montar.py reads
    pop.mp3, vupt.mp3, visto.mp3, trilha.mp3

Needs: Python 3 and ffmpeg. Run it again only if you change the lines; the files are already here.
"""
import json
import math
import os
import random
import struct
import subprocess
import sys
import unicodedata
import wave

AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(AQUI, 'assets', 'audio')
TAXA = 48000
sys.path.insert(0, AQUI)
from falas import FALAS  # noqa: E402  (the lines live in one place, shared with montar.py)


def silabas(palavra):
    """Rough syllable count: groups of vowels."""
    limpa = unicodedata.normalize('NFD', palavra.lower())
    limpa = ''.join(c for c in limpa if c.isalpha() and unicodedata.category(c) != 'Mn')
    n, dentro = 0, False
    for c in limpa:
        vogal = c in 'aeiouy'
        if vogal and not dentro:
            n += 1
        dentro = vogal
    return max(1, n)


def tom(freq, dur, vol=0.5, ataque=0.012, queda=0.05, vibrato=0.0):
    """One syllable: a soft tone with two overtones and a quick fade in and out."""
    n = int(TAXA * dur)
    out = []
    for i in range(n):
        t = i / TAXA
        f = freq * (1 + vibrato * math.sin(2 * math.pi * 6 * t))
        fase = 2 * math.pi * f * t
        s = math.sin(fase) + 0.38 * math.sin(2 * fase) + 0.16 * math.sin(3 * fase)
        env = min(1.0, t / ataque) * min(1.0, (dur - t) / queda)
        out.append(vol * env * s / 1.54)
    return out


def silencio(dur):
    return [0.0] * int(TAXA * dur)


def gravar(nome, amostras):
    wav = os.path.join(SAIDA, nome + '.wav')
    with wave.open(wav, 'wb') as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(TAXA)
        w.writeframes(b''.join(struct.pack('<h', int(max(-1.0, min(1.0, x)) * 32000)) for x in amostras))
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', wav, '-c:a', 'libmp3lame', '-q:a', '2', os.path.join(SAIDA, nome + '.mp3')], check=True)
    os.remove(wav)


def fala(n, texto, base):
    """Blip speech for one line, with the exact time of every word."""
    rnd = random.Random(n * 97)
    audio, tempos = silencio(0.06), []
    for palavra in texto.split():
        ini = len(audio) / TAXA
        k = silabas(palavra)
        for i in range(k):
            ultima = i == k - 1
            freq = base * rnd.choice([1.0, 1.122, 1.26, 1.335, 1.498])
            dur = rnd.uniform(0.10, 0.135) + (0.06 if ultima else 0.0)
            vol = rnd.uniform(0.34, 0.5) if not ultima else rnd.uniform(0.44, 0.55)
            audio += tom(freq, dur, vol, vibrato=0.012)
            audio += silencio(0.035)
        fim = len(audio) / TAXA - 0.035
        tempos.append({'text': palavra, 'start': round(ini, 3), 'end': round(fim, 3)})
        audio += silencio(0.3 if palavra[-1] in '.!?' else (0.18 if palavra[-1] in ',;:' else 0.06))
    gravar('v%02d' % n, audio)
    json.dump(tempos, open(os.path.join(SAIDA, 'f%02d.json' % n), 'w', encoding='utf-8'), ensure_ascii=False)
    return len(audio) / TAXA


def efeitos():
    # pop: a quick rising blip
    n = int(TAXA * 0.16)
    gravar('pop', [0.5 * math.sin(2 * math.pi * (420 + 900 * i / n) * i / TAXA) * (1 - i / n) ** 2 for i in range(n)])
    # vupt: a short swish of filtered noise
    rnd, n, y, out = random.Random(7), int(TAXA * 0.34), 0.0, []
    for i in range(n):
        p = i / n
        y += (rnd.uniform(-1, 1) - y) * (0.06 + 0.5 * math.sin(math.pi * p))
        out.append(0.55 * y * math.sin(math.pi * p) ** 2)
    gravar('vupt', out)
    # visto: two notes going up
    gravar('visto', tom(660, 0.09, 0.42) + tom(990, 0.2, 0.42, queda=0.16))


def trilha(dur):
    """A calm bed: four chords, plucked, on a slow loop."""
    acordes = [(196.0, 246.9, 293.7), (164.8, 207.7, 246.9), (174.6, 220.0, 261.6), (146.8, 185.0, 220.0)]
    total = int(TAXA * dur)
    out = [0.0] * total
    passo, i = 0.42, 0
    while i * passo < dur:
        nota = acordes[(i // 6) % 4][(0, 1, 2, 1, 2, 1)[i % 6]] * (2 if i % 6 == 4 else 1)
        ini = int(i * passo * TAXA)
        for k, s in enumerate(tom(nota, 0.9, 0.2, ataque=0.008, queda=0.8)):
            if ini + k < total:
                out[ini + k] += s
        i += 1
    for k in range(total):                               # fade in and out
        t = k / TAXA
        out[k] *= min(1.0, t / 0.6) * min(1.0, (dur - t) / 1.2)
    gravar('trilha', out)


if __name__ == '__main__':
    os.makedirs(SAIDA, exist_ok=True)
    base = {'t': 262.0}
    for n, (quem, texto) in FALAS.items():
        print('fala %d: %.2f s' % (n, fala(n, texto, base[quem])))
    efeitos()
    trilha(16.0)
    print('pronto:', SAIDA)
