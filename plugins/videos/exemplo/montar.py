#!/usr/bin/env python3
"""Example video: builds index.html and compositions/ from the voice files.

The voice is the clock. Every card, sound, camera move and mouth change is placed from the word
timings in assets/audio/fNN.json and from the loudness of assets/audio/vNN.mp3. Change a line,
make the audio again, run this file again: everything moves with the new timing.

    python3 montar.py
    npx --yes hyperframes@0.10.15 check --json --safe-zone reels      # must say 0 errors
    ./finalizar.sh                                  # render + loudness

Rebuilding erases edits made by hand in the generated HTML: change this file, not the output.

World of this example (do not reuse it in your next video): a paper-cut workshop, Tico behind a
wooden desk, cards pinned above his head. 1080x1920, 30 fps.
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
ANTES = {1: 0.4, 2: 0.35, 3: 0.5}    # silence before each line: room for what happens between lines
RABO = 2.7                           # the last frame holds this long: the closing card needs 2 s or more to be read
NIVEIS = 3                           # mouth drawings of the character: closed, half, open


def palavras(n):
    """Word timings of line n. They must match the text of the line, word for word."""
    p = json.load(open(A('assets/audio/f%02d.json' % n), encoding='utf-8'))
    esperado = FALAS[n][1].split()
    assert [x['text'] for x in p] == esperado, (n, [x['text'] for x in p], esperado)
    return p


def dur(arquivo):
    saida = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', A('assets/audio', arquivo)],
                           capture_output=True, text=True).stdout
    return float(saida)


P = {n: palavras(n) for n in FALAS}
D = {n: dur('v%02d.mp3' % n) for n in FALAS}
T, E, t = {}, {}, 0.0                # T[n]: when line n starts in the video; E[n]: when its last word ends
for n in FALAS:
    T[n] = r2(t + ANTES[n])
    E[n] = r2(T[n] + min(P[n][-1]['end'], D[n]))
    t = E[n]
FIM = r2(E[max(FALAS)] + RABO)


def w(n, i, mais=0.0):
    """Moment in the video when word i of line n starts."""
    return r2(T[n] + P[n][i]['start'] + mais)


# ───────────────────────── 2. beats: what happens on which word ─────────────────────────
RELOGIO = r2(T[1] - 0.25)            # the clock card comes in just before he speaks
CORTES = [w(1, 1), w(1, 3), w(1, 5)]            # "vídeo", "tomava", "tarde": three strips fall on the pile
TROCA = r2(T[2] - 0.3)               # the pain cards leave, the three files come in
ARQ = [w(2, 2), w(2, 7), w(2, 9)]               # "escrevo", "Claude", "monta"
ZOOM = w(2, 7, -0.1)                 # push in on "Claude Code"
LISTA = r2(T[3] - 0.3)               # the files leave, then the checklist comes in
VISTOS = [w(3, 1), w(3, 3), w(3, 6)]            # "confiro", "cena", "publicar."
SELO = r2(E[3] + 0.35)               # closing stamp, after the checklist is gone
PISCA = [1.7, 4.3, 7.6, 10.2, 13.1]  # eye blinks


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
    """One <audio>, on the first lane that is free at t0. Every <audio> needs an id."""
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
CSS = """
#cam{position:absolute;inset:0;transform-origin:540px 520px}
#parede{position:absolute;inset:0;background:#1F6F78}
#sol{position:absolute;left:640px;top:120px;width:620px;height:620px;border-radius:50%;background:#F7C948}
.morro{position:absolute;border-radius:50%;background:#2A8C82}
#m1{left:-260px;top:900px;width:900px;height:900px}
#m2{left:520px;top:980px;width:900px;height:900px;background:#35A08F}
.papel{box-shadow:0 10px 0 rgba(0,0,0,.18)}
#tico{position:absolute;left:260px;top:560px;width:560px;height:900px;overflow:visible}
#mesa{position:absolute;left:0;top:1380px;width:1080px;height:540px;background:#B9713C;border-top:22px solid #8E4F22}
.veio{position:absolute;left:0;width:1080px;height:8px;background:#A66230}
#note{position:absolute;left:70px;top:1470px;width:360px;height:230px;border-radius:22px;background:#22313F;border:14px solid #33475B}
#tela{position:absolute;inset:14px;border-radius:8px;background:#7BE0C3}
#caneca{position:absolute;left:800px;top:1500px;width:150px;height:170px;border-radius:14px 14px 40px 40px;background:#F25F5C}
#asa{position:absolute;left:930px;top:1530px;width:70px;height:90px;border-radius:0 50px 50px 0;border:20px solid #F25F5C;border-left:0}
#vaso{position:absolute;left:500px;top:1620px;width:170px;height:150px;border-radius:10px 10px 50px 50px;background:#F4E9D8}
.folha{position:absolute;width:70px;height:150px;border-radius:70px 0 70px 0;background:#3FB984}
#f1{left:500px;top:1490px}
#f2{left:580px;top:1470px;background:#2FA372}
#f3{left:560px;top:1510px;width:60px;height:120px;background:#52C795}
.lembrete{position:absolute;width:150px;height:150px;background:#FFE66D}
#l1{left:90px;top:1740px}
#l2{left:270px;top:1760px;background:#FF9F68}
#l3{left:760px;top:1730px;background:#9BE7FF}
.cartao{position:absolute;opacity:0;border-radius:26px;background:#FFF8EA;color:#1D2B36;font-family:'Oswald',sans-serif;font-weight:700;text-align:center}
#relogio{left:130px;top:316px;width:320px;height:180px;font-size:100px;line-height:180px}
.corte{left:500px;width:360px;height:68px;font-size:38px;line-height:68px;background:#FF9F68}
#c0{top:452px}
#c1{top:378px;background:#FFE66D}
#c2{top:304px;background:#9BE7FF}
.arq{width:300px;height:70px;font-family:'Space Mono',monospace;font-size:34px;line-height:70px}
#a0{left:140px;top:294px}
#a1{left:340px;top:368px;background:#FFE66D}
#a2{left:540px;top:442px;background:#7BE0C3}
.seta{position:absolute;opacity:0;width:48px;font-family:'Oswald',sans-serif;font-weight:700;font-size:60px;line-height:60px;color:#FFF8EA;text-align:center}
#s0{left:272px;top:372px}
#s1{left:472px;top:446px}
.item{left:150px;width:700px;height:70px;font-size:40px;line-height:70px;text-align:left;padding-left:100px}
#i0{top:300px}
#i1{top:378px}
#i2{top:456px}
.visto{position:absolute;opacity:0;left:22px;top:8px;width:54px;height:54px;border-radius:50%;background:#17804F;color:#fff;font-size:38px;line-height:54px;text-align:center}
.caixa{position:absolute;left:22px;top:8px;width:54px;height:54px;border-radius:50%;border:6px solid #1D2B36}
#selo{left:170px;top:306px;width:680px;height:210px;background:#C8322F;color:#FFF8EA;border:10px solid #FFF8EA}
#selo-1{font-size:84px;line-height:104px;padding-top:12px}
#selo-2{font-family:'Nunito',sans-serif;font-weight:800;font-size:32px;line-height:40px}
"""

CORPO = """
<div id="cam" data-layout-allow-overflow>
  <div id="parede"></div>
  <div id="sol" class="papel" data-layout-allow-overflow></div>
  <div id="m1" class="morro papel" data-layout-allow-overflow></div>
  <div id="m2" class="morro papel" data-layout-allow-overflow></div>
  <svg id="tico" viewBox="0 0 560 900" data-layout-allow-overflow>
    <g id="corpo">
      <path d="M280 40 C120 40 40 180 40 360 L40 800 C40 860 90 890 160 890 L400 890 C470 890 520 860 520 800 L520 360 C520 180 440 40 280 40Z" fill="#7B5CFF"/>
      <ellipse cx="280" cy="690" rx="170" ry="170" fill="#5A40D6"/>
      <path d="M280 44 C262 6 280 -22 312 -30 C320 2 306 30 280 44Z" fill="#3FB984"/>
      <ellipse cx="150" cy="392" rx="36" ry="22" fill="#FF9EC4" opacity="0.75"/>
      <ellipse cx="410" cy="392" rx="36" ry="22" fill="#FF9EC4" opacity="0.75"/>
      <g id="olhos">
        <circle cx="190" cy="300" r="58" fill="#FFFFFF"/>
        <circle cx="370" cy="300" r="58" fill="#FFFFFF"/>
        <circle cx="198" cy="306" r="26" fill="#22163F"/>
        <circle cx="378" cy="306" r="26" fill="#22163F"/>
      </g>
      <rect id="sobr-e" x="136" y="206" width="108" height="20" rx="10" fill="#22163F"/>
      <rect id="sobr-d" x="316" y="206" width="108" height="20" rx="10" fill="#22163F"/>
      <g id="boca-0"><path d="M222 446 Q280 486 338 446" fill="none" stroke="#22163F" stroke-width="16" stroke-linecap="round"/></g>
      <g id="boca-1" opacity="0"><ellipse cx="280" cy="456" rx="48" ry="24" fill="#22163F"/><ellipse cx="280" cy="466" rx="26" ry="10" fill="#FF7A9A"/></g>
      <g id="boca-2" opacity="0"><ellipse cx="280" cy="466" rx="58" ry="50" fill="#22163F"/><rect x="246" y="420" width="68" height="16" rx="6" fill="#FFFFFF"/><ellipse cx="280" cy="496" rx="34" ry="16" fill="#FF7A9A"/></g>
    </g>
  </svg>
  <div id="mesa">
    <div class="veio" style="top:90px"></div><div class="veio" style="top:230px"></div><div class="veio" style="top:370px"></div>
  </div>
  <div id="note" class="papel"><div id="tela"></div></div>
  <div id="caneca" class="papel"></div><div id="asa"></div>
  <div id="f1" class="folha"></div><div id="f2" class="folha"></div><div id="f3" class="folha"></div>
  <div id="vaso" class="papel"></div>
  <div id="l1" class="lembrete papel"></div><div id="l2" class="lembrete papel"></div><div id="l3" class="lembrete papel"></div>
</div>
<div id="relogio" class="cartao papel">17:40</div>
<div id="c0" class="cartao corte papel">corte 1</div>
<div id="c1" class="cartao corte papel">corte 2</div>
<div id="c2" class="cartao corte papel">corte 37</div>
<div id="a0" class="cartao arq papel">roteiro.md</div>
<div id="s0" class="seta" data-layout-ignore>&gt;</div>
<div id="a1" class="cartao arq papel">montar.py</div>
<div id="s1" class="seta" data-layout-ignore>&gt;</div>
<div id="a2" class="cartao arq papel">video.mp4</div>
<div id="i0" class="cartao item papel"><div class="caixa"></div><div id="v0" class="visto">&#10003;</div>boca no som</div>
<div id="i1" class="cartao item papel"><div class="caixa"></div><div id="v1" class="visto">&#10003;</div>legenda na faixa segura</div>
<div id="i2" class="cartao item papel"><div class="caixa"></div><div id="v2" class="visto">&#10003;</div>volume conferido</div>
<div id="selo" class="cartao papel"><div id="selo-1">EXEMPLO</div><div id="selo-2">troque pela sua voz e pelo seu boneco</div></div>
"""

JS = troca("""
const pop = (t, sel, rot = 0) => tl.fromTo(sel, { opacity: 0, scale: 0.5, rotation: rot - 10, y: 0 }, { opacity: 1, scale: 1, rotation: rot, duration: 0.3, ease: 'back.out(2.2)', immediateRender: false }, t);
const sai = (t, sel) => tl.to(sel, { opacity: 0, y: -40, duration: 0.2, ease: 'power2.in' }, t);
tl.set('#olhos', { svgOrigin: '280 300' }, 0);      // svgOrigin: a point in the drawing's own coordinates
tl.set('#corpo', { svgOrigin: '280 890' }, 0);
tl.set(['#sobr-e', '#sobr-d'], { transformOrigin: '50% 50%' }, 0);

// he arrives: a small hop, so the first frame already moves
tl.fromTo('#tico', { y: 120 }, { y: 0, duration: 0.45, ease: 'back.out(1.6)' }, 0);
tl.to('#sol', { rotation: 40, duration: @@FIM@@, ease: 'none' }, 0);

// line 1: the pain. Worried brows, the clock, three strips on the pile
tl.to('#sobr-e', { rotation: 16, y: -10, duration: 0.2 }, @@RELOGIO@@);
tl.to('#sobr-d', { rotation: -16, y: -10, duration: 0.2 }, @@RELOGIO@@);
pop(@@RELOGIO@@, '#relogio', -4);
pop(@@C0@@, '#c0', 3);
pop(@@C1@@, '#c1', -4);
pop(@@C2@@, '#c2', 5);
tl.to('#corpo', { scaleY: 0.96, duration: 0.12, yoyo: true, repeat: 1 }, @@C2@@);

// line 2: the three files, then a push in on "Claude Code"
['#relogio', '#c0', '#c1', '#c2'].forEach((s, i) => sai(@@TROCA@@ + i * 0.04, s));
tl.to(['#sobr-e', '#sobr-d'], { rotation: 0, y: 0, duration: 0.2 }, @@TROCA@@);
pop(@@A0@@, '#a0', -3);
pop(@@A1@@ - 0.12, '#s0', 45);
pop(@@A1@@, '#a1', 2);
pop(@@A2@@ - 0.12, '#s1', 45);
pop(@@A2@@, '#a2', -2);
tl.to('#cam', { scale: 1.12, duration: 0.35, ease: 'power2.out' }, @@ZOOM@@);
tl.to('#corpo', { rotation: 3, duration: 0.25, yoyo: true, repeat: 1 }, @@A2@@);

// line 3: the checklist, one tick per word
['#a0', '#s0', '#a1', '#s1', '#a2'].forEach((s, i) => sai(@@LISTA@@ - 0.15 + i * 0.02, s));
tl.to('#cam', { scale: 1, duration: 0.3, ease: 'power2.inOut' }, @@LISTA@@);
pop(@@LISTA@@ + 0.16, '#i0', -1);
pop(@@LISTA@@ + 0.24, '#i1', 1);
pop(@@LISTA@@ + 0.32, '#i2', -1);
pop(@@V0@@, '#v0');
pop(@@V1@@, '#v1');
pop(@@V2@@, '#v2');

// closing stamp, held to the last frame
['#i0', '#i1', '#i2'].forEach((s, i) => sai(@@SELO@@ - 0.3 + i * 0.03, s));
pop(@@SELO@@, '#selo', -3);
tl.to('#corpo', { scaleY: 1.04, duration: 0.14, yoyo: true, repeat: 1 }, @@SELO@@);

// blinks
@@PISCA@@

// mouth, from the sound of each line: [moment, level]; level 0 closed, 1 half, 2 open
const BOCA = @@BOCA@@;
BOCA.forEach(([t, n]) => [0, 1, 2].forEach((k) => tl.set('#boca-' + k, { opacity: k === n ? 1 : 0 }, t)));
""", dict(FIM=FIM, RELOGIO=RELOGIO, C0=CORTES[0], C1=CORTES[1], C2=CORTES[2], TROCA=TROCA, A0=ARQ[0], A1=ARQ[1], A2=ARQ[2],
          ZOOM=ZOOM, LISTA=LISTA, V0=VISTOS[0], V1=VISTOS[1], V2=VISTOS[2], SELO=SELO,
          PISCA='\n'.join("tl.to('#olhos', { scaleY: 0.1, duration: 0.06, yoyo: true, repeat: 1 }, %s);" % p for p in PISCA if p < FIM - 0.3),
          BOCA=json.dumps([x for n in FALAS for x in boca(n)])))

cena('filme', CSS, CORPO, JS)


# ───────────────────────── 5. captions: 2 to 4 words at a time, one word in colour ─────────────────────────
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
        fim = w(n, gs[j + 1][0]) if j + 1 < len(gs) else r2(E[n] + (RABO - 0.02 if n == max(FALAS) else 0.25))
        forte = max(g, key=lambda i: len(P[n][i]['text']))            # the longest word of the group gets the colour
        marcado = ' '.join(('<em>%s</em>' if i == forte else '%s') % html.escape(P[n][i]['text']) for i in g)
        caps.append('<div id="cap-%d" class="clip cap" data-start="%s" data-duration="%s" data-track-index="1"><span id="cap-%d-in">%s</span></div>'
                    % (k, ini, r2(fim - ini), k, marcado))
        # each caption pops in on its first word
        pulos.append("tl.fromTo('#cap-%d-in', { scale: 0.86 }, { scale: 1, duration: 0.12, ease: 'back.out(2)', immediateRender: false }, %s);" % (k, ini))
        k += 1
cena('legendas', CSS_CAP, '\n'.join(caps), '\n'.join(pulos))


# ───────────────────────── 6. sound: one for every action, music low ─────────────────────────
for n in FALAS:
    som('fala-%d' % n, 'v%02d.mp3' % n, T[n], 1)
som('trilha', 'trilha.mp3', 0, 0.3, FIM - 0.02)
som('s-relogio', 'pop.mp3', RELOGIO, 0.5)
for i, tt in enumerate(CORTES):
    som('s-corte-%d' % i, 'pop.mp3', tt, 0.45)
som('s-troca', 'vupt.mp3', TROCA - 0.05, 0.4)
for i, tt in enumerate(ARQ):
    som('s-arq-%d' % i, 'pop.mp3', tt, 0.45)
som('s-lista', 'vupt.mp3', LISTA - 0.05, 0.4)
for i, tt in enumerate(VISTOS):
    som('s-visto-%d' % i, 'visto.mp3', tt, 0.5)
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
      html, body { margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #1F6F78; }
      #root { position: relative; width: 1080px; height: 1920px; overflow: hidden; background: #1F6F78; }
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
print('duracao:', FIM, 's |', k, 'legendas |', len(SONS), 'sons')
