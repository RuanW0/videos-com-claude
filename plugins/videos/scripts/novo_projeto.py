#!/usr/bin/env python3
"""Creates the folders of the video work, in the folder where Claude Code is open. Never overwrites a file.

    python3 novo_projeto.py base            videos/, videos/mundos.md and videos/personagem/
    python3 novo_projeto.py video <nome>    videos/<nome>/ with the templates and the tools
    python3 novo_projeto.py exemplo         exemplo-video/, the ready example of this package

<nome> is the short name of the video, in lowercase with hyphens (ex.: sexta-18h).
Prints JSON: {"ok", "pasta", "criado", "ja_existia", "erro"}.
"""
import json
import os
import re
import shutil
import stat
import sys

PLUGIN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(PLUGIN, 'scripts')
TEMPLATES = os.path.join(PLUGIN, 'templates')
EXEMPLO = os.path.join(PLUGIN, 'exemplo')
FERRAMENTAS = ['boca_sync.py', 'medir.py', 'folha_de_contato.py', 'tira_da_boca.py', 'nivelar_vozes.py']
PROJETO = ['roteiro.md', 'SPEC.md', 'REVIEW.md', 'falas.py', 'montar.py', 'package.json', 'hyperframes.json', 'meta.json']
criado, ja = [], []


def sair(ok, pasta=None, erro=None):
    print(json.dumps({'ok': ok, 'pasta': pasta, 'criado': criado, 'ja_existia': ja, 'erro': erro}, ensure_ascii=False, indent=2))
    sys.exit(0 if ok else 1)


def copiar(origem, destino, troca=None):
    rel = os.path.relpath(destino)
    if os.path.exists(destino):
        ja.append(rel)
        return
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    if troca:
        texto = open(origem, encoding='utf-8').read()
        for k, v in troca.items():
            texto = texto.replace(k, v)
        open(destino, 'w', encoding='utf-8').write(texto)
    else:
        shutil.copy(origem, destino)
    criado.append(rel)


def ferramentas(pasta):
    for f in FERRAMENTAS:
        copiar(os.path.join(SCRIPTS, f), os.path.join(pasta, 'ferramentas', f))
    fim = os.path.join(pasta, 'finalizar.sh')
    copiar(os.path.join(SCRIPTS, 'finalizar.sh'), fim)
    os.chmod(fim, os.stat(fim).st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)


def base():
    copiar(os.path.join(TEMPLATES, 'mundos.md'), os.path.join('videos', 'mundos.md'))
    copiar(os.path.join(TEMPLATES, 'personagem.md'), os.path.join('videos', 'personagem', 'personagem.md'))
    os.makedirs(os.path.join('videos', 'personagem', 'fotos'), exist_ok=True)


if __name__ == '__main__':
    modo = sys.argv[1] if len(sys.argv) > 1 else ''
    aqui = os.path.abspath(os.getcwd())
    if aqui == PLUGIN or aqui.startswith(PLUGIN + os.sep):
        sair(False, erro='Esta é a pasta do pacote. Abra o Claude Code em outra pasta, a do seu trabalho.')
    if modo == 'base':
        base()
        sair(True, 'videos')
    if modo == 'video':
        nome = sys.argv[2] if len(sys.argv) > 2 else ''
        if not re.fullmatch(r'[a-z0-9][a-z0-9-]{1,48}', nome):
            sair(False, erro='Dê um nome curto ao vídeo, em minúsculas e com hífen. Exemplo: sexta-18h.')
        base()
        pasta = os.path.join('videos', nome)
        for f in PROJETO:
            copiar(os.path.join(TEMPLATES, f), os.path.join(pasta, f), {'__NOME__': nome})
        for sub in ('assets/audio/gen', 'assets/img', 'compositions', 'revisao'):
            os.makedirs(os.path.join(pasta, sub), exist_ok=True)
        ferramentas(pasta)
        sair(True, pasta)
    if modo == 'exemplo':
        pasta = 'exemplo-video'
        for raiz, _, arquivos in os.walk(EXEMPLO):
            for f in arquivos:
                if f.startswith('.') or f.endswith('.pyc') or '__pycache__' in raiz:
                    continue
                origem = os.path.join(raiz, f)
                copiar(origem, os.path.join(pasta, os.path.relpath(origem, EXEMPLO)))
        os.makedirs(os.path.join(pasta, 'revisao'), exist_ok=True)
        ferramentas(pasta)
        sair(True, pasta)
    sair(False, erro='Use: novo_projeto.py base | video <nome> | exemplo')
