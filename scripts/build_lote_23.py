"""Gera o Lote 23 — Mito: IPVA/licenciamento atrasado faz perder o seguro auto?; Mito: seguro
renova sozinho? (Lei 15.040/2024, art. 53); Vale a pena: seguro educacional; Caso pratico: fogos de
Reveillon e seguro residencial; Papo de Corretor: numeros da Susep ate outubro/2026.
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
SEM = "semana-23"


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
    photo = p("ref-pexels-bmw-damaged.jpg")
    t = 7
    return build("post-01-mito-ipva-atrasado-seguro-auto", [
        photo_slide(LOGO, photo, "MITO OU VERDADE",
                    "IPVA atrasado faz você<br><span class='hl'>perder o seguro</span>?",
                    "Janeiro chega com imposto do carro. E muita gente com essa dúvida.", 1, t),
        photo_slide(LOGO, photo, "A RESPOSTA", "Em regra, <span class='hl'>mito</span>",
                    "IPVA ou licenciamento vencido, sozinho, não costuma ser motivo pra seguradora negar uma batida ou um roubo.", 2, t, accent="#FF8A65"),
        photo_slide(LOGO, photo, "POR QUÊ", "Dívida não <span class='hl'>causa batida</span>",
                    "Pra negar por agravamento do risco, a seguradora precisa mostrar que a sua conduta aumentou o risco de verdade.", 3, t),
        photo_slide(LOGO, photo, "ONDE PESA NO BOLSO", "Perda total ou roubo: <span class='hl'>vem desconto</span>",
                    "Na indenização integral, IPVA, licenciamento e multas em aberto costumam ser abatidos do valor que você recebe.", 4, t, accent="#FF8A65"),
        photo_slide(LOGO, photo, "NÃO CONFUNDA", "Parcela do seguro é <span class='hl'>outra história</span>",
                    "Atrasar o pagamento do próprio seguro pode suspender a cobertura, depois de aviso da seguradora.", 5, t),
        photo_slide(LOGO, photo, "E NA RUA?", "Sem licenciamento, <span class='hl'>o carro pode ser removido</span>",
                    "Rodar com licenciamento vencido é infração gravíssima (art. 230, V, do Código de Trânsito). Isso o seguro não resolve.", 6, t, accent="#7BFFC0"),
        photo_slide(LOGO, photo, "GUARDA ISSO", "Confira os débitos <span class='hl'>antes de precisar</span>",
                    "E leia as condições da sua apólice. Manda pra quem ainda não pagou o IPVA.", 7, t),
    ])


def post_02():
    photo = p("ref-pexels-previdencia.jpg")
    t = 7
    return build("post-02-mito-seguro-renova-sozinho", [
        photo_slide(LOGO, photo, "MITO OU VERDADE",
                    "Seu seguro<br><span class='hl'>renova sozinho</span>?",
                    "Tem gente que descobre a resposta no dia do acidente.", 1, t),
        photo_slide(LOGO, photo, "A RESPOSTA", "Só se a <span class='hl'>apólice prever</span>",
                    "Sem previsão de renovação automática, acabou a vigência, acabou a cobertura.", 2, t, accent="#FF8A65"),
        photo_slide(LOGO, photo, "SE A SUA PREVÊ", "A seguradora avisa <span class='hl'>30 dias antes</span>",
                    "Pela Lei 15.040/2024 (art. 53), ela precisa comunicar até 30 dias antes do fim se não vai renovar ou se quer mudar as condições.", 3, t),
        photo_slide(LOGO, photo, "E SE ELA NÃO AVISAR?", "O contrato <span class='hl'>se renova</span>",
                    "Nos seguros com renovação automática, o silêncio da seguradora renova o contrato.", 4, t, accent="#7BFFC0"),
        photo_slide(LOGO, photo, "NOVIDADE", "Carro e casa: <span class='hl'>5 de janeiro de 2027</span>",
                    "Contrato feito ou renovado a partir dessa data segue a Resolução CNSP 496. Mudou alguma condição? Precisa da sua concordância.", 5, t),
        photo_slide(LOGO, photo, "FAÇA HOJE", "Abra a apólice e olhe <span class='hl'>duas coisas</span>",
                    "1) A data do fim da vigência. 2) Se existe cláusula de renovação automática. Coloque um lembrete 30 dias antes.", 6, t, accent="#7BFFC0"),
        photo_slide(LOGO, photo, "GUARDA ISSO", "Quando <span class='hl'>vence o seu</span>?",
                    "Manda pra quem nunca olhou a data da apólice.", 7, t),
    ])


def post_03():
    t = 7
    return build("post-03-vale-a-pena-seguro-educacional", [
        notebook_slide(LOGO, "VALE A PENA?",
                       "Seguro educacional:<br><span class='hl'>vale a pena</span>?",
                       [], "Ele aparece na época da matrícula. Veja o que faz antes de assinar. 👇", 1, t),
        notebook_slide(LOGO, "O QUE É", "Paga a escola se <span class='hl'>a renda faltar</span>",
                       [{"label": "Morte", "value": "de quem paga"},
                        {"label": "Invalidez", "value": "por acidente"},
                        {"label": "Incapacidade", "value": "temporária"},
                        {"label": "Desemprego", "value": "perda de renda", "highlight": True}],
                       "São as coberturas mais comuns, segundo a Susep. Cada apólice escolhe as suas.", 2, t),
        notebook_slide(LOGO, "QUANTO PAGA", "Tem <span class='hl'>limite de parcelas</span>",
                       [{"label": "Desemprego", "value": "3 a 6 meses, em geral", "highlight": True},
                        {"label": "Morte", "value": "varia por plano"}],
                       "Em caso de morte, há planos que pagam até o fim do ano letivo. Confira o seu.", 3, t),
        notebook_slide(LOGO, "ATENÇÃO", "Existe <span class='hl'>carência</span>",
                       [{"label": "Desemprego na carência", "value": "você paga", "highlight": True}],
                       "Se o problema acontecer dentro da carência, a mensalidade continua com você. Pergunte também quais vínculos de trabalho são aceitos.", 4, t),
        notebook_slide(LOGO, "SEU DIREITO", "A adesão é <span class='hl'>opcional</span>",
                       [{"label": "Seguro embutido sem avisar", "value": "não pode", "highlight": True}],
                       "A Susep condena incluir o seguro na mensalidade sem consultar o responsável. Olhe o boleto e o contrato da escola.", 5, t),
        notebook_slide(LOGO, "PRA QUEM?", "Depende da <span class='hl'>sua reserva</span>",
                       [{"label": "Uma renda só, sem reserva", "value": "faz sentido", "highlight": True},
                        {"label": "Já tem vida + reserva", "value": "compare antes"}],
                       "Um seguro de vida pode já cumprir parte desse papel.", 6, t),
        notebook_slide(LOGO, "ENTÃO, VALE A PENA?", "Vale pra quem <span class='hl'>não tem reserva</span> pra segurar a escola",
                       [], "É muita regra pra decorar: salva pra conferir na hora da matrícula.", 7, t),
    ])


def post_04():
    photo = p("ref-pexels-house.jpg")
    t = 7
    return build("post-04-caso-pratico-fogos-reveillon-residencial", [
        photo_slide(LOGO, photo, "CASO PRÁTICO",
                    "Os fogos atingiram<br>sua casa. <span class='hl'>O seguro paga</span>?",
                    "Caso ilustrativo, baseado em situações comuns. Não é caso real identificável.", 1, t),
        photo_slide(LOGO, photo, "O CASO", "Meia-noite, <span class='hl'>rojão no telhado</span>",
                    "Alguém solta fogos na rua. Um deles cai no telhado e começa um incêndio. A família tem seguro residencial.", 2, t, accent="#FF8A65"),
        photo_slide(LOGO, photo, "O PONTO DE PARTIDA", "Incêndio é <span class='hl'>cobertura básica</span>",
                    "O seguro residencial costuma cobrir incêndio, queda de raio e explosão. Mas a resposta não acaba aqui.", 3, t, accent="#7BFFC0"),
        photo_slide(LOGO, photo, "A LETRA MIÚDA", "Tem apólice que <span class='hl'>exclui fogos</span>",
                    "Algumas condições gerais excluem incêndio e explosão ligados a uso, guarda ou manuseio de fogos de artifício. O texto varia: leia o seu.", 4, t, accent="#FF8A65"),
        photo_slide(LOGO, photo, "E QUEM SOLTOU?", "Quem causa o dano <span class='hl'>deve reparar</span>",
                    "É a regra do Código Civil (arts. 186 e 927). O difícil é provar quem foi: vídeo e testemunha ajudam muito.", 5, t),
        photo_slide(LOGO, photo, "NA HORA", "Bombeiros <span class='hl'>193</span>. Depois, registre",
                    "Fotos, vídeos, contato de testemunhas e boletim de ocorrência. Avise a seguradora logo e não descarte nada antes da vistoria.", 6, t, accent="#7BFFC0"),
        photo_slide(LOGO, photo, "GUARDA ISSO", "Procure a palavra <span class='hl'>\"fogos\"</span> na sua apólice",
                    "Leva um minuto. Manda pra quem tem casa e vai passar a virada fora.", 7, t),
    ])


def post_05():
    t = 7
    return build("post-05-papo-corretor-numeros-susep-outubro-2026", [
        notebook_slide(LOGO, "PAPO DE CORRETOR",
                       "Onde o mercado <span class='hl'>cresceu de verdade</span> em 2026",
                       [], "Dados da Susep, de janeiro a outubro. Já descontando a inflação. 👇", 1, t),
        notebook_slide(LOGO, "O TOTAL", "R$ 349,95 bi, mas <span class='hl'>caiu no real</span>",
                       [{"label": "Crescimento nominal", "value": "+1,05%"},
                        {"label": "Crescimento real", "value": "-3,21%", "highlight": True}],
                       "Soma seguros, previdência aberta e capitalização.", 2, t),
        notebook_slide(LOGO, "DANOS + PESSOAS", "Só seguros: <span class='hl'>quase estável</span>",
                       [{"label": "Receita (sem VGBL)", "value": "R$ 193,50 bi"},
                        {"label": "Nominal", "value": "+4,84%"},
                        {"label": "Real", "value": "+0,44%", "highlight": True}],
                       "Crescer 5% na carteira foi, na prática, empatar com a inflação.", 3, t),
        notebook_slide(LOGO, "AUTO", "Auto <span class='hl'>andou pouco</span>",
                       [{"label": "Prêmios", "value": "R$ 53,48 bi"},
                        {"label": "Nominal", "value": "+5,52%"},
                        {"label": "Real", "value": "+1,08%", "highlight": True}],
                       "O ramo cresceu só um pouco acima da inflação.", 4, t),
        notebook_slide(LOGO, "VIDA E PRESTAMISTA", "Pessoas <span class='hl'>puxou mais</span>",
                       [{"label": "Vida: prêmios", "value": "R$ 33,88 bi"},
                        {"label": "Vida: real", "value": "+2,23%", "highlight": True},
                        {"label": "Prestamista: real", "value": "+8,18%", "highlight": True}],
                       "Prêmio maior não quer dizer, por si só, mais gente segurada.", 5, t),
        notebook_slide(LOGO, "ACUMULAÇÃO", "Previdência <span class='hl'>recuou</span>",
                       [{"label": "Receita até outubro", "value": "R$ 130,21 bi"},
                        {"label": "Nominal", "value": "-2,16%", "highlight": True}],
                       "Esse bloco ajudou a puxar o total do setor pra baixo.", 6, t),
        notebook_slide(LOGO, "PRA COMEÇAR 2027", "Quantos clientes de auto <span class='hl'>têm vida</span> com você?",
                       [], "Tire esse número da sua carteira em janeiro. Manda pro colega corretor.", 7, t),
    ])


def post_06(src, n):
    out = os.path.join(CONTENT, SEM, "post-06-teste-domingo-ipva-atrasado-seguro-auto")
    os.makedirs(out, exist_ok=True)
    for i in range(1, n + 1):
        shutil.copyfile(os.path.join(src, f"slide-{i:02d}.png"), os.path.join(out, f"slide-{i:02d}.png"))


if __name__ == "__main__":
    s1 = post_01()
    post_02(); post_03(); post_04(); post_05()
    post_06(s1, 7)
    print("Lote 23 gerado.")
