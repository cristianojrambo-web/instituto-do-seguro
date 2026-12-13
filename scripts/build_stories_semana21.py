"""Gera os cards de Story (4:5) pra cada post do Lote 21."""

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
    "post-01-mito-incendio-pisca-pisca-natal": dict(
        tag="MITO OU VERDADE",
        title="Pisca-pisca pegou fogo:<br>o seguro <span class='hl'>não paga</span><br>porque foi descuido?",
        photo=p("ref-pexels-house.jpg"),
    ),
    "post-02-mito-seguro-residencial-notebook-viagem": dict(
        tag="MITO OU VERDADE",
        title="Seu seguro residencial<br>cobre o <span class='hl'>notebook<br>na viagem</span>?",
        photo=p("ref-pexels-travel.jpg"),
    ),
    "post-03-vale-a-pena-seguro-drone": dict(
        tag="VALE A PENA?",
        title="Ganhou um drone?<br>Seguro <span class='hl'>vale a pena</span>?",
        photo=None,
    ),
    "post-04-caso-pratico-colisao-traseira-estrada": dict(
        tag="CASO PRÁTICO",
        title="Bateu na traseira.<br>A culpa é<br><span class='hl'>sempre sua</span>?",
        photo=p("ref-pexels-crash.jpg"),
    ),
    "post-05-papo-corretor-1-ano-lei-15040": dict(
        tag="PAPO DE CORRETOR",
        title="Lei 15.040:<br><span class='hl'>1 ano</span> de nova<br>lei de seguros",
        photo=None,
    ),
}


def main():
    for slug, cfg in STORIES.items():
        out_dir = os.path.join(CONTENT, "semana-21", slug)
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
    src = os.path.join(CONTENT, "semana-21", "post-01-mito-incendio-pisca-pisca-natal", "story.jpg")
    dst_dir = os.path.join(CONTENT, "semana-21", "post-06-teste-domingo-incendio-pisca-pisca-natal")
    os.makedirs(dst_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(dst_dir, "story.jpg"))
    print("post-06-teste-domingo-incendio-pisca-pisca-natal: story.jpg gerado (copiado do post-01)")


if __name__ == "__main__":
    main()
