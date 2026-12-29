#!/usr/bin/env python3
"""Mouth sync driven by the real sound of each voice line.

The mouth follows the loudness of the recorded line, frame by frame: closed in the gaps and on
stop consonants, half open on soft sounds, wide open on stressed vowels. Nothing is guessed from
the text, so it works with any voice and any language.

Needs: Python 3 and ffmpeg on the PATH. The `meia` command also needs Pillow.

Use from a video generator (montar.py):

    import sys; sys.path.insert(0, 'ferramentas')
    from boca_sync import estados
    for t, nivel in estados('assets/audio/v01.mp3'):   # t in seconds from the start of the file
        ...                                           # nivel: 0 closed, 1 half, 2 open

    estados(..., niveis=2) returns only 0 and 1 (closed / open), for characters that have two
    mouth images. Detailed human-looking faces should stay with two levels.

Look at a schedule next to its sound:

    python3 boca_sync.py ver assets/audio/v01.mp3

Print the schedule as JSON:

    python3 boca_sync.py assets/audio/v01.mp3 [2|3]

Half-open image out of the two you already have (simple faces only):

    python3 boca_sync.py meia fechada.png aberta.png meia.png [fator]
"""
import array
import subprocess
import sys

TAXA = 16000


def _pcm(caminho):
    bruto = subprocess.run(['ffmpeg', '-v', 'error', '-i', caminho, '-ac', '1', '-ar', str(TAXA), '-f', 's16le', '-'],
                           capture_output=True, check=True).stdout
    a = array.array('h')
    a.frombytes(bruto[:len(bruto) // 2 * 2])
    return a


def envelope(caminho, fps=30, janela=0.045):
    """Loudness (RMS) per video frame, 0..1 relative to the loud vowels of this same line."""
    pcm = _pcm(caminho)
    passo, meia = TAXA / fps, int(TAXA * janela / 2)
    n = int(len(pcm) / passo) + 1
    env = []
    for i in range(n):
        c = int(i * passo + passo / 2)
        tr = pcm[max(0, c - meia):c + meia]
        env.append((sum(x * x for x in tr) / len(tr)) ** 0.5 if tr else 0.0)
    vozes = sorted(v for v in env if v > 0)
    if not vozes:
        return [0.0] * n
    ref = vozes[int(len(vozes) * 0.9)] or 1.0
    return [min(1.0, v / ref) for v in env]


def estados(caminho, fps=30, niveis=3, adianta=0.03, abre=0.5, meio=0.16, minimo=2, teto_aberta=0.4, vale=0.72):
    """[(t, nivel)] with every change of mouth level for one voice line.

    adianta: the mouth moves this much before the sound (it reads as tighter sync).
    minimo: frames a level must last (no one-frame flicker).
    teto_aberta: a mouth held open longer than this dips for a beat, so long vowels still move.
    vale: a dip to this fraction of the peaks on both sides counts as the gap between two syllables.
    """
    env = envelope(caminho, fps)
    lim = (meio, abre) if niveis == 3 else ((meio + abre) / 2,)
    niv, atual = [], 0
    for v in env:
        alvo = sum(1 for x in lim if v >= x)
        if alvo < atual and v >= lim[atual - 1] * 0.8:      # hysteresis on the way down
            alvo = atual
        atual = alvo
        niv.append(atual)
    # drop runs shorter than `minimo` frames (keep real closures between two open runs)
    i = 0
    while i < len(niv):
        j = i
        while j < len(niv) and niv[j] == niv[i]:
            j += 1
        if j - i < minimo and i > 0 and j < len(niv) and not (niv[i] == 0 and niv[i - 1] and niv[j]):
            for k in range(i, j):
                niv[k] = niv[i - 1]
        i = j
    # syllable valleys inside a loud run: the sound dips between two syllables without going quiet
    topo = max(niv) if niv else 0
    if topo:
        k = 2
        while k < len(niv) - 3:
            if niv[k] == topo and niv[k - 1] == topo and niv[k + 2] == topo and env[k] <= min(env[k - 2:k + 3]):
                antes, depois = max(env[max(0, k - 4):k]), max(env[k + 1:k + 5])
                if env[k] < vale * antes and env[k] < vale * depois:
                    niv[k] = niv[k + 1] = topo - 1
                    k += 3
                    continue
            k += 1
    # a long open hold breathes: one dip per `teto_aberta`
    dip = int(teto_aberta * fps)
    if topo:
        corre = 0
        for k in range(len(niv)):
            corre = corre + 1 if niv[k] == topo else 0
            if corre > dip and k + 2 < len(niv) and niv[k + 1] == topo and niv[k + 2] == topo:
                niv[k] = niv[k + 1] = topo - 1
                corre = 0
    for k in range(1, len(niv) - 1):                      # no single-frame level left behind
        if niv[k] != niv[k - 1] and niv[k] != niv[k + 1]:
            niv[k] = niv[k - 1]
    ev, ant = [], 0
    for k, n in enumerate(niv):
        if n != ant:
            ev.append((round(max(0.0, k / fps - adianta), 3), n))
            ant = n
    if ant:
        ev.append((round(len(niv) / fps, 3), 0))
    return ev


def meia_boca(fechada, aberta, saida, fator=0.55, limiar=26, pad=18, pena=7, area_max=0.015):
    """Half-open mouth: the open mouth squashed towards the upper lip, pasted over the closed image.

    Only for simple faces where the two images differ in the mouth alone. On a detailed face the two
    images differ around the jaw and nose too and the squash tears the face: the guard below refuses
    those. Always look at the result before using it.
    """
    from PIL import Image, ImageChops, ImageFilter, ImageDraw
    a, b = Image.open(fechada).convert('RGBA'), Image.open(aberta).convert('RGBA')
    if a.size != b.size:
        b = b.resize(a.size, Image.LANCZOS)
    dif = ImageChops.difference(a, b).convert('L').filter(ImageFilter.GaussianBlur(3)).point(lambda p: 255 if p > limiar else 0)
    caixa = dif.getbbox()
    if not caixa:
        raise SystemExit('as duas imagens são iguais: ' + fechada)
    x0, y0, x1, y1 = caixa
    if (x1 - x0) * (y1 - y0) > area_max * a.width * a.height:
        raise SystemExit('diferença grande demais para espremer (rosto detalhado): use só dois níveis em ' + fechada)
    x0, y0, x1, y1 = max(0, x0 - pad), max(0, y0 - pad), min(a.width, x1 + pad), min(a.height, y1 + pad)
    alto = y1 - y0
    novo = max(2, int(alto * fator))
    recorte = b.crop((x0, y0, x1, y1)).resize((x1 - x0, novo), Image.LANCZOS)
    mascara = Image.new('L', (x1 - x0, novo), 0)
    ImageDraw.Draw(mascara).rounded_rectangle((pena, pena, x1 - x0 - pena, novo - pena), radius=max(4, novo // 4), fill=255)
    mascara = mascara.filter(ImageFilter.GaussianBlur(pena))
    out = a.copy()
    out.paste(recorte, (x0, y0), mascara)
    out.save(saida)
    return (x0, y0, x1, y1)


def _ver(caminho, niveis=3):
    env, ev = envelope(caminho), estados(caminho, niveis=niveis)
    niv, k = [], 0
    for i in range(len(env)):
        while k < len(ev) and ev[k][0] <= i / 30 + 0.03:
            k += 1
        niv.append(ev[k - 1][1] if k else 0)
    marca = '_oO' if niveis == 3 else '_O'
    for i in range(0, len(env), 30):
        print('%5.1fs  som  %s' % (i / 30, ''.join(' .:-=+*#%@'[min(9, int(v * 9.99))] for v in env[i:i + 30])))
        print('        boca %s' % ''.join(marca[n] for n in niv[i:i + 30]))
    print('%d mudanças em %.2f s' % (len(ev), len(env) / 30))


if __name__ == '__main__':
    if len(sys.argv) >= 5 and sys.argv[1] == 'meia':
        print(meia_boca(sys.argv[2], sys.argv[3], sys.argv[4], float(sys.argv[5]) if len(sys.argv) > 5 else 0.55))
    elif len(sys.argv) >= 3 and sys.argv[1] == 'ver':
        _ver(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 3)
    elif len(sys.argv) >= 2:
        import json
        print(json.dumps(estados(sys.argv[1], niveis=int(sys.argv[2]) if len(sys.argv) > 2 else 3)))
    else:
        print(__doc__)
