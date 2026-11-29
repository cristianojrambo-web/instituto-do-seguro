"""Gera os cards de Story (4:5) pra cada post do Lote 19."""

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
    "post-01-mito-seguro-obrigatorio-embarcacoes-dpem": dict(
        tag="MITO OU VERDADE",
        title="Barco e jet ski<br>não têm <span class='hl'>seguro<br>obrigatório</span>?",
        photo=p("bg-agua-gradiente.jpg"),
    ),
    "post-02-mito-previdencia-imposto-heranca": dict(
        tag="MITO OU VERDADE",
        title="Previdência privada:<br>herdeiro paga<br><span class='hl'>imposto de herança</span>?",
        photo=p("ref-pexels-previdencia.jpg"),
    ),
    "post-03-vale-a-pena-seguro-dit-autonomo": dict(
        tag="VALE A PENA?",
        title="Seguro DIT pra autônomo:<br><span class='hl'>vale a pena</span>?",
        photo=None,
    ),
    "post-04-caso-pratico-vendi-carro-seguro-ativo": dict(
        tag="CASO PRÁTICO",
        title="Vendi o carro<br>com o seguro ativo.<br><span class='hl'>E agora?</span>",
        photo=p("ref-pexels-flood.jpg"),
    ),
    "post-05-papo-corretor-verao-nautico-dpem": dict(
        tag="PAPO DE CORRETOR",
        title="Verão é temporada<br>de <span class='hl'>seguro náutico</span>",
        photo=None,
    ),
}


def main():
    for slug, cfg in STORIES.items():
        out_dir = os.path.join(CONTENT, "semana-19", slug)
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
    src = os.path.join(CONTENT, "semana-19", "post-01-mito-seguro-obrigatorio-embarcacoes-dpem", "story.jpg")
    dst_dir = os.path.join(CONTENT, "semana-19", "post-06-teste-domingo-seguro-obrigatorio-embarcacoes-dpem")
    os.makedirs(dst_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(dst_dir, "story.jpg"))
    print("post-06-teste-domingo-seguro-obrigatorio-embarcacoes-dpem: story.jpg gerado (copiado do post-01)")


if __name__ == "__main__":
    main()
