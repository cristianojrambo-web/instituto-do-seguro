"""Gera os cards de Story (4:5) pra cada post do Lote 22."""

import os
import shutil
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(__file__))
from templates import story_card  # noqa: E402
from render_html import render  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content")
ASSETS = os.path.join(ROOT, "content", "assets")
LOGO = os.path.join(CONTENT, "logo.png").replace("\\", "/")


def p(name):
    return os.path.join(ASSETS, name).replace("\\", "/")


STORIES = {
    "post-01-mito-animal-na-pista-concessionaria": dict(
        tag="MITO OU VERDADE",
        title="Bateu num animal<br>na estrada:<br><span class='hl'>ninguém paga</span>?",
        photo=p("ref-pexels-navigation.jpg"),
    ),
    "post-02-mito-previdencia-privada-fgc": dict(
        tag="MITO OU VERDADE",
        title="Sua previdência<br>é <span class='hl'>garantida<br>pelo FGC</span>?",
        photo=p("ref-pexels-previdencia.jpg"),
    ),
    "post-03-vale-a-pena-titulo-de-capitalizacao": dict(
        tag="VALE A PENA?",
        title="Título de<br>capitalização:<br><span class='hl'>vale a pena</span>?",
        photo=None,
    ),
    "post-04-caso-pratico-seguro-de-vida-esquecido": dict(
        tag="CASO PRÁTICO",
        title="Ele tinha<br><span class='hl'>seguro de vida</span><br>e ninguém sabia?",
        photo=p("ref-pexels-contract.jpg"),
    ),
    "post-05-papo-corretor-novas-regras-janeiro-2027": dict(
        tag="PAPO DE CORRETOR",
        title="Janeiro de 2027:<br>as <span class='hl'>novas regras</span><br>do corretor",
        photo=None,
    ),
}


def main():
    for slug, cfg in STORIES.items():
        out_dir = os.path.join(CONTENT, "semana-22", slug)
        os.makedirs(out_dir, exist_ok=True)
        html = story_card(LOGO, cfg["tag"], cfg["title"], photo_path=cfg["photo"])
        html_path = os.path.join(out_dir, "story.html")
        png_path = os.path.join(out_dir, "story.png")
        jpg_path = os.path.join(out_dir, "story.jpg")
        with open(html_path, "w", encoding="utf-8") as f:
            f.write(html)
        render(html_path, png_path, width=1080, height=1350)
        Image.open(png_path).convert("RGB").save(jpg_path, "JPEG", quality=92)
        print(f"{slug}: story.jpg gerado")

    # Post 6 (teste de domingo) reaproveita o story do Post 1 (mesmo pilar/tema)
    src = os.path.join(CONTENT, "semana-22", "post-01-mito-animal-na-pista-concessionaria", "story.jpg")
    dst_dir = os.path.join(CONTENT, "semana-22", "post-06-teste-domingo-animal-na-pista-concessionaria")
    os.makedirs(dst_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(dst_dir, "story.jpg"))
    print("post-06-teste-domingo-animal-na-pista-concessionaria: story.jpg gerado (copiado do post-01)")


if __name__ == "__main__":
    main()
