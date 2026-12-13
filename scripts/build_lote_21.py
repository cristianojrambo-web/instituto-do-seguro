"""Gera o Lote 21 — Mito: incendio por pisca-pisca nao e coberto porque foi descuido?; Mito: seguro
residencial cobre o notebook levado na viagem?; Vale a pena: seguro de drone (RBAC 100);
Caso pratico: colisao traseira na estrada (quem bate atras sempre paga?); Papo de Corretor:
1 ano da Lei 15.040/2024. Seguro saude nunca entra."""

import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(__file__))
from templates import photo_slide, notebook_slide  # noqa: E402
from render_html import render  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content")
ASSETS = os.path.join(CONTENT, "assets")
LOGO = os.path.join(CONTENT, "logo.png").replace("\\", "/")
SEM = "semana-21"


def p(name):
    return os.path.join(ASSETS, name).replace("\\", "/")


def build(slug, slides):
    out = os.path.join(CONTENT, SEM, slug)
    os.makedirs(out, exist_ok=True)
    for i, html in enumerate(slides, 1):
        name = f"slide-{i:02d}"
        hp = os.path.join(out, f"{name}.html")
        with open(hp, "w", encoding="utf-8") as f:
            f.write(html)
        render(hp, os.path.join(out, f"{name}.png"))
    return out


def post_01():
    photo = p("ref-pexels-house.jpg")
    t = 7
    return build("post-01-mito-incendio-pisca-pisca-natal", [
        photo_slide(LOGO, photo, "MITO OU VERDADE",
                    "Pisca-pisca pegou fogo:<br>o seguro <span class='hl'>não paga</span> porque foi descuido?",
                    "Época de árvore montada e luz ligada a noite toda.", 1, t),
        photo_slide(LOGO, photo, "A RESPOSTA", "Em regra, <span class='hl'>mito</span>",
                    "Incêndio é a cobertura básica do seguro residencial. Um descuido do dia a dia não é o mesmo que causar o fogo de propósito.", 2, t, accent="#FF8A65"),
        photo_slide(LOGO, photo, "O QUE A LEI PUNE", "Agravar o risco <span class='hl'>de propósito</span>",
                    "A Lei 15.040/2024 tira a garantia de quem agrava intencionalmente o risco. Fraude e ato intencional também ficam de fora.", 3, t, accent="#FFC93C"),
        photo_slide(LOGO, photo, "E A FIAÇÃO?", "Aparelho queimado é <span class='hl'>outra cobertura</span>",
                    "O incêndio causado por curto-circuito entra na cobertura de incêndio. O conserto do próprio aparelho ou da fiação, em geral, depende da cobertura de danos elétricos.", 4, t, accent="#FFC93C"),
        photo_slide(LOGO, photo, "PREVENÇÃO", "Desligue o pisca-pisca <span class='hl'>ao dormir</span>",
                    "Fio danificado, tomada sobrecarregada e luz encostada em cortina favorecem superaquecimento. Use produto com selo do Inmetro.", 5, t, accent="#7BFFC0"),
        photo_slide(LOGO, photo, "SE ACONTECER", "Avise rápido e <span class='hl'>não mexa no local</span>",
                    "Segurança primeiro: chame os bombeiros (193). Depois, fotografe tudo, comunique a seguradora e não descarte nada antes da vistoria.", 6, t, accent="#FFC93C"),
        photo_slide(LOGO, photo, "GUARDA ISSO", "Sua árvore já <span class='hl'>está montada</span>?",
                    "Manda pra quem deixa o pisca-pisca ligado a noite inteira.", 7, t),
    ])


def post_02():
    photo = p("ref-pexels-travel.jpg")
    t = 7
    return build("post-02-mito-seguro-residencial-notebook-viagem", [
        photo_slide(LOGO, photo, "MITO OU VERDADE",
                    "Seu seguro residencial cobre<br>o <span class='hl'>notebook na viagem</span>?",
                    "Muita gente acha que a apólice da casa vai junto na mala.", 1, t),
        photo_slide(LOGO, photo, "A RESPOSTA", "Em regra, <span class='hl'>mito</span>",
                    "O seguro residencial protege os bens no endereço segurado. Fora de casa, normalmente só com uma cobertura adicional.", 2, t, accent="#FF8A65"),
        photo_slide(LOGO, photo, "O NOME CERTO", "Cobertura de <span class='hl'>equipamentos portáteis</span>",
                    "Algumas apólices residenciais oferecem esse adicional para notebook, celular e tablet fora de casa. Também existe seguro específico para portáteis.", 3, t, accent="#FFC93C"),
        photo_slide(LOGO, photo, "O QUE COSTUMA COBRIR", "Roubo e <span class='hl'>furto qualificado</span>",
                    "Furto simples (sumiu sem sinal de arrombamento ou violência) muitas vezes fica de fora. Quebra acidental depende do produto.", 4, t, accent="#FFC93C"),
        photo_slide(LOGO, photo, "LETRA MIÚDA", "Tem <span class='hl'>limite por item</span>",
                    "Confira o valor máximo por aparelho, a franquia e se vale fora do Brasil. Guarde a nota fiscal.", 5, t, accent="#7BFFC0"),
        photo_slide(LOGO, photo, "USO PROFISSIONAL", "Notebook de trabalho <span class='hl'>pode ser outra conversa</span>",
                    "Equipamento usado pra trabalhar pode exigir cobertura própria. Avise o corretor como você usa o aparelho.", 6, t, accent="#FFC93C"),
        photo_slide(LOGO, photo, "GUARDA ISSO", "Vai viajar <span class='hl'>com o notebook</span>?",
                    "Manda pra quem não larga o notebook nem nas férias.", 7, t),
    ])


def post_03():
    t = 7
    return build("post-03-vale-a-pena-seguro-drone", [
        notebook_slide(LOGO, "VALE A PENA?",
                       "Ganhou um drone?<br>Seguro <span class='hl'>vale a pena</span>?",
                       [], "Depende do uso. As regras mudaram em 2026. 👇", 1, t),
        notebook_slide(LOGO, "A REGRA NOVA", "ANAC: <span class='hl'>RBAC 100</span>",
                       [{"label": "Em vigor desde", "value": "16/06/2026", "highlight": True},
                        {"label": "Substituiu", "value": "o RBAC-E 94"}],
                       "Fique de olho: as exigências mudam conforme o uso.", 2, t),
        notebook_slide(LOGO, "LAZER", "Voo recreativo: <span class='hl'>regras mais leves</span>",
                       [{"label": "Seguro", "value": "não obrigatório", "highlight": True},
                        {"label": "Cadastro (acima de 250 g)", "value": "obrigatório"}],
                       "Confira a regra atual no site da ANAC antes de voar.", 3, t),
        notebook_slide(LOGO, "TRABALHO", "Voo profissional: <span class='hl'>seguro obrigatório</span>",
                       [{"label": "Exemplos", "value": "evento, imóvel, lavoura"},
                        {"label": "Exigência", "value": "danos a terceiros", "highlight": True}],
                       "É o RETA: responsabilidade civil com terceiros.", 4, t),
        notebook_slide(LOGO, "O PULO DO GATO", "O RETA <span class='hl'>não cobre o drone</span>",
                       [{"label": "Terceiros", "value": "RETA / RC"},
                        {"label": "O próprio drone", "value": "seguro casco", "highlight": True}],
                       "Casco cobre queda e acidente. Roubo nem sempre entra.", 5, t),
        notebook_slide(LOGO, "LETRA MIÚDA", "O casco costuma valer <span class='hl'>só no voo</span>",
                       [{"label": "Decolagem, voo, pouso", "value": "coberto"},
                        {"label": "Transporte na mochila", "value": "pode ficar fora", "highlight": True}],
                       "Leia as condições antes de contratar.", 6, t),
        notebook_slide(LOGO, "ENTÃO, VALE A PENA?", "Vale pra quem <span class='hl'>trabalha</span> ou voa drone caro",
                       [], "Essa lista é grande demais pra decorar: salva pra consultar depois.", 7, t),
    ])


def post_04():
    photo = p("ref-pexels-crash.jpg")
    t = 7
    return build("post-04-caso-pratico-colisao-traseira-estrada", [
        photo_slide(LOGO, photo, "CASO PRÁTICO",
                    "Bateu na traseira na estrada.<br>A culpa é <span class='hl'>sempre sua</span>?",
                    "Caso ilustrativo, baseado em situações comuns. Não é caso real identificável.", 1, t),
        photo_slide(LOGO, photo, "O CASO", "Freada brusca <span class='hl'>na rodovia</span>",
                    "Na viagem de fim de ano, o carro da frente freia sem motivo aparente. O motorista de trás não consegue parar e bate.", 2, t, accent="#FF8A65"),
        photo_slide(LOGO, photo, "A REGRA", "Quem bate atrás <span class='hl'>é presumido culpado</span>",
                    "O Código de Trânsito manda guardar distância de segurança do carro da frente (art. 29, II). Por isso a presunção pesa contra quem bate atrás.", 3, t, accent="#FFC93C"),
        photo_slide(LOGO, photo, "MAS É RELATIVA", "Dá pra <span class='hl'>provar o contrário</span>",
                    "Tribunais afastam a presunção com prova de freada injustificada, manobra irregular do carro da frente ou engavetamento causado por outro.", 4, t, accent="#FFC93C"),
        photo_slide(LOGO, photo, "E O SEGURO?", "Danos a terceiros <span class='hl'>paga o outro carro</span>",
                    "Se você tem cobertura de danos materiais a terceiros, ela paga o carro da frente até o limite contratado. O seu carro entra na cobertura de colisão, com franquia.", 5, t, accent="#7BFFC0"),
        photo_slide(LOGO, photo, "NA HORA", "Prova é <span class='hl'>tudo</span>",
                    "Fotos da posição dos carros, boletim de ocorrência, testemunhas e vídeo de câmera veicular. Não assuma culpa no calor do momento.", 6, t, accent="#FFC93C"),
        photo_slide(LOGO, photo, "GUARDA ISSO", "Você já <span class='hl'>levou uma freada</span> dessas?",
                    "Manda pra quem vai pegar a estrada nas festas.", 7, t),
    ])


def post_05():
    t = 7
    return build("post-05-papo-corretor-1-ano-lei-15040", [
        notebook_slide(LOGO, "PAPO DE CORRETOR",
                       "Lei 15.040: <span class='hl'>1 ano</span><br>de nova lei de seguros",
                       [], "O que muda na sua conversa com o cliente. 👇", 1, t),
        notebook_slide(LOGO, "A DATA", "Em vigor desde <span class='hl'>11/12/2025</span>",
                       [{"label": "Contrato antigo", "value": "regra antiga até vencer"},
                        {"label": "Na renovação", "value": "Lei 15.040", "highlight": True}],
                       "Dezembro de 2026: boa parte da carteira já renovou na lei nova.", 2, t),
        notebook_slide(LOGO, "PROPOSTA", "Prazo de <span class='hl'>aceitação</span>",
                       [{"label": "Antes", "value": "15 dias"},
                        {"label": "Agora (art. 49)", "value": "25 dias", "highlight": True}],
                       "Explique esse prazo ao cliente na hora da proposta.", 3, t),
        notebook_slide(LOGO, "SINISTRO", "Prazos de <span class='hl'>regulação</span>",
                       [{"label": "Aceitar ou recusar (art. 86)", "value": "até 30 dias", "highlight": True},
                        {"label": "Pagar após reconhecer (art. 87)", "value": "30 dias"}],
                       "Há regra especial pra sinistros complexos. Confira a norma da Susep.", 4, t),
        notebook_slide(LOGO, "CONTRATO", "Dúvida no texto <span class='hl'>favorece o segurado</span>",
                       [{"label": "Cláusula ambígua", "value": "pró-segurado", "highlight": True},
                        {"label": "Prescrição", "value": "ainda em debate"}],
                       "Não prometa prazo de ação judicial ao cliente sem checar.", 5, t),
        notebook_slide(LOGO, "A ABORDAGEM", "Use a renovação pra <span class='hl'>revisar a carteira</span>",
                       [{"label": "Cliente", "value": "explicar o que mudou", "highlight": True},
                        {"label": "Você", "value": "documentar orientações"}],
                       "Corretor que explica a lei nova vira referência.", 6, t),
        notebook_slide(LOGO, "GUARDA ESSE POST", "Confira o texto <span class='hl'>no Planalto</span>",
                       [], "Lei 15.040/2024, arts. 49, 86 e 87. Manda pro colega corretor.", 7, t),
    ])


def post_06(src, n):
    out = os.path.join(CONTENT, SEM, "post-06-teste-domingo-incendio-pisca-pisca-natal")
    os.makedirs(out, exist_ok=True)
    for i in range(1, n + 1):
        shutil.copyfile(os.path.join(src, f"slide-{i:02d}.png"), os.path.join(out, f"slide-{i:02d}.png"))


if __name__ == "__main__":
    s1 = post_01()
    post_02(); post_03(); post_04(); post_05()
    post_06(s1, 7)
    print("Lote 21 gerado.")
