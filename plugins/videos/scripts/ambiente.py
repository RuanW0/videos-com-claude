#!/usr/bin/env python3
"""Checks what the video work needs on this computer. Only reads; installs nothing.

    python3 ambiente.py

Prints JSON with one entry per item: {"item", "ok", "obrigatorio", "versao", "como_resolver"}.
Items: Python 3.9+, Node 22.19+ (what HyperFrames 0.10.15 asks for), npx, ffmpeg, ffprobe, and the
HyperFrames skills for Claude Code (recommended, not required: the example runs without them).
"ok" at the top is true when every required item is ok.
The voice and image plugin (ElevenLabs) is optional and is checked by the skill, not here.
"""
import json
import os
import re
import shutil
import subprocess
import sys


def versao(cmd):
    try:
        s = subprocess.run(cmd, capture_output=True, text=True, timeout=20)
        achado = re.search(r'(\d+\.\d+(\.\d+)?)', s.stdout + s.stderr)
        return achado.group(1) if achado else None
    except Exception:
        return None


def maior(v, minimo):
    return v is not None and tuple(int(x) for x in v.split('.')[:2]) >= minimo


itens = []
py = '%d.%d.%d' % sys.version_info[:3]
itens.append({'item': 'Python 3', 'ok': sys.version_info >= (3, 9), 'versao': py,
              'como_resolver': 'Instale o Python 3.9 ou mais novo: python.org/downloads'})
node = versao(['node', '--version']) if shutil.which('node') else None
itens.append({'item': 'Node.js', 'ok': maior(node, (22, 19)), 'versao': node,
              'como_resolver': 'Instale o Node.js LTS (22.19 ou mais novo): nodejs.org'})
itens.append({'item': 'npx', 'ok': bool(shutil.which('npx')), 'versao': None,
              'como_resolver': 'O npx vem com o Node.js. Instale o Node.js LTS: nodejs.org'})
for nome in ('ffmpeg', 'ffprobe'):
    v = versao([nome, '-version']) if shutil.which(nome) else None
    itens.append({'item': nome, 'ok': bool(shutil.which(nome)), 'versao': v,
                  'como_resolver': 'Instale o ffmpeg (traz o ffprobe). No Mac, com o Homebrew: brew install ffmpeg. No Windows: winget install ffmpeg. Página oficial: ffmpeg.org/download.html'})
casa = os.path.expanduser('~')
achou = [p for p in (os.path.join(casa, '.claude', 'skills', 'hyperframes', 'SKILL.md'),
                     os.path.join(os.getcwd(), '.claude', 'skills', 'hyperframes', 'SKILL.md')) if os.path.exists(p)]
for i in itens:
    i['obrigatorio'] = True
itens.append({'item': 'Skills do HyperFrames', 'ok': bool(achou), 'obrigatorio': False, 'versao': None,
              'como_resolver': 'Recomendado, não obrigatório. No terminal, fora do Claude Code: npx hyperframes skills. Depois feche e abra o Claude Code.'})
print(json.dumps({'ok': all(i['ok'] for i in itens if i['obrigatorio']), 'itens': itens}, ensure_ascii=False, indent=2))
