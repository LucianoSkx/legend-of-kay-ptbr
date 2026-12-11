#!/usr/bin/env python3
"""Instala a traducao pt-BR (fan-made) de Legend of Kay Anniversary.

Procura o jogo na Steam, faz backup do pak original (.original),
aplica os 28 arquivos de texto traduzidos e valida o resultado.
Uso: python instalar.py [--pak CAMINHO] [--restaurar]
"""
import argparse
import glob
import hashlib
import os
import shutil
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "ferramentas"))
from kaypak import Pak
from kaycomp import compress_file
from pak_repack import repack_pak

EXPECTED_SHA256 = "0c5032aecb93a7c9609fc1522c6940b4853a0fdc875dddb89a439bb8dfd6e681"
GAME_REL = os.path.join("Legend of Kay Anniversary", "313810", "313810_0.pak")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def find_pak(explicit):
    if explicit:
        return explicit
    home = os.path.expanduser("~")
    roots = []
    if os.name == "nt":
        for drive in "CDEFGHIJ":
            roots.append(drive + ":\\Program Files (x86)\\Steam\\steamapps\\common")
            roots.append(drive + ":\\Steam\\steamapps\\common")
    else:
        for base in (".steam/steam", ".local/share/Steam",
                     ".var/app/com.valvesoftware.Steam/.steam/steam",
                     "Library/Application Support/Steam"):
            roots.append(os.path.join(home, base, "steamapps", "common"))
    for root in roots:
        candidate = os.path.join(root, GAME_REL)
        if os.path.isfile(candidate):
            return candidate
    return None


def main():
    ap = argparse.ArgumentParser(description="Traducao pt-BR de Legend of Kay Anniversary (fan-made)")
    ap.add_argument("--pak", help="caminho manual para 313810_0.pak")
    ap.add_argument("--restaurar", action="store_true", help="restaura o pak original do backup")
    args = ap.parse_args()

    pak_path = find_pak(args.pak)
    if not pak_path or not os.path.isfile(pak_path):
        print("ERRO: nao encontrei o arquivo do jogo (313810_0.pak).")
        print("Instale o jogo pela Steam ou passe o caminho: python instalar.py --pak '<caminho completo>'")
        return 1

    backup = pak_path + ".original"
    if args.restaurar:
        if not os.path.isfile(backup):
            print("ERRO: backup nao encontrado em:", backup)
            return 1
        shutil.copy2(backup, pak_path)
        print("OK: pak original restaurado.")
        return 0

    if not os.path.isfile(backup) and sha256(pak_path) == EXPECTED_SHA256:
        print("OK: o jogo ja esta com a traducao aplicada.")
        return 0

    if not os.path.isfile(backup):
        print("Fazendo backup do arquivo original (pode levar alguns minutos)...")
        shutil.copy2(pak_path, backup)
    src = backup if os.path.isfile(backup) else pak_path

    here = os.path.dirname(os.path.abspath(__file__))
    raw_files = {}
    replacements = {}
    for path in sorted(glob.glob(os.path.join(here, "arquivos_ptbr", "*.locatext"))):
        name = os.path.basename(path)
        raw = open(path, "rb").read()
        raw_files[name] = raw
        replacements[name] = compress_file(raw)
    lkr_blob = os.path.join(here, "arquivos_ptbr", "global_bundle_pt.blob")
    if os.path.isfile(lkr_blob):
        replacements["global_bundle.lokr"] = open(lkr_blob, "rb").read()
    if not replacements:
        print("ERRO: pasta arquivos_ptbr vazia ou nao encontrada.")
        return 1

    print("Aplicando traducao em", len(replacements), "arquivos de texto...")
    orig = Pak(src)
    tmp = pak_path + ".tmp"
    repack_pak(src, tmp, replacements, orig)

    new = Pak(tmp)
    assert set(new.list_names()) == set(orig.list_names()), "lista de arquivos mudou"
    for name in orig.list_names():
        if name in replacements:
            if name in raw_files:
                assert new.get_file(name) == raw_files[name], name
            elif name == "global_bundle.lokr":
                assert b"Nos dias de maravilha" in new.get_file(name), name
        else:
            assert new.get_raw(name) == orig.get_raw(name), name
    print("Validacao OK: demais arquivos intactos, textos conferem.")

    result_sha = sha256(tmp)
    os.replace(tmp, pak_path)
    print("OK: traducao instalada em:")
    print(" ", pak_path)
    print("sha256:", result_sha)
    if result_sha != EXPECTED_SHA256:
        print("AVISO: sha256 difere do pak de referencia (versao do jogo pode ser outra);")
        print("a validacao interna passou, mas teste o jogo antes de continuar.")
    print("Backup do original guardado em:", backup)
    return 0


if __name__ == "__main__":
    sys.exit(main())
