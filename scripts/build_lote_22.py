"""Gera o Lote 22 — Mito: bateu num animal na estrada, ninguem paga? (STJ Tema 1122); Mito:
previdencia privada tem FGC?; Vale a pena: titulo de capitalizacao; Caso pratico: seguro de vida
que a familia nao sabia que existia; Papo de Corretor: novas regras do corretor em janeiro/2027
(CNSP 493, norma Susep de 16/12/2026, CNSP 498). Seguro saude nunca entra."""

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
SEM = "semana-22"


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
    return build("post-01-mito-animal-na-pista-concessionaria", [
        photo_slide(LOGO, photo, "MITO OU VERDADE",
                    "Bateu num animal na estrada:<br><span class='hl'>ninguém paga</span>?",
                    "Cavalo, boi ou cachorro na pista é risco real nas viagens de fim de ano.", 1, t),
        photo_slide(LOGO, photo, "A RESPOSTA", "Na rodovia com pedágio, <span class='hl'>mito</span>",
                    "O STJ decidiu que a concessionária responde pelo acidente causado por animal doméstico na pista.", 2, t, accent="#FF8A65"),
        photo_slide(LOGO, photo, "O QUE O STJ DECIDIU", "Tema 1122: <span class='hl'>mesmo sem culpa</span>",
                    "Não precisa achar o dono do animal. Basta provar que o animal estava na pista, o acidente e o dano. A concessionária pode cobrar o dono depois.", 3, t, accent="#FFC93C"),
        photo_slide(LOGO, photo, "E O SEU SEGURO?", "Batida com animal entra na <span class='hl'>colisão</span>",
                    "Com cobertura compreensiva, a seguradora paga o conserto (com franquia) e depois pode cobrar a concessionária. Confira as condições da sua apólice.", 4, t, accent="#FFC93C"),
        photo_slide(LOGO, photo, "SEM SEGURO?", "Dá pra cobrar <span class='hl'>a concessionária</span>",
                    "Comece pelo SAC ou ouvidoria da rodovia. Se negarem, a Justiça. Em estrada sem concessão, a discussão é outra.", 5, t, accent="#7BFFC0"),
        photo_slide(LOGO, photo, "NA HORA", "Sinalize e <span class='hl'>registre tudo</span>",
                    "Pisca-alerta, triângulo e socorro da rodovia. Depois: fotos do animal e do local, boletim de ocorrência e o número do atendimento.", 6, t, accent="#FFC93C"),
        photo_slide(LOGO, photo, "GUARDA ISSO", "Vai pegar <span class='hl'>estrada nas festas</span>?",
                    "Manda pra quem vai viajar de carro no Réveillon.", 7, t),
    ])


def post_02():
    photo = p("ref-pexels-previdencia.jpg")
    t = 7
    return build("post-02-mito-previdencia-privada-fgc", [
        photo_slide(LOGO, photo, "MITO OU VERDADE",
                    "Sua previdência privada é<br><span class='hl'>garantida pelo FGC</span>?",
                    "O FGC virou assunto. E o dinheiro do seu PGBL ou VGBL?", 1, t),
        photo_slide(LOGO, photo, "A RESPOSTA", "<span class='hl'>Mito</span>",
                    "PGBL e VGBL não têm cobertura do FGC. O FGC protege produtos bancários, como poupança, CDB, LCI e LCA.", 2, t, accent="#FF8A65"),
        photo_slide(LOGO, photo, "ENTÃO É ARRISCADO?", "O dinheiro fica num <span class='hl'>fundo separado</span>",
                    "Pela Lei 11.196/2005, os recursos ficam em fundos com patrimônio segregado, ligados ao plano, separados do caixa da seguradora.", 3, t, accent="#FFC93C"),
        photo_slide(LOGO, photo, "QUEM FISCALIZA", "Previdência aberta é <span class='hl'>supervisionada pela Susep</span>",
                    "Antes de contratar, confira se a empresa e o plano estão registrados na Susep.", 4, t, accent="#FFC93C"),
        photo_slide(LOGO, photo, "O RISCO QUE EXISTE", "Fundo tem <span class='hl'>risco de mercado</span>",
                    "A separação protege o patrimônio, mas não garante rentabilidade: as cotas sobem e descem conforme os investimentos do fundo.", 5, t, accent="#7BFFC0"),
        photo_slide(LOGO, photo, "ANTES DE ESCOLHER", "Leia o <span class='hl'>regulamento</span>",
                    "Compare taxa de administração, perfil do fundo e tabela de imposto de renda. Na dúvida, fale com um corretor.", 6, t, accent="#FFC93C"),
        photo_slide(LOGO, photo, "GUARDA ISSO", "Você sabia <span class='hl'>dessa diferença</span>?",
                    "Manda pra quem acha que tudo tem FGC.", 7, t),
    ])


def post_03():
    t = 7
    return build("post-03-vale-a-pena-titulo-de-capitalizacao", [
        notebook_slide(LOGO, "VALE A PENA?",
                       "Título de capitalização:<br><span class='hl'>vale a pena</span>?",
                       [], "Não é seguro e não é investimento. 👇", 1, t),
        notebook_slide(LOGO, "O QUE É", "Regulado pela <span class='hl'>Susep</span>",
                       [{"label": "É seguro?", "value": "não"},
                        {"label": "É investimento?", "value": "não", "highlight": True},
                        {"label": "O que é", "value": "reserva + sorteios"}],
                       "Parte do que você paga vira reserva. O resto paga sorteios e custos.", 2, t),
        notebook_slide(LOGO, "RENDIMENTO", "Rende <span class='hl'>menos que a poupança</span>",
                       [{"label": "Resgate no fim do prazo", "value": "abaixo da poupança", "highlight": True},
                        {"label": "Lucro no resgate", "value": "tem imposto"}],
                       "A regra permite rendimento menor que o da poupança.", 3, t),
        notebook_slide(LOGO, "RESGATE ANTECIPADO", "Sair antes <span class='hl'>pode custar caro</span>",
                       [{"label": "Antes do prazo", "value": "pode voltar menos", "highlight": True},
                        {"label": "Carência", "value": "pode existir"}],
                       "Cada empresa define quanto devolve. Leia as condições.", 4, t),
        notebook_slide(LOGO, "TIPOS", "Existem <span class='hl'>6 modalidades</span>",
                       [{"label": "Tradicional", "value": "reserva + sorteio"},
                        {"label": "Incentivo", "value": "promoção, sem resgate"},
                        {"label": "Instrumento de garantia", "value": "no lugar do fiador", "highlight": True}],
                       "Há também compra programada, popular e filantropia premiável.", 5, t),
        notebook_slide(LOGO, "E A GARANTIA?", "Também <span class='hl'>não tem FGC</span>",
                       [{"label": "FGC", "value": "não cobre", "highlight": True},
                        {"label": "Quem fiscaliza", "value": "Susep"}],
                       "Confira o registro do título no site da Susep.", 6, t),
        notebook_slide(LOGO, "ENTÃO, VALE A PENA?", "Vale pra <span class='hl'>sorteio ou garantia</span>, não pra investir",
                       [], "Essa lista é grande demais pra decorar: salva pra consultar depois.", 7, t),
    ])


def post_04():
    photo = p("ref-pexels-contract.jpg")
    t = 7
    return build("post-04-caso-pratico-seguro-de-vida-esquecido", [
        photo_slide(LOGO, photo, "CASO PRÁTICO",
                    "Seu pai tinha <span class='hl'>seguro de vida</span><br>e ninguém sabia?",
                    "Caso ilustrativo, baseado em situações comuns. Não é caso real identificável.", 1, t),
        photo_slide(LOGO, photo, "O CASO", "Meses depois, <span class='hl'>uma pista no extrato</span>",
                    "Organizando os papéis, a família acha um débito mensal de seguro de vida. Ninguém sabia quem era o beneficiário.", 2, t, accent="#FF8A65"),
        photo_slide(LOGO, photo, "POR QUE ACONTECE", "A seguradora <span class='hl'>não procura a família</span>",
                    "Sem aviso, a seguradora pode nem saber da morte. O pedido depende de alguém tomar a iniciativa.", 3, t, accent="#FFC93C"),
        photo_slide(LOGO, photo, "ONDE PROCURAR", "Busca gratuita <span class='hl'>na CNseg</span>",
                    "A CNseg tem um sistema de localização de seguros de vida e previdência de quem faleceu, com certidão de óbito e documentos. Também dá pra pedir à Susep.", 4, t, accent="#FFC93C"),
        photo_slide(LOGO, photo, "PISTAS EM CASA", "Extrato, e-mail e <span class='hl'>holerite</span>",
                    "Débito no banco ou no cartão, desconto em folha (seguro de vida da empresa), e-mails de seguradora e o contato do corretor.", 5, t, accent="#7BFFC0"),
        photo_slide(LOGO, photo, "NÃO DEIXE PRA DEPOIS", "O pedido <span class='hl'>tem prazo</span>",
                    "O direito de cobrar a indenização prescreve. E não precisa esperar o inventário: o capital do seguro de vida não é herança.", 6, t, accent="#FFC93C"),
        photo_slide(LOGO, photo, "GUARDA ISSO", "Sua família sabe <span class='hl'>do seu seguro</span>?",
                    "Aproveite o encontro de Natal pra contar quem é o beneficiário.", 7, t),
    ])


def post_05():
    t = 7
    return build("post-05-papo-corretor-novas-regras-janeiro-2027", [
        notebook_slide(LOGO, "PAPO DE CORRETOR",
                       "Janeiro de 2027:<br>as <span class='hl'>novas regras</span> do corretor",
                       [], "Três normas que mexem na sua rotina. 👇", 1, t),
        notebook_slide(LOGO, "RESOLUÇÃO CNSP 493/2026", "Vigência em <span class='hl'>janeiro de 2027</span>",
                       [{"label": "Publicada no DOU", "value": "julho de 2026"},
                        {"label": "Vigência", "value": "180 dias depois", "highlight": True},
                        {"label": "Consolida", "value": "13 resoluções"}],
                       "Confira a data exata no texto oficial.", 2, t),
        notebook_slide(LOGO, "COMISSÃO", "Registro suspenso = <span class='hl'>sem comissão</span>",
                       [{"label": "Registro suspenso ou cancelado", "value": "sem comissão", "highlight": True},
                        {"label": "Atualização contínua (art. 15)", "value": "dever"}],
                       "Mantenha o registro e os cursos em dia.", 3, t),
        notebook_slide(LOGO, "SUSEP, 16/12/2026", "Habilitação <span class='hl'>por segmento</span>",
                       [{"label": "1", "value": "Microsseguros"},
                        {"label": "2", "value": "Capitalização"},
                        {"label": "3", "value": "Pessoas e previdência"},
                        {"label": "4", "value": "Danos ordinários"},
                        {"label": "5", "value": "Danos complexos", "highlight": True}],
                       "Um corretor pode somar habilitações.", 4, t),
        notebook_slide(LOGO, "REGISTRO", "Tudo no <span class='hl'>SRC</span>",
                       [{"label": "Faturamento bruto do ano", "value": "informar no SRC", "highlight": True},
                        {"label": "Validade do registro", "value": "indeterminada"}],
                       "Regra de transição: confira o texto final publicado.", 5, t),
        notebook_slide(LOGO, "RESOLUÇÃO CNSP 498/2026", "Novo regime <span class='hl'>de penalidades</span>",
                       [{"label": "Vigência", "value": "01/01/2027", "highlight": True},
                        {"label": "Substitui", "value": "CNSP 393/2020"}],
                       "As multas variam conforme a gravidade da infração.", 6, t),
        notebook_slide(LOGO, "GUARDA ESSE POST", "Faça o <span class='hl'>check-up</span> antes de janeiro",
                       [{"label": "Dados no SRC", "value": "atualizados"},
                        {"label": "Cursos de atualização", "value": "comprovados", "highlight": True}],
                       "Manda pro colega corretor.", 7, t),
    ])


def post_06(src, n):
    out = os.path.join(CONTENT, SEM, "post-06-teste-domingo-animal-na-pista-concessionaria")
    os.makedirs(out, exist_ok=True)
    for i in range(1, n + 1):
        shutil.copyfile(os.path.join(src, f"slide-{i:02d}.png"), os.path.join(out, f"slide-{i:02d}.png"))


if __name__ == "__main__":
    s1 = post_01()
    post_02(); post_03(); post_04(); post_05()
    post_06(s1, 7)
    print("Lote 22 gerado.")
