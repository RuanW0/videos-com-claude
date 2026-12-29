#!/usr/bin/env python3
"""__NOME__: builds index.html and compositions/ from the voice files.

The voice is the clock. Every card, sound, camera move and mouth change is placed from the word
timings in assets/audio/fNN.json and from the loudness of assets/audio/vNN.mp3. Change a line,
make the audio again, run this file again: everything moves with the new timing.

    python3 montar.py
    npx --yes hyperframes@0.10.15 check --json --safe-zone reels      # must say 0 errors
    ./finalizar.sh                                                    # render + loudness

Rebuilding erases edits made by hand in the generated HTML: change this file, not the output.

This is the skeleton. Sections 1, 3, 5, 6 and 7 stay almost the same in every video.
Sections 2 (beats) and 4 (the scene) are rewritten for each video: a new world every time.

World of this video (write it here and in ../mundos.md): ...
"""
import html
import json
import os
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
A = lambda *p: os.path.join(AQUI, *p)                    # noqa: E731
sys.path.insert(0, A('ferramentas'))
sys.path.insert(0, AQUI)
from boca_sync import estados   # noqa: E402  mouth levels read from the sound
from falas import FALAS         # noqa: E402  {n: (who, text)}


def r2(x):
    return round(x, 2)


# ───────────────────────── 1. script and clock ─────────────────────────
ANTES = {}                           # silence before a line, when it is not the default: {3: 0.8}
PADRAO = 0.35                        # default silence before each line
RABO = 2.5                           # the last frame holds this long: the closing card needs 2 s or more to be read
NIVEIS = 2                           # mouth images of the character: 2 (closed, open) or 3 (closed, half, open)

faltam = [n for n in FALAS if not os.path.exists(A('assets/audio/v%02d.mp3' % n))]
if faltam:
    sys.exit('Falta o áudio das falas %s em assets/audio/ (vNN.mp3). Faça as vozes antes de montar.' % faltam)


def dur(arquivo):
    saida = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', A('assets/audio', arquivo)],
                           capture_output=True, text=True).stdout
    return float(saida)


D = {n: dur('v%02d.mp3' % n) for n in FALAS}
SEM_TEMPOS = []


def palavras(n):
    """Word timings of line n. From fNN.json when it exists; otherwise spread over the sound by word length."""
    esperado = FALAS[n][1].split()
    arquivo = A('assets/audio/f%02d.json' % n)
    if os.path.exists(arquivo):
        p, dentro = [], False
        for x in json.load(open(arquivo, encoding='utf-8')):          # stage directions like [whispers] are not spoken: dropped
            dentro = dentro or x['text'].startswith('[')
            if not dentro:
                p.append(x)
            dentro = dentro and not x['text'].endswith(']')
        assert [x['text'] for x in p] == esperado, ('the words in f%02d.json are not the words of the line' % n, [x['text'] for x in p], esperado)
        return p
    SEM_TEMPOS.append(n)
    voz = [tt for tt, nivel in estados(A('assets/audio/v%02d.mp3' % n), niveis=2)]
    ini, fim = (voz[0], voz[-1]) if voz else (0.0, D[n])
    total, t, out = sum(len(x) + 1 for x in esperado), ini, []
    for x in esperado:
        passo = (fim - ini) * (len(x) + 1) / total
        out.append({'text': x, 'start': r2(t), 'end': r2(t + passo)})
        t += passo
    return out


P = {n: palavras(n) for n in FALAS}
T, E, t = {}, {}, 0.0                # T[n]: when line n starts in the video; E[n]: when its last word ends
for n in FALAS:
    T[n] = r2(t + ANTES.get(n, PADRAO))
    E[n] = r2(T[n] + min(P[n][-1]['end'], D[n]))
    t = E[n]
ULTIMA = max(FALAS)
FIM = r2(E[ULTIMA] + RABO)


def w(n, i, mais=0.0):
    """Moment in the video when word i of line n starts (i counts from 0)."""
    return r2(T[n] + P[n][min(i, len(P[n]) - 1)]['start'] + mais)


# ───────────────────────── 2. beats: what happens on which word ─────────────────────────
# One name per moment. Something must change on screen every 2 to 3 seconds.
CARTAO = w(1, 1)                     # sample: a card pops in on the second word of line 1
SELO = r2(E[ULTIMA] + 0.35)          # closing card, held to the last frame


# ───────────────────────── 3. helpers ─────────────────────────
def troca(texto, valores):
    """Fill @@NAME@@ marks in a block of CSS, HTML or JS."""
    for k, v in valores.items():
        texto = texto.replace('@@%s@@' % k, str(v))
    assert '@@' not in texto, texto[texto.index('@@'):texto.index('@@') + 40]
    return texto


def cena(nome, css, corpo, js):
    """One scene file. Styles, markup and script go inside <template>; the root is styled as #root."""
    doc = ('<template>\n<style>\n#root{position:absolute;inset:0;overflow:hidden;font-family:\'Nunito\',sans-serif;color:#fff}\n'
           '#root *{box-sizing:border-box;margin:0}\n' + css + '\n</style>\n'
           '<div id="root" data-composition-id="' + nome + '" data-width="1080" data-height="1920">\n' + corpo + '\n</div>\n'
           '<script>\n(() => {\nconst tl = gsap.timeline({ paused: true });\n' + js +
           '\nwindow.__timelines["' + nome + '"] = tl;\n})();\n</script>\n</template>\n')
    os.makedirs(A('compositions'), exist_ok=True)
    open(A('compositions', nome + '.html'), 'w', encoding='utf-8').write(doc)


def host(nome, inicio, d, faixa, z, tipo='graphics'):
    return ('<div id="%s" data-composition-id="%s" data-composition-src="compositions/%s.html" data-start="%s" data-duration="%s" '
            'data-track-index="%d" data-track-kind="%s" data-width="1080" data-height="1920" style="z-index:%d"></div>'
            % (nome, nome, nome, inicio, r2(d), faixa, tipo, z))


SONS, LIVRE = [], {}


def som(ident, arquivo, t0, vol, d=None):
    """One <audio>, on the first lane that is free at t0. Every <audio> needs an id. Skips a file that is not there."""
    if not os.path.exists(A('assets/audio', arquivo)):
        print('aviso: som que não existe, deixado de fora:', arquivo)
        return
    d = r2(d if d else dur(arquivo))
    t0 = r2(max(0, t0))
    if t0 + d > FIM:
        d = r2(FIM - t0 - 0.02)
    faixa = 12
    while LIVRE.get(faixa, -1) > t0:
        faixa += 1
    LIVRE[faixa] = t0 + d
    SONS.append('<audio id="%s" class="clip" src="assets/audio/%s" data-start="%s" data-duration="%s" data-volume="%s" data-track-index="%d"></audio>'
                % (ident, arquivo, t0, d, vol, faixa))


def boca(n):
    """Mouth of line n: [moment, level] pairs read from the loudness of the file the video plays."""
    return [[r2(T[n] + tt), nivel] for tt, nivel in estados(A('assets/audio/v%02d.mp3' % n), niveis=NIVEIS) + [(D[n] + 0.05, 0)]]


# ───────────────────────── 4. the scene ─────────────────────────
# Rules of the screen: the character is always there; the lower part of the frame is never empty;
# what must be read stays between y 288 and y 1248 and is 30 px or larger; captions own y 1120 to 1320.
TEM_BONECO = all(os.path.exists(A('assets/img', f)) for f in ('boneco-fechada.png', 'boneco-aberta.png'))
if TEM_BONECO:
    # the same drawing twice, only the mouth differs: boca-0 closed, boca-1 open
    BONECO = ('<img id="boca-0" class="boneco" src="assets/img/boneco-fechada.png" alt="">\n'
              '<img id="boca-1" class="boneco" src="assets/img/boneco-aberta.png" alt="" style="opacity:0">')
else:
    # placeholder drawn in code, until the character images exist
    BONECO = """<svg id="provisorio" class="boneco" viewBox="0 0 700 860">
  <rect x="90" y="60" width="520" height="800" rx="250" fill="#2F7F86"/>
  <circle cx="250" cy="330" r="46" fill="#FFFFFF"/><circle cx="450" cy="330" r="46" fill="#FFFFFF"/>
  <circle cx="256" cy="336" r="20" fill="#2B2118"/><circle cx="456" cy="336" r="20" fill="#2B2118"/>
  <g id="boca-0"><path d="M290 480 Q350 520 410 480" fill="none" stroke="#2B2118" stroke-width="16" stroke-linecap="round"/></g>
  <g id="boca-1" opacity="0"><ellipse cx="350" cy="492" rx="56" ry="46" fill="#2B2118"/><ellipse cx="350" cy="516" rx="30" ry="14" fill="#F2777A"/></g>
</svg>"""

CSS = """
#cam{position:absolute;inset:0;transform-origin:540px 520px}
#fundo{position:absolute;inset:0;background:#24475E}
#chao{position:absolute;left:0;top:1380px;width:1080px;height:540px;background:#8C5A3C;border-top:20px solid #6E4129}
.boneco{position:absolute;left:190px;top:540px;width:700px;height:860px;object-fit:contain;object-position:50% 100%}
.cartao{position:absolute;opacity:0;border-radius:26px;background:#FFF8EA;color:#1D2B36;font-family:'Oswald',sans-serif;font-weight:700;text-align:center}
#cartao{left:190px;top:310px;width:700px;height:150px;font-size:76px;line-height:150px}
#selo{left:170px;top:306px;width:680px;height:200px;background:#C8322F;color:#FFF8EA;border:10px solid #FFF8EA}
#selo-1{font-size:80px;line-height:100px;padding-top:14px}
#selo-2{font-family:'Nunito',sans-serif;font-weight:800;font-size:32px;line-height:40px}
"""

CORPO = troca("""
<div id="cam" data-layout-allow-overflow>
  <div id="fundo"></div>
  @@BONECO@@
  <div id="chao"></div>
</div>
<div id="cartao" class="cartao">TROQUE ESTE CARTÃO</div>
<div id="selo" class="cartao"><div id="selo-1">FECHAMENTO</div><div id="selo-2">mostre aqui o que a pessoa recebe</div></div>
""", dict(BONECO=BONECO))

JS = troca("""
const pop = (t, sel, rot = 0) => tl.fromTo(sel, { opacity: 0, scale: 0.5, rotation: rot - 10, y: 0 }, { opacity: 1, scale: 1, rotation: rot, duration: 0.3, ease: 'back.out(2.2)', immediateRender: false }, t);
const sai = (t, sel) => tl.to(sel, { opacity: 0, y: -40, duration: 0.2, ease: 'power2.in' }, t);

// the first frame already moves
tl.fromTo('.boneco', { y: 120 }, { y: 0, duration: 0.45, ease: 'back.out(1.6)' }, 0);

pop(@@CARTAO@@, '#cartao', -3);
tl.to('#cam', { scale: 1.08, duration: 0.35, ease: 'power2.out' }, @@CARTAO@@);

// what leaves is gone before what comes in
sai(@@SELO@@ - 0.3, '#cartao');
tl.to('#cam', { scale: 1, duration: 0.3, ease: 'power2.inOut' }, @@SELO@@ - 0.3);
pop(@@SELO@@, '#selo', -3);

// mouth, from the sound of each line: [moment, level]
const BOCA = @@BOCA@@;
BOCA.forEach(([t, n]) => [...Array(@@NIVEIS@@).keys()].forEach((k) => tl.set('#boca-' + k, { opacity: k === n ? 1 : 0 }, t)));
""", dict(CARTAO=CARTAO, SELO=SELO, NIVEIS=NIVEIS, BOCA=json.dumps([x for n in FALAS for x in boca(n)])))

cena('filme', CSS, CORPO, JS)


# ───────────────────────── 5. captions: up to 3 words at a time, one word in colour ─────────────────────────
def grupos(n, maximo=3):
    """Split a line into caption groups: break after punctuation or every `maximo` words."""
    out, atual = [], []
    for i, p in enumerate(P[n]):
        atual.append(i)
        if len(atual) == maximo or p['text'][-1] in '.,!?;:':
            out.append(atual)
            atual = []
    if atual:
        out.append(atual)
    return out


CSS_CAP = """
.cap{position:absolute;left:120px;right:120px;top:1120px;height:196px;display:flex;align-items:flex-start;justify-content:center;text-align:center}
.cap span{display:inline-block;max-width:760px;font-weight:900;font-size:66px;line-height:1.1;color:#FFFFFF;-webkit-text-stroke:12px #14212B;paint-order:stroke fill;text-shadow:0 6px 0 #14212B;text-wrap:balance}
.cap em{font-style:normal;color:#FFE66D}
"""
# The band is y 1120 to 1320. The text starts at the top of it, so a one-line caption also stays
# above 1248, the lowest point the apps leave clear. All captions live in one file, on one track.
caps, pulos, k = [], [], 0
for n in FALAS:
    gs = grupos(n)
    for j, g in enumerate(gs):
        ini = w(n, g[0])
        fim = w(n, gs[j + 1][0]) if j + 1 < len(gs) else r2(E[n] + (RABO - 0.02 if n == ULTIMA else 0.25))
        forte = max(g, key=lambda i: len(P[n][i]['text']))            # the longest word of the group gets the colour
        marcado = ' '.join(('<em>%s</em>' if i == forte else '%s') % html.escape(P[n][i]['text']) for i in g)
        caps.append('<div id="cap-%d" class="clip cap" data-start="%s" data-duration="%s" data-track-index="1"><span id="cap-%d-in">%s</span></div>'
                    % (k, ini, r2(fim - ini), k, marcado))
        # each caption pops in on its first word
        pulos.append("tl.fromTo('#cap-%d-in', { scale: 0.86 }, { scale: 1, duration: 0.12, ease: 'back.out(2)', immediateRender: false }, %s);" % (k, ini))
        k += 1
cena('legendas', CSS_CAP, '\n'.join(caps), '\n'.join(pulos))


# ───────────────────────── 6. sound: one for every action, music low ─────────────────────────
# Put the effect files in assets/audio/ and name them here. A file that is not there is skipped.
for n in FALAS:
    som('fala-%d' % n, 'v%02d.mp3' % n, T[n], 1)
som('trilha', 'trilha.mp3', 0, 0.3, FIM - 0.02)
som('s-cartao', 'pop.mp3', CARTAO, 0.5)
som('s-selo', 'pop.mp3', SELO, 0.6)


# ───────────────────────── 7. root: scene hosts and audio only ─────────────────────────
HOSTS = [host('filme', 0, FIM, 1, 1), host('legendas', 0, FIM, 8, 20, 'captions')]
INDEX = troca("""<!doctype html>
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #24475E; }
      #root { position: relative; width: 1080px; height: 1920px; overflow: hidden; background: #24475E; }
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="@@FIM@@" data-width="1080" data-height="1920">
      @@HOSTS@@
      @@SONS@@
    </div>
    <script>
      window.__timelines = window.__timelines || {};
      window.__timelines["main"] = gsap.timeline({ paused: true });
    </script>
  </body>
</html>
""", dict(FIM=FIM, HOSTS='\n      '.join(HOSTS), SONS='\n      '.join(SONS)))
open(A('index.html'), 'w', encoding='utf-8').write(INDEX)
print('falas (inicio, fim):', {n: (T[n], E[n]) for n in FALAS})
if SEM_TEMPOS:
    print('aviso: falas sem tempos de palavra (fNN.json):', SEM_TEMPOS, '- as legendas dessas falas foram distribuídas por estimativa; confira no vídeo')
print('duracao:', FIM, 's |', k, 'legendas |', len(SONS), 'sons | personagem:', 'imagens' if TEM_BONECO else 'provisório, desenhado em código')
