"""Gera o Lote 19 — Mito: seguro obrigatorio de embarcacoes (DPEM); Mito: previdencia privada e
imposto de heranca (ITCMD, STF Tema 1.214); Vale a pena: seguro DIT para autonomo; Caso pratico:
vendi o carro com o seguro ativo; Papo de Corretor: verao e o seguro nautico/DPEM.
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
SEM = "semana-19"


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
    photo = p("bg-agua-gradiente.jpg")
    t = 7
    return build("post-01-mito-seguro-obrigatorio-embarcacoes-dpem", [
        photo_slide(LOGO, photo, "MITO OU VERDADE",
                    "Barco e jet ski<br>não têm <span class='hl'>seguro obrigatório</span>?",
                    "Muita gente vai pra água no verão sem saber disso.", 1, t),
        photo_slide(LOGO, photo, "A RESPOSTA", "<span class='hl'>Mito</span>: existe o DPEM",
                    "É o seguro obrigatório de embarcações, previsto na Lei 8.374/1991. É conhecido como o \"DPVAT das águas\".", 2, t, accent="#FF8A65"),
        photo_slide(LOGO, photo, "VOLTOU A VALER", "Exigido de novo <span class='hl'>desde julho de 2024</span>",
                    "Ficou suspenso a partir de 2016, sem seguradora oferecendo. Desde 1º/07/2024, a Marinha exige o DPEM nos processos da embarcação.", 3, t, accent="#FFC93C"),
        photo_slide(LOGO, photo, "O QUE COBRE", "Protege <span class='hl'>pessoas</span>, não o barco",
                    "Morte e invalidez permanente (até R$ 13.500) e despesas médicas (até R$ 2.700), pelos limites da Resolução CNSP 435/2022.", 4, t, accent="#FFC93C"),
        photo_slide(LOGO, photo, "O QUE NÃO COBRE", "Casco e motor <span class='hl'>ficam de fora</span>",
                    "Dano à própria embarcação, roubo e prejuízo maior causado a terceiros dependem de um seguro náutico contratado à parte.", 5, t, accent="#7BFFC0"),
        photo_slide(LOGO, photo, "O DADO", "Só cerca de <span class='hl'>1 em cada 4</span> tem DPEM",
                    "Levantamento citado pelo Metrópoles (nov/2026) aponta que o seguro cobre só 25% da frota náutica do país.", 6, t, accent="#FFC93C"),
        photo_slide(LOGO, photo, "GUARDA ISSO", "Vai pra água <span class='hl'>neste verão</span>?",
                    "Manda pra quem tem barco, lancha ou jet ski.", 7, t),
    ])


def post_02():
    photo = p("ref-pexels-previdencia.jpg")
    t = 7
    return build("post-02-mito-previdencia-imposto-heranca", [
        photo_slide(LOGO, photo, "MITO OU VERDADE",
                    "Previdência privada:<br>herdeiro paga <span class='hl'>imposto de herança</span>?",
                    "Dúvida que aparece em todo planejamento de família.", 1, t),
        photo_slide(LOGO, photo, "A RESPOSTA", "<span class='hl'>Mito</span>, decidiu o STF",
                    "Em dezembro de 2024, o STF julgou inconstitucional cobrar ITCMD sobre o que o beneficiário recebe de PGBL e VGBL quando o titular morre.", 2, t, accent="#FF8A65"),
        photo_slide(LOGO, photo, "VALE PRA TODOS", "Decisão com <span class='hl'>repercussão geral</span>",
                    "O caso era de uma lei do Rio de Janeiro (Tema 1.214), mas a tese fixada vale para todos os estados.", 3, t, accent="#FFC93C"),
        photo_slide(LOGO, photo, "E A REFORMA TRIBUTÁRIA?", "A cobrança <span class='hl'>saiu do texto</span>",
                    "O projeto que regulamentou a reforma (PLP 108/2024, hoje Lei Complementar 227/2026) chegou a prever o imposto, mas a Câmara retirou esse trecho.", 4, t, accent="#FFC93C"),
        photo_slide(LOGO, photo, "ATENÇÃO", "Não protege <span class='hl'>simulação</span>",
                    "O STF ressalvou casos em que o plano é usado só para fugir do imposto, sem finalidade de previdência. Esses podem ser questionados.", 5, t, accent="#7BFFC0"),
        photo_slide(LOGO, photo, "FAÇA HOJE", "Confira os <span class='hl'>beneficiários</span>",
                    "Com beneficiário indicado no plano, o pagamento é feito a ele. Mantenha a indicação atualizada e confirme as regras do seu plano.", 6, t, accent="#FFC93C"),
        photo_slide(LOGO, photo, "GUARDA ISSO", "Você sabe quem está <span class='hl'>no seu plano</span>?",
                    "Manda pra quem tem previdência e nunca olhou isso.", 7, t),
    ])


def post_03():
    t = 7
    return build("post-03-vale-a-pena-seguro-dit-autonomo", [
        notebook_slide(LOGO, "VALE A PENA?",
                       "Seguro DIT pra autônomo:<br><span class='hl'>vale a pena</span>?",
                       [], "Se você parar de trabalhar, a renda para junto? 👇", 1, t),
        notebook_slide(LOGO, "O QUE É", "Uma <span class='hl'>diária</span> enquanto você não trabalha",
                       [{"label": "Paga", "value": "diária contratada", "highlight": True},
                        {"label": "Quando", "value": "doença ou acidente afasta"}],
                       "DIT = Diária por Incapacidade Temporária. Costuma vir junto do seguro de vida.", 2, t),
        notebook_slide(LOGO, "FRANQUIA", "Os primeiros dias <span class='hl'>não são pagos</span>",
                       [{"label": "Franquias comuns", "value": "15, 30, 45 ou 60 dias", "highlight": True},
                        {"label": "Franquia maior", "value": "prêmio menor"}],
                       "Escolha pela sua reserva de emergência.", 3, t),
        notebook_slide(LOGO, "CARÊNCIA", "Doença pode ter <span class='hl'>carência</span>",
                       [{"label": "Acidente", "value": "em geral, sem carência", "highlight": True},
                        {"label": "Doença", "value": "varia por apólice"}],
                       "Confira o prazo na proposta antes de assinar.", 4, t),
        notebook_slide(LOGO, "EXEMPLO", "Uma <span class='hl'>simulação</span> real",
                       [{"label": "Diária", "value": "R$ 263"},
                        {"label": "Franquia", "value": "10 dias"},
                        {"label": "Começa a pagar", "value": "no 11º dia", "highlight": True},
                        {"label": "Prazo máximo", "value": "até 365 dias"}],
                       "Exemplo divulgado por uma seguradora, não é tabela oficial.", 5, t),
        notebook_slide(LOGO, "LEIA AS EXCLUSÕES", "O que costuma <span class='hl'>ficar de fora</span>",
                       [{"label": "Cirurgia plástica", "value": "em geral, excluída", "highlight": True},
                        {"label": "Gravidez e parto", "value": "em geral, fora"}],
                       "O afastamento é comprovado com laudo e exames.", 6, t),
        notebook_slide(LOGO, "ENTÃO, VALE A PENA?", "Vale se a renda <span class='hl'>depende só de você</span>",
                       [], "Essa lista é grande demais pra decorar: salva pra consultar depois.", 7, t),
    ])


def post_04():
    photo = p("ref-pexels-flood.jpg")
    t = 7
    return build("post-04-caso-pratico-vendi-carro-seguro-ativo", [
        photo_slide(LOGO, photo, "CASO PRÁTICO",
                    "Vendi o carro, mas o<br>seguro <span class='hl'>ainda está ativo</span>. E agora?",
                    "Caso ilustrativo, baseado em dúvida comum. Não é caso real identificável.", 1, t),
        photo_slide(LOGO, photo, "A SITUAÇÃO", "Venda fechada no <span class='hl'>fim de ano</span>",
                    "Imagine alguém que vende o carro para trocar de modelo, com o seguro pago até o meio do ano que vem.", 2, t, accent="#FF8A65"),
        photo_slide(LOGO, photo, "PASSO 1", "Não cancele <span class='hl'>antes da entrega</span>",
                    "Até entregar a chave e assinar a transferência, o carro ainda é seu. Um acidente nesse intervalo ficaria sem cobertura.", 3, t, accent="#FFC93C"),
        photo_slide(LOGO, photo, "PASSO 2", "Comunique a venda <span class='hl'>ao Detran</span>",
                    "O art. 134 do Código de Trânsito exige a comunicação. Sem ela, o vendedor responde junto pelas multas até a data do aviso.", 4, t, accent="#FFC93C"),
        photo_slide(LOGO, photo, "PASSO 3", "O seguro <span class='hl'>não vai junto</span>",
                    "O comprador contrata o próprio seguro. Avise a seguradora pelo seu corretor: dá para trocar o veículo na apólice ou cancelar.", 5, t, accent="#7BFFC0"),
        photo_slide(LOGO, photo, "PASSO 4", "Peça a <span class='hl'>devolução proporcional</span>",
                    "No cancelamento, em geral há restituição de parte do prêmio pelo tempo não usado, conforme a apólice. E o bônus é seu, não do carro.", 6, t, accent="#FFC93C"),
        photo_slide(LOGO, photo, "GUARDA ISSO", "Vai trocar de carro <span class='hl'>nas férias</span>?",
                    "Manda pra quem está vendendo o carro.", 7, t),
    ])


def post_05():
    t = 7
    return build("post-05-papo-corretor-verao-nautico-dpem", [
        notebook_slide(LOGO, "PAPO DE CORRETOR",
                       "Verão é temporada<br>de <span class='hl'>seguro náutico</span>",
                       [], "Dados pra puxar o assunto com a carteira. 👇", 1, t),
        notebook_slide(LOGO, "O CENÁRIO", "Mercado ainda <span class='hl'>pouco atendido</span>",
                       [{"label": "Frota com DPEM", "value": "cerca de 25%", "highlight": True},
                        {"label": "Fonte", "value": "Metrópoles, nov/2026"}],
                       "3 em cada 4 embarcações sem o obrigatório.", 2, t),
        notebook_slide(LOGO, "O CRESCIMENTO", "Emissões subindo <span class='hl'>rápido</span>",
                       [{"label": "DPEM, jul/25 a mai/26", "value": "+82,5%", "highlight": True},
                        {"label": "Bilhetes jul/25 a jul/26", "value": "365 mil"}],
                       "Números divulgados pela seguradora que opera o DPEM.", 3, t),
        notebook_slide(LOGO, "OS SINISTROS", "Indenizações <span class='hl'>dispararam</span>",
                       [{"label": "Alta em 2025", "value": "+1.853%", "highlight": True},
                        {"label": "Pago em 2025", "value": "+R$ 3,4 milhões"}],
                       "Dado citado pela Revista Apólice (mar/2026).", 4, t),
        notebook_slide(LOGO, "A ABORDAGEM", "DPEM abre a conversa, <span class='hl'>casco</span> completa",
                       [{"label": "DPEM", "value": "danos pessoais", "highlight": True},
                        {"label": "Seguro náutico", "value": "casco, motor, RC"}],
                       "O obrigatório não cobre a embarcação do cliente.", 5, t),
        notebook_slide(LOGO, "ONDE ESTÁ O CLIENTE", "Comece pela <span class='hl'>sua carteira</span>",
                       [{"label": "Cliente de auto", "value": "com lancha ou jet ski", "highlight": True},
                        {"label": "Também", "value": "marinas e clubes"}],
                       "Pergunte na renovação do auto e do residencial.", 6, t),
        notebook_slide(LOGO, "GUARDA ESSE POST", "Ponha o náutico no <span class='hl'>roteiro de dezembro</span>",
                       [], "Confira os limites vigentes na Susep. Manda pro colega corretor.", 7, t),
    ])


def post_06(src, n):
    out = os.path.join(CONTENT, SEM, "post-06-teste-domingo-seguro-obrigatorio-embarcacoes-dpem")
    os.makedirs(out, exist_ok=True)
    for i in range(1, n + 1):
        shutil.copyfile(os.path.join(src, f"slide-{i:02d}.png"), os.path.join(out, f"slide-{i:02d}.png"))


if __name__ == "__main__":
    s1 = post_01()
    post_02(); post_03(); post_04(); post_05()
    post_06(s1, 7)
    print("Lote 19 gerado.")
