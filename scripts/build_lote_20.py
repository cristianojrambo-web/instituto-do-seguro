"""Gera o Lote 20 — Mito: seguro auto cobre carro alugado nas ferias?; Mito: previdencia privada
fica presa ate a aposentadoria?; Vale a pena: seguro de vida resgatavel; Caso pratico: retrospectiva
"meu seguro nao fez nada este ano?"; Papo de Corretor: orcamento do seguro rural (PSR) 2027.
Seguro saude nunca entra."""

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
SEM = "semana-20"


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
    photo = p("ref-pexels-navigation.jpg")
    t = 7
    return build("post-01-mito-seguro-auto-carro-alugado", [
        photo_slide(LOGO, photo, "MITO OU VERDADE",
                    "Seu seguro auto cobre<br>o <span class='hl'>carro alugado</span> nas férias?",
                    "Muita gente recusa a proteção da locadora achando que já está coberta.", 1, t),
        photo_slide(LOGO, photo, "A RESPOSTA", "Em regra, <span class='hl'>mito</span>",
                    "A apólice do seu carro é ligada ao veículo segurado. O carro da locadora, em geral, fica de fora. Confirme na sua apólice antes de viajar.", 2, t, accent="#FF8A65"),
        photo_slide(LOGO, photo, "CAMINHO 1", "A proteção <span class='hl'>da locadora</span>",
                    "É a opção mais simples, mas costuma ter franquia e exclusões. Nenhuma cobre negligência grave, como dirigir alcoolizado.", 3, t, accent="#FFC93C"),
        photo_slide(LOGO, photo, "CAMINHO 2", "O seguro do <span class='hl'>cartão de crédito</span>",
                    "Alguns cartões cobrem carro alugado, mas costumam exigir: aluguel pago todo no cartão, locação no nome do titular e recusa da proteção da locadora.", 4, t, accent="#FFC93C"),
        photo_slide(LOGO, photo, "ATENÇÃO NO CARTÃO", "Em geral é por <span class='hl'>reembolso</span>",
                    "Você paga a franquia à locadora e pede o ressarcimento depois. E danos a terceiros podem não estar cobertos.", 5, t, accent="#7BFFC0"),
        photo_slide(LOGO, photo, "ANTES DE ASSINAR", "Pergunte pelos <span class='hl'>terceiros</span>",
                    "Bater no carro de outra pessoa pode custar mais que o próprio aluguel. Confira o limite de danos a terceiros e a franquia por escrito.", 6, t, accent="#FFC93C"),
        photo_slide(LOGO, photo, "GUARDA ISSO", "Vai alugar carro <span class='hl'>nas férias</span>?",
                    "Manda pra quem vai pegar a estrada de carro alugado.", 7, t),
    ])


def post_02():
    photo = p("ref-pexels-contract.jpg")
    t = 7
    return build("post-02-mito-previdencia-resgate-antes-aposentadoria", [
        photo_slide(LOGO, photo, "MITO OU VERDADE",
                    "Dinheiro da previdência<br>fica <span class='hl'>preso até aposentar</span>?",
                    "Esse medo afasta muita gente da previdência privada.", 1, t),
        photo_slide(LOGO, photo, "A RESPOSTA", "<span class='hl'>Mito</span>: dá pra resgatar",
                    "PGBL e VGBL permitem resgate antes da aposentadoria, depois do período de carência definido no regulamento do plano.", 2, t, accent="#FF8A65"),
        photo_slide(LOGO, photo, "CARÊNCIA", "O prazo <span class='hl'>muda de plano pra plano</span>",
                    "Carência é o período em que o plano não aceita resgate nem portabilidade. Há planos com 60 dias e outros com 12 meses, por exemplo.", 3, t, accent="#FFC93C"),
        photo_slide(LOGO, photo, "O IMPOSTO", "PGBL e VGBL <span class='hl'>são tributados diferente</span>",
                    "No PGBL, o imposto de renda incide sobre o valor total resgatado. No VGBL, só sobre os rendimentos.", 4, t, accent="#FFC93C"),
        photo_slide(LOGO, photo, "TABELA REGRESSIVA", "Resgatar cedo pode custar <span class='hl'>35%</span>",
                    "Na tabela regressiva, a alíquota começa em 35% (até 2 anos) e cai até 10% (mais de 10 anos). A escolha da tabela pode ser feita até o primeiro resgate.", 5, t, accent="#7BFFC0"),
        photo_slide(LOGO, photo, "ANTES DE RESGATAR", "Veja se a <span class='hl'>portabilidade</span> resolve",
                    "Se o problema é taxa alta ou rendimento fraco, dá pra levar o dinheiro pra outro plano do mesmo tipo (PGBL pra PGBL, VGBL pra VGBL) sem resgatar e sem IR na troca.", 6, t, accent="#FFC93C"),
        photo_slide(LOGO, photo, "GUARDA ISSO", "Você sabe a <span class='hl'>carência do seu plano</span>?",
                    "Manda pra quem tem medo de deixar dinheiro preso.", 7, t),
    ])


def post_03():
    t = 7
    return build("post-03-vale-a-pena-seguro-vida-resgatavel", [
        notebook_slide(LOGO, "VALE A PENA?",
                       "Seguro de vida resgatável:<br><span class='hl'>vale a pena</span>?",
                       [], "O seguro que devolve dinheiro. Mas tem letra miúda. 👇", 1, t),
        notebook_slide(LOGO, "COMO FUNCIONA", "O prêmio é <span class='hl'>dividido em dois</span>",
                       [{"label": "Uma parte", "value": "paga a proteção", "highlight": True},
                        {"label": "Outra parte", "value": "forma uma reserva"}],
                       "A reserva pode ser resgatada depois de um prazo.", 2, t),
        notebook_slide(LOGO, "O PRAZO", "O resgate tem <span class='hl'>carência</span>",
                       [{"label": "Prazo citado", "value": "de 2 a 5 anos", "highlight": True},
                        {"label": "Quem define", "value": "cada produto"}],
                       "Antes disso, o dinheiro não sai.", 3, t),
        notebook_slide(LOGO, "O CUSTO", "A parcela costuma ser <span class='hl'>mais alta</span>",
                       [{"label": "Vida tradicional", "value": "parcela menor"},
                        {"label": "Vida resgatável", "value": "parcela maior", "highlight": True}],
                       "Você paga a proteção e a reserva ao mesmo tempo.", 4, t),
        notebook_slide(LOGO, "NÃO É INVESTIMENTO", "O retorno é <span class='hl'>baixo</span>",
                       [{"label": "Rendimento", "value": "modesto", "highlight": True},
                        {"label": "Resgate", "value": "pode ter descontos"}],
                       "Peça o quadro de resgate ano a ano antes de assinar.", 5, t),
        notebook_slide(LOGO, "A COMPARAÇÃO", "Faça essa <span class='hl'>conta</span> antes",
                       [{"label": "Opção A", "value": "resgatável"},
                        {"label": "Opção B", "value": "tradicional + investir a diferença", "highlight": True}],
                       "Compare o valor final das duas, com o seu corretor.", 6, t),
        notebook_slide(LOGO, "ENTÃO, VALE A PENA?", "Vale pra quem <span class='hl'>não guarda dinheiro</span> sozinho",
                       [], "Essa lista é grande demais pra decorar: salva pra consultar depois.", 7, t),
    ])


def post_04():
    photo = p("ref-pexels-house.jpg")
    t = 7
    return build("post-04-caso-pratico-retrospectiva-seguro-2026", [
        photo_slide(LOGO, photo, "CASO PRÁTICO",
                    "\"Meu seguro <span class='hl'>não fez nada</span><br>este ano\". Será?",
                    "Caso ilustrativo, baseado em situações comuns. Não é caso real identificável.", 1, t),
        photo_slide(LOGO, photo, "JANEIRO", "Pneu furado <span class='hl'>na estrada</span>",
                    "Na volta da praia, a assistência 24h do seguro auto mandou socorro pra troca do pneu. Sem custo extra, dentro dos limites do plano.", 2, t, accent="#FF8A65"),
        photo_slide(LOGO, photo, "ABRIL", "Chave trancada <span class='hl'>dentro de casa</span>",
                    "O seguro residencial tinha chaveiro na assistência. Muita gente paga isso e nem lembra que tem.", 3, t, accent="#FFC93C"),
        photo_slide(LOGO, photo, "JULHO", "Pane longe de casa: <span class='hl'>guincho</span>",
                    "Guincho é um dos serviços mais usados da assistência. Atenção ao limite de quilometragem do seu plano.", 4, t, accent="#FFC93C"),
        photo_slide(LOGO, photo, "OUTUBRO", "Chuveiro queimado: <span class='hl'>eletricista</span>",
                    "Eletricista e encanador são serviços comuns da assistência residencial, com número de usos por ano.", 5, t, accent="#7BFFC0"),
        photo_slide(LOGO, photo, "E O BÔNUS?", "Assistência <span class='hl'>não é sinistro</span>",
                    "Em vários produtos, usar a assistência não reduz o bônus na renovação. Confirme a regra no manual da sua apólice.", 6, t, accent="#FFC93C"),
        photo_slide(LOGO, photo, "GUARDA ISSO", "E o seu seguro, <span class='hl'>te segurou em 2026</span>?",
                    "Manda pra quem acha que paga seguro à toa.", 7, t),
    ])


def post_05():
    t = 7
    return build("post-05-papo-corretor-seguro-rural-psr-2027", [
        notebook_slide(LOGO, "PAPO DE CORRETOR",
                       "Seguro rural em 2027:<br>o que o <span class='hl'>orçamento</span> diz",
                       [], "Dados pra conversar com o cliente do agro. 👇", 1, t),
        notebook_slide(LOGO, "A PROPOSTA", "PSR no projeto de <span class='hl'>Orçamento 2027</span>",
                       [{"label": "Previsto no PLOA", "value": "R$ 1,2 bilhão", "highlight": True},
                        {"label": "Recursos livres", "value": "R$ 318,5 milhões"}],
                       "O resto depende de recursos condicionados.", 2, t),
        notebook_slide(LOGO, "A CONTA", "Cerca de <span class='hl'>metade</span> do necessário",
                       [{"label": "Estimativa FGV Agro", "value": "R$ 2,37 bilhões", "highlight": True},
                        {"label": "Referência", "value": "cobertura de 2021"}],
                       "Cálculo do Observatório do Seguro Rural (FGV Agro).", 3, t),
        notebook_slide(LOGO, "EM 2026", "Recurso <span class='hl'>bloqueado</span>",
                       [{"label": "Bloqueio no PSR", "value": "R$ 461,7 milhões", "highlight": True},
                        {"label": "Fonte", "value": "Mapa, set/2026"}],
                       "Liberação incerta no pico do plantio.", 4, t),
        notebook_slide(LOGO, "O EFEITO", "Menos produtor <span class='hl'>com subvenção</span>",
                       [{"label": "Produtores 2024", "value": "86.443"},
                        {"label": "Produtores 2025", "value": "42.026", "highlight": True},
                        {"label": "Área da lavoura coberta", "value": "3,3%"}],
                       "Queda de 51,4% em um ano.", 5, t),
        notebook_slide(LOGO, "A ABORDAGEM", "Venda o seguro, <span class='hl'>não a subvenção</span>",
                       [{"label": "Cliente", "value": "simular sem subvenção", "highlight": True},
                        {"label": "Também", "value": "máquinas e benfeitorias"}],
                       "Quem planeja sem contar com o PSR não é pego de surpresa.", 6, t),
        notebook_slide(LOGO, "GUARDA ESSE POST", "Leve o tema pra <span class='hl'>safra 2027</span>",
                       [], "Confira a liberação no Mapa antes de cotar. Manda pro colega corretor.", 7, t),
    ])


def post_06(src, n):
    out = os.path.join(CONTENT, SEM, "post-06-teste-domingo-seguro-auto-carro-alugado")
    os.makedirs(out, exist_ok=True)
    for i in range(1, n + 1):
        shutil.copyfile(os.path.join(src, f"slide-{i:02d}.png"), os.path.join(out, f"slide-{i:02d}.png"))


if __name__ == "__main__":
    s1 = post_01()
    post_02(); post_03(); post_04(); post_05()
    post_06(s1, 7)
    print("Lote 20 gerado.")
