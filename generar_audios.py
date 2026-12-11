#!/usr/bin/env python3
"""Recorre la carpeta audios/ y genera audios.json.
Cada subcarpeta es una categoria. Los archivos sueltos en audios/ van a "General".
Uso local: python3 generar_audios.py   (en GitHub lo ejecuta el Action solo)"""
import json, os, re

RAIZ = "audios"
EXT = {".mp3", ".wav", ".ogg", ".m4a", ".aac", ".flac", ".opus"}

def natural(s):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", s)]

def bonito(s):
    s = re.sub(r"[_\-]+", " ", s).strip()
    return s[:1].upper() + s[1:]

def listar(carpeta):
    out = []
    for f in sorted(os.listdir(carpeta), key=natural):
        ruta = os.path.join(carpeta, f)
        stem, ext = os.path.splitext(f)
        if os.path.isfile(ruta) and ext.lower() in EXT:
            out.append({"name": bonito(stem), "file": ruta.replace(os.sep, "/"), "size": os.path.getsize(ruta)})
    return out

cats = []
if os.path.isdir(RAIZ):
    sueltos = listar(RAIZ)
    if sueltos:
        cats.append({"name": "General", "files": sueltos})
    for d in sorted(os.listdir(RAIZ), key=natural):
        if os.path.isdir(os.path.join(RAIZ, d)) and not d.startswith("."):
            cats.append({"name": bonito(d), "files": listar(os.path.join(RAIZ, d))})

with open("audios.json", "w", encoding="utf-8") as fh:
    json.dump({"categories": cats}, fh, ensure_ascii=False, indent=2)
print("audios.json:", sum(len(c["files"]) for c in cats), "audios en", len(cats), "categorias")
