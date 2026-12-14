"""Gera as planilhas do kit Virada Financeira (Vida em Método).

Uso: python3 gerar_planilhas.py PASTA_DE_SAIDA

Regras de design (iguais em todas):
- Faixa verde no topo com o nome e uma frase do que a planilha resolve.
- Caixa "Como usar" com no máximo 3 passos.
- Amarelo = você preenche. Verde-claro = a planilha calcula sozinha.
- Nada de fórmula escondida em célula que a pessoa precisa preencher.
"""
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.formatting.rule import CellIsRule, DataBarRule, FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as L
from openpyxl.worksheet.datavalidation import DataValidation

VERDE = "14532D"
VERDE2 = "166534"
CREME = "FBF7EF"
OURO = "D97706"
AMARELO = "FFF4C2"
AUTO = "E3F4E8"
LINHA = "E2D9C6"
CINZA = "57534E"
BRANCO = "FFFFFF"

REAL = '"R$" #,##0.00'
PCT = "0%"
DATA = "DD/MM/YYYY"
MESES = ["Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho", "Julho",
         "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"]

fino = Side(style="thin", color=LINHA)
BORDA = Border(left=fino, right=fino, top=fino, bottom=fino)


def fill(c):
    return PatternFill("solid", start_color=c, end_color=c)


def base(ws, larguras):
    ws.sheet_view.showGridLines = False
    ws.sheet_view.zoomScale = 110
    for i, w in enumerate(larguras, start=1):
        ws.column_dimensions[L(i)].width = w
    ultima = len(larguras)
    for r in range(1, 200):
        for c in range(1, ultima + 1):
            ws.cell(r, c).fill = fill(CREME)
    return ultima


def topo(ws, ncols, titulo, frase, passos):
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=ncols)
    c = ws.cell(1, 1, titulo.upper())
    c.font = Font(bold=True, size=18, color=BRANCO)
    c.fill = fill(VERDE)
    c.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[1].height = 38
    for col in range(2, ncols + 1):
        ws.cell(1, col).fill = fill(VERDE)
    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=ncols)
    c = ws.cell(2, 1, f"{frase}   |   Dinheiro em Ordem · Vida em Método")
    c.font = Font(italic=True, size=11, color=BRANCO)
    c.alignment = Alignment(indent=1, vertical="center")
    for col in range(1, ncols + 1):
        ws.cell(2, col).fill = fill(VERDE2)
    ws.row_dimensions[2].height = 22

    r = 4
    ws.cell(r, 1, "COMO USAR").font = Font(bold=True, color=OURO, size=10)
    for i, p in enumerate(passos, start=1):
        ws.merge_cells(start_row=r + i, start_column=1, end_row=r + i, end_column=ncols)
        c = ws.cell(r + i, 1, f"{i}.  {p}")
        c.font = Font(size=11, color="1C1917")
        c.alignment = Alignment(indent=1, vertical="center")
    r = r + len(passos) + 1
    a = ws.cell(r, 1, "  você preenche")
    a.fill = fill(AMARELO)
    a.font = Font(size=9, color=CINZA)
    a.border = BORDA
    b = ws.cell(r, 2, "  calcula sozinho")
    b.fill = fill(AUTO)
    b.font = Font(size=9, color=CINZA)
    b.border = BORDA
    return r + 2


def rotulo(ws, r, c, texto, cor=CINZA, tam=9, negrito=True):
    x = ws.cell(r, c, texto)
    x.font = Font(bold=negrito, size=tam, color=cor)
    return x


def cartao(ws, r, c, titulo, valor, fmt=REAL, largura=1):
    """Cartão de resumo: título pequeno em cima, número grande embaixo."""
    if largura > 1:
        ws.merge_cells(start_row=r, start_column=c, end_row=r, end_column=c + largura - 1)
        ws.merge_cells(start_row=r + 1, start_column=c, end_row=r + 1, end_column=c + largura - 1)
    t = ws.cell(r, c, titulo.upper())
    t.font = Font(bold=True, size=9, color=CINZA)
    t.alignment = Alignment(horizontal="center")
    v = ws.cell(r + 1, c, valor)
    v.font = Font(bold=True, size=16, color=VERDE)
    v.number_format = fmt
    v.alignment = Alignment(horizontal="center", vertical="center")
    for cc in range(c, c + largura):
        ws.cell(r, cc).fill = fill(BRANCO)
        ws.cell(r + 1, cc).fill = fill(AUTO)
        ws.cell(r, cc).border = BORDA
        ws.cell(r + 1, cc).border = BORDA
    ws.row_dimensions[r + 1].height = 30
    return v


def entrada(ws, r, c, valor=None, fmt=None):
    x = ws.cell(r, c, valor)
    x.fill = fill(AMARELO)
    x.border = BORDA
    x.font = Font(bold=True, size=12, color="1C1917")
    x.alignment = Alignment(horizontal="center")
    if fmt:
        x.number_format = fmt
    return x


def tabela(ws, r, cabecalhos, linhas, tipos, exemplos=()):
    """tipos: lista com 'in' (preenche), 'auto' (fórmula) por coluna.
    Formulas em tipos como ('auto', lambda linha: '=...')."""
    for i, h in enumerate(cabecalhos, start=1):
        c = ws.cell(r, i, h)
        c.font = Font(bold=True, color=BRANCO, size=10)
        c.fill = fill(VERDE)
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = BORDA
    ws.row_dimensions[r].height = 30
    ws.freeze_panes = ws.cell(r + 1, 1)
    for k in range(linhas):
        lr = r + 1 + k
        for i, t in enumerate(tipos, start=1):
            c = ws.cell(lr, i)
            c.border = BORDA
            kind, extra = t[0], t[1] if len(t) > 1 else None
            fmt = t[2] if len(t) > 2 else None
            if kind == "in":
                c.fill = fill(AMARELO if k % 2 == 0 else "FFF9DD")
                if k < len(exemplos) and exemplos[k][i - 1] is not None:
                    c.value = exemplos[k][i - 1]
            else:
                c.fill = fill(AUTO)
                c.value = extra(lr)
                c.font = Font(color=VERDE, bold=True)
            if fmt:
                c.number_format = fmt
    return r + 1, r + linhas


def lista(ws, ref, opcoes):
    dv = DataValidation(type="list", formula1='"' + ",".join(opcoes) + '"', allow_blank=True,
                        showErrorMessage=False)
    ws.add_data_validation(dv)
    dv.add(ref)


def barra(ws, ref):
    ws.conditional_formatting.add(ref, DataBarRule(start_type="num", start_value=0, end_type="num",
                                                   end_value=1, color="22C55E"))


def grafico(ws, titulo, cats, vals, ancora, largura=16, altura=7.5, cor="166534"):
    ch = BarChart()
    ch.type = "col"
    ch.title = titulo
    ch.style = 10
    ch.legend = None
    ch.add_data(vals, titles_from_data=False)
    ch.set_categories(cats)
    ch.series[0].graphicalProperties.solidFill = cor
    ch.series[0].graphicalProperties.line.solidFill = cor
    ch.y_axis.numFmt = '"R$" #,##0'
    ch.y_axis.majorGridlines = None
    ch.width, ch.height = largura, altura
    ws.add_chart(ch, ancora)


def progresso_texto(cel_pct):
    return f'=REPT("■",ROUND(MIN(MAX({cel_pct},0),1)*20,0))&REPT("□",20-ROUND(MIN(MAX({cel_pct},0),1)*20,0))'


# ---------------------------------------------------------------- 1. Controle mensal
def controle_mensal(pasta):
    wb = Workbook()
    cats = ["Moradia", "Contas da casa", "Mercado", "Transporte", "Saúde", "Educação",
            "Alimentação fora", "Assinaturas", "Cartão de crédito", "Dívidas", "Lazer", "Filhos", "Pets", "Outros"]

    # Lançamentos
    lan = wb.active
    lan.title = "Lançamentos"
    n = base(lan, [13, 34, 11, 22, 15, 9])
    r = topo(lan, n, "Controle Financeiro Mensal",
             "Tudo o que entra e sai, num lugar só. O resumo se monta sozinho.",
             ["Anote cada dinheiro que entra ou sai: data, o que foi, e o valor.",
              "Em 'Tipo' escolha Entrada ou Saída. Em 'Categoria', escolha da lista.",
              "Abra a aba 'Resumo do mês' e escolha o mês. Pronto."])
    ex = [("2027-01-05", "Salário", "Entrada", "Salário / renda", 2800, None),
          ("2027-01-06", "Aluguel", "Saída", "Moradia", 950, None),
          ("2027-01-08", "Mercado do mês", "Saída", "Mercado", 620, None),
          ("2027-01-10", "Conta de luz", "Saída", "Contas da casa", 140, None),
          ("2027-01-15", "Bico de costura", "Entrada", "Renda extra", 300, None)]
    from datetime import date
    ex = [(date.fromisoformat(a), b, c, d, e, f) for a, b, c, d, e, f in ex]
    ini, fim = tabela(lan, r, ["Data", "O que foi", "Tipo", "Categoria", "Valor", "Mês"], 400,
                      [("in", None, DATA), ("in",), ("in",), ("in",), ("in", None, REAL),
                       ("auto", lambda x: f'=IF(A{x}="","",YEAR(A{x})*100+MONTH(A{x}))')], ex)
    lista(lan, f"C{ini}:C{fim}", ["Entrada", "Saída"])
    lista(lan, f"D{ini}:D{fim}", cats + ["Salário / renda", "Renda extra"])
    lan.conditional_formatting.add(f"A{ini}:F{fim}", FormulaRule(formula=[f'$C{ini}="Entrada"'],
                                   font=Font(color="15803D", bold=True)))

    # Resumo do mês
    res = wb.create_sheet("Resumo do mês", 0)
    n = base(res, [24, 17, 17, 17, 17, 4])
    r = topo(res, n, "Resumo do mês", "Escolha o mês e veja para onde foi o seu dinheiro.",
             ["Clique na célula amarela e escolha o mês.",
              "Os números vêm sozinhos da aba 'Lançamentos'.",
              "Olhe a maior barra do gráfico: é ali que vale cortar primeiro."])
    rotulo(res, r, 1, "MÊS:", VERDE, 11)
    m = entrada(res, r, 2, "Janeiro")
    res.merge_cells(start_row=r, start_column=2, end_row=r, end_column=3)
    lista(res, f"B{r}", MESES)
    rotulo(res, r, 4, "ANO:", VERDE, 11)
    entrada(res, r, 5, 2027)
    for k, nome in enumerate(MESES):
        res.cell(60 + k, 8, nome)
    res.column_dimensions["H"].hidden = True
    mes_num = f"MATCH($B${r},$H$60:$H$71,0)"
    res.cell(r, 6, f"=$E${r}*100+{mes_num}").font = Font(color=CREME)
    ano_cel = f"'Resumo do mês'!$E${r}"
    mn = f"$F${r}"
    rng = lambda col: f"'Lançamentos'!${col}${ini}:${col}${fim}"
    r += 2
    ent = cartao(res, r, 1, "Entrou", f'=SUMIFS({rng("E")},{rng("C")},"Entrada",{rng("F")},{mn})')
    sai = cartao(res, r, 2, "Saiu", f'=SUMIFS({rng("E")},{rng("C")},"Saída",{rng("F")},{mn})')
    sob = cartao(res, r, 3, "Sobrou", f"=A{r+1}-B{r+1}")
    cartao(res, r, 4, "Gastei da renda", f'=IFERROR(B{r+1}/A{r+1},0)', PCT, 2)
    saiu_cel = f"$B${r+1}"
    res.conditional_formatting.add(f"C{r+1}", CellIsRule(operator="lessThan", formula=["0"],
                                   font=Font(color="B91C1C", bold=True, size=16)))
    r += 3
    res.merge_cells(start_row=r, start_column=1, end_row=r, end_column=5)
    msg = res.cell(r, 1, f'=IF(B{r-2}="","",IF(C{r-2}<0,"⚠ O mês fechou no vermelho. Veja a maior categoria abaixo.",'
                         f'IF(C{r-2}=0,"Empatou. Tente separar um pouquinho no próximo mês.",'
                         f'"✔ Sobrou dinheiro! Que tal mandar uma parte para a reserva?")))')
    msg.font = Font(bold=True, size=11, color=OURO)
    r += 2
    for i, h in enumerate(["Categoria", "Quanto gastei", "% do que saiu"], start=1):
        c = res.cell(r, i, h)
        c.font = Font(bold=True, color=BRANCO)
        c.fill = fill(VERDE)
        c.border = BORDA
    c0 = r + 1
    for k, cat in enumerate(cats):
        rr = c0 + k
        a = res.cell(rr, 1, cat)
        a.border = BORDA
        a.fill = fill(BRANCO)
        b = res.cell(rr, 2, f'=SUMIFS({rng("E")},{rng("C")},"Saída",{rng("D")},A{rr},{rng("F")},{mn})')
        b.number_format = REAL
        b.fill = fill(AUTO)
        b.border = BORDA
        p = res.cell(rr, 3, f"=IFERROR(B{rr}/{saiu_cel},0)")
        p.number_format = PCT
        p.fill = fill(AUTO)
        p.border = BORDA
    barra(res, f"C{c0}:C{c0+len(cats)-1}")
    grafico(res, "Para onde foi o dinheiro", Reference(res, min_col=1, min_row=c0, max_row=c0 + len(cats) - 1),
            Reference(res, min_col=2, min_row=c0, max_row=c0 + len(cats) - 1), f"A{c0+len(cats)+2}", 18, 8)

    # Ano
    ano = wb.create_sheet("Ano inteiro", 1)
    n = base(ano, [16, 17, 17, 17, 4])
    r = topo(ano, n, "O ano inteiro", "Mês a mês: quanto entrou, quanto saiu e quanto sobrou.",
             ["Nada para preencher aqui.", "Use o ano escolhido no 'Resumo do mês'."])
    for i, h in enumerate(["Mês", "Entrou", "Saiu", "Sobrou"], start=1):
        c = ano.cell(r, i, h)
        c.font = Font(bold=True, color=BRANCO)
        c.fill = fill(VERDE)
        c.border = BORDA
    a0 = r + 1
    for k, nome in enumerate(MESES):
        rr = a0 + k
        ano.cell(rr, 1, nome).border = BORDA
        for col, tipo in ((2, "Entrada"), (3, "Saída")):
            c = ano.cell(rr, col, f'=SUMIFS({rng("E")},{rng("C")},"{tipo}",{rng("F")},{ano_cel}*100+{k+1})')
            c.number_format = REAL
            c.fill = fill(AUTO)
            c.border = BORDA
        c = ano.cell(rr, 4, f"=B{rr}-C{rr}")
        c.number_format = REAL
        c.fill = fill(AUTO)
        c.border = BORDA
        c.font = Font(bold=True, color=VERDE)
    ano.conditional_formatting.add(f"D{a0}:D{a0+11}", CellIsRule(operator="lessThan", formula=["0"],
                                   font=Font(color="B91C1C", bold=True)))
    tr = a0 + 12
    ano.cell(tr, 1, "TOTAL").font = Font(bold=True)
    for col in (2, 3, 4):
        c = ano.cell(tr, col, f"=SUM({L(col)}{a0}:{L(col)}{a0+11})")
        c.number_format = REAL
        c.font = Font(bold=True, color=VERDE)
        c.fill = fill(AUTO)
    grafico(ano, "Quanto sobrou em cada mês", Reference(ano, min_col=1, min_row=a0, max_row=a0 + 11),
            Reference(ano, min_col=4, min_row=a0, max_row=a0 + 11), f"A{tr+2}", 18, 8, "D97706")

    # Categorias explicadas
    wb.active = 0
    wb.save(pasta / "01-Controle-Financeiro-Mensal.xlsx")


# ---------------------------------------------------------------- 2. Gastos da casa
def gastos_casa(pasta):
    wb = Workbook()
    ws = wb.active
    ws.title = "Gastos da casa"
    itens = ["Aluguel / prestação", "Condomínio", "Luz", "Água", "Gás", "Internet", "Celular",
             "Mercado", "Feira / açougue / padaria", "Farmácia", "Produtos de limpeza",
             "Escola / material", "Diarista / ajuda em casa", "Pets", "Manutenção / consertos", "Outros"]
    n = base(ws, [26] + [11] * 12 + [12, 12])
    r = topo(ws, n, "Gastos da Casa",
             "Descubra quanto a sua casa custa de verdade, item por item.",
             ["No fim de cada mês, anote quanto pagou em cada item (coluna do mês).",
              "Não pagou? Deixe em branco. Tem um item diferente? Troque o nome na coluna A.",
              "A linha TOTAL e a MÉDIA se calculam sozinhas. A cor mostra o que mais pesa."])
    heads = ["Item"] + [m[:3] for m in MESES] + ["Média/mês", "No ano"]
    ini, fim = tabela(ws, r, heads, len(itens),
                      [("in",)] + [("in", None, REAL)] * 12 +
                      [("auto", lambda x: f"=IFERROR(AVERAGE(B{x}:M{x}),0)", REAL),
                       ("auto", lambda x: f"=SUM(B{x}:M{x})", REAL)],
                      [(i,) + (None,) * 14 for i in itens])
    exemplo = {"Aluguel / prestação": 950, "Luz": 140, "Água": 75, "Mercado": 620, "Internet": 100}
    for k, it in enumerate(itens):
        if it in exemplo:
            ws.cell(ini + k, 2, exemplo[it])
    t = fim + 1
    ws.cell(t, 1, "TOTAL DO MÊS").font = Font(bold=True, color=BRANCO)
    for col in range(1, 16):
        c = ws.cell(t, col)
        c.fill = fill(VERDE)
        c.border = BORDA
        if col > 1:
            c.value = f"=SUM({L(col)}{ini}:{L(col)}{fim})"
            c.number_format = REAL
            c.font = Font(bold=True, color=BRANCO)
    from openpyxl.formatting.rule import ColorScaleRule
    ws.conditional_formatting.add(f"N{ini}:N{fim}", ColorScaleRule(start_type="min", start_color="FFFFFF",
                                  end_type="max", end_color="F59E0B"))
    rr = t + 2
    cartao(ws, rr, 1, "A casa custa por mês (média)", f"=IFERROR(AVERAGE(B{t}:M{t}),0)")
    cartao(ws, rr, 2, "Item que mais pesa", f'=IFERROR(INDEX(A{ini}:A{fim},MATCH(MAX(N{ini}:N{fim}),N{ini}:N{fim},0)),"")',
           "@", 4)
    cartao(ws, rr, 6, "Gasto no ano", f"=SUM(O{ini}:O{fim})", REAL, 3)
    ch = BarChart()
    ch.type = "col"
    ch.title = "Total da casa por mês"
    ch.legend = None
    ch.add_data(Reference(ws, min_col=2, max_col=13, min_row=t), from_rows=True, titles_from_data=False)
    ch.set_categories(Reference(ws, min_col=2, max_col=13, min_row=r))
    ch.series[0].graphicalProperties.solidFill = "166534"
    ch.y_axis.numFmt = '"R$" #,##0'
    ch.y_axis.majorGridlines = None
    ch.width, ch.height = 22, 8
    ws.add_chart(ch, f"A{rr+3}")
    ws.freeze_panes = ws.cell(ini, 2)
    wb.save(pasta / "02-Gastos-da-Casa.xlsx")


# ---------------------------------------------------------------- 3. Dívidas
def dividas(pasta):
    wb = Workbook()
    ws = wb.active
    ws.title = "Minhas dívidas"
    n = base(ws, [26, 18, 15, 14, 12, 12, 13, 14])
    r = topo(ws, n, "Controle de Dívidas",
             "Todas as dívidas numa lista, e a ordem certa para pagar.",
             ["Liste cada dívida: o que é, com quem, quanto falta pagar e a parcela.",
              "Quando quitar uma, escolha 'Sim' na coluna 'Quitei?'. Ela fica verde.",
              "Siga a coluna 'Pague primeiro': comece pela nº 1 (a menor). Cada uma quitada dá fôlego para a próxima."])
    top = r
    r += 3
    ex = [("Cartão de crédito", "Banco", 1800, 300, None, None, "Não"),
          ("Empréstimo pessoal", "Financeira", 4200, 350, None, None, "Não"),
          ("Loja de móveis", "Loja", 650, 130, None, None, "Não")]
    ini, fim = tabela(ws, r, ["Dívida", "Com quem", "Quanto falta pagar", "Parcela por mês",
                              "Parcelas que faltam", "Quitei?", "Pague primeiro", "Situação"], 20,
                      [("in",), ("in",), ("in", None, REAL), ("in", None, REAL),
                       ("auto", lambda x: f'=IF(OR(C{x}="",D{x}="",D{x}=0),"",ROUNDUP(C{x}/D{x},0))', "0"),
                       ("in",),
                       ("auto", lambda x: f'=IF(OR(C{x}="",F{x}="Sim"),"",COUNTIFS($F${r+1}:$F${r+20},"<>Sim",$C${r+1}:$C${r+20},"<"&C{x})+1)'),
                       ("auto", lambda x: f'=IF(A{x}="","",IF(F{x}="Sim","✔ Quitada",IF(G{x}=1,"👉 Foque aqui","Pagando o mínimo")))')],
                      [e[:5] + (e[6],) for e in ex])
    for k, e in enumerate(ex):
        ws.cell(ini + k, 6, e[6])
        ws.cell(ini + k, 5).value = f'=IF(OR(C{ini+k}="",D{ini+k}="",D{ini+k}=0),"",ROUNDUP(C{ini+k}/D{ini+k},0))'
    lista(ws, f"F{ini}:F{fim}", ["Não", "Sim"])
    ws.conditional_formatting.add(f"A{ini}:H{fim}", FormulaRule(formula=[f'$F{ini}="Sim"'],
                                  fill=fill("BBF7D0"), font=Font(strike=True, color="15803D")))
    ws.conditional_formatting.add(f"A{ini}:H{fim}", FormulaRule(formula=[f'$G{ini}=1'],
                                  fill=fill("FDE68A"), font=Font(bold=True)))
    cartao(ws, top, 1, "Ainda devo", f'=SUMIFS(C{ini}:C{fim},F{ini}:F{fim},"<>Sim")')
    cartao(ws, top, 2, "Pago por mês", f'=SUMIFS(D{ini}:D{fim},F{ini}:F{fim},"<>Sim")')
    cartao(ws, top, 3, "Dívidas abertas", f'=COUNTIFS(A{ini}:A{fim},"<>",F{ini}:F{fim},"<>Sim")', "0")
    cartao(ws, top, 4, "Já quitei", f'=COUNTIF(F{ini}:F{fim},"Sim")', "0")
    cartao(ws, top, 5, "Progresso", f'=IFERROR(D{top+1}/(C{top+1}+D{top+1}),0)', PCT, 2)
    ws.merge_cells(start_row=fim + 2, start_column=1, end_row=fim + 2, end_column=8)
    d = ws.cell(fim + 2, 1, "Dica: pague o mínimo de todas e coloque todo dinheiro extra na dívida nº 1. "
                "Quitou? A parcela dela passa a ir para a nº 2. Isso se chama 'bola de neve'.")
    d.font = Font(italic=True, color=CINZA)
    d.alignment = Alignment(wrap_text=True)
    ws.row_dimensions[fim + 2].height = 32

    # Pagamentos
    pg = wb.create_sheet("Pagamentos feitos")
    n = base(pg, [13, 26, 15, 30])
    r = topo(pg, n, "Pagamentos feitos", "Anote cada pagamento. Ver a lista crescer motiva.",
             ["Anote a data, qual dívida e quanto pagou.",
              "Depois atualize 'Quanto falta pagar' na aba 'Minhas dívidas'."])
    i2, f2 = tabela(pg, r, ["Data", "Dívida", "Valor pago", "Observação"], 150,
                    [("in", None, DATA), ("in",), ("in", None, REAL), ("in",)])
    lista(pg, f"B{i2}:B{f2}", ["=" + f"'Minhas dívidas'!$A${ini}:$A${fim}"] if False else ["Use o nome da dívida"])
    pg.data_validations.dataValidation = []
    dv = DataValidation(type="list", formula1=f"='Minhas dívidas'!$A${ini}:$A${fim}", allow_blank=True,
                        showErrorMessage=False)
    pg.add_data_validation(dv)
    dv.add(f"B{i2}:B{f2}")
    rr = f2 + 0
    pg.cell(r - 2, 3, f"=SUM(C{i2}:C{f2})").number_format = REAL
    pg.cell(r - 2, 3).font = Font(bold=True, color=VERDE, size=13)
    pg.cell(r - 2, 2, "TOTAL JÁ PAGO →").font = Font(bold=True, color=VERDE)
    wb.save(pasta / "03-Controle-de-Dividas.xlsx")


# ---------------------------------------------------------------- 4. Cartão
def cartao_credito(pasta):
    from datetime import date
    wb = Workbook()
    ws = wb.active
    ws.title = "Meus cartões"
    n = base(ws, [13, 24, 16, 13, 9, 12, 13] + [11] * 12)
    r = topo(ws, n, "Controle do Cartão de Crédito",
             "Todos os seus cartões num lugar só. Saiba hoje quanto vem nas próximas faturas.",
             ["Na primeira tabela, escreva o nome de cada cartão, o limite e os dias de fechamento e vencimento.",
              "Cada compra: data, o que foi, em qual cartão, valor TOTAL, em quantas vezes e o mês da 1ª parcela.",
              "A planilha mostra quanto cai em cada fatura e quanto limite sobra em cada cartão."])
    rotulo(ws, r, 1, "MÊS DA PRÓXIMA FATURA:", VERDE, 11)
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=2)
    entrada(ws, r, 3, date(2027, 1, 1), "MMM/YY")
    prox = f"$C${r}"
    top = r + 2
    r = top + 3
    # tabela de cartões
    ncart = 5
    heads_c = ["Cartão", "Limite", "Fecha dia", "Vence dia", "Próxima fatura", "Já usado", "Livre", "% usado"]
    cr0 = r + 1
    rc = r + ncart + 4  # linha de cabeçalho das compras
    ci, cf = rc + 1, rc + 150
    cart_ex = [("Cartão do banco", 2500, 3, 10), ("Cartão da loja", 800, 20, 27)]
    tipos_c = [("in",), ("in", None, REAL), ("in", None, "0"), ("in", None, "0"),
               ("auto", lambda x: f'=IF(A{x}="","",SUMIF($C${ci}:$C${cf},A{x},$H${ci}:$H${cf}))', REAL),
               ("auto", lambda x: f'=IF(A{x}="","",SUMIF($C${ci}:$C${cf},A{x},$G${ci}:$G${cf}))', REAL),
               ("auto", lambda x: f'=IF(OR(A{x}="",B{x}=""),"",B{x}-F{x})', REAL),
               ("auto", lambda x: f'=IF(OR(A{x}="",B{x}="",B{x}=0),"",F{x}/B{x})', PCT)]
    a, b = tabela(ws, r, heads_c, ncart, tipos_c, [c + (None,) * 4 for c in cart_ex])
    tl = b + 1
    ws.cell(tl, 1, "TODOS").font = Font(bold=True, color=BRANCO)
    for col in range(1, 9):
        ws.cell(tl, col).fill = fill(VERDE)
    for col, f in ((2, f"=SUM(B{a}:B{b})"), (5, f"=SUM(E{a}:E{b})"), (6, f"=SUM(F{a}:F{b})"),
                   (7, f"=SUM(G{a}:G{b})"), (8, f"=IFERROR(F{tl}/B{tl},0)")):
        c = ws.cell(tl, col, f)
        c.number_format = PCT if col == 8 else REAL
        c.font = Font(bold=True, color=BRANCO)
    ws.conditional_formatting.add(f"H{a}:H{b}", CellIsRule(operator="greaterThan", formula=["0.7"],
                                  font=Font(color="B91C1C", bold=True)))
    # compras
    heads = ["Data", "O que comprei", "Cartão", "Valor total", "Vezes", "1ª parcela em", "Falta pagar"] + \
            [f"F{k+1}" for k in range(12)]
    ex = [(date(2026, 12, 10), "Geladeira", "Cartão do banco", 2400, 10, date(2027, 1, 1)),
          (date(2026, 12, 20), "Presentes de Natal", "Cartão da loja", 450, 3, date(2027, 1, 1)),
          (date(2027, 1, 3), "Farmácia", "Cartão do banco", 80, 1, date(2027, 2, 1))]
    tipos = [("in", None, DATA), ("in",), ("in",), ("in", None, REAL), ("in", None, "0"), ("in", None, "MMM/YY"),
             ("auto", lambda x: f'=IF(D{x}="","",SUM(H{x}:S{x}))', REAL)]
    for k in range(12):
        m = f"{L(8 + k)}${rc}"
        tipos.append(("auto", (lambda m: lambda x: (
            f'=IF(OR(D{x}="",E{x}="",F{x}=""),"",IF(AND((YEAR({m})-YEAR(F{x}))*12+MONTH({m})-MONTH(F{x})>=0,'
            f'(YEAR({m})-YEAR(F{x}))*12+MONTH({m})-MONTH(F{x})<E{x}),D{x}/E{x},""))'))(m), REAL))
    rotulo(ws, rc - 1, 1, "MINHAS COMPRAS NO CARTÃO", VERDE, 11)
    ini, fim = tabela(ws, rc, heads, 150, tipos, [e + (None,) * 13 for e in ex])
    assert (ini, fim) == (ci, cf)
    dv = DataValidation(type="list", formula1=f"=$A${a}:$A${b}", allow_blank=True, showErrorMessage=False)
    ws.add_data_validation(dv)
    dv.add(f"C{ini}:C{fim}")
    for k in range(12):
        c = ws.cell(rc, 8 + k, f"=EDATE({prox},{k})")
        c.number_format = "MMM/YY"
    tr = fim + 1
    ws.cell(tr, 6, "FATURA →").font = Font(bold=True, color=BRANCO)
    for col in range(1, 20):
        ws.cell(tr, col).fill = fill(VERDE)
        if col >= 7:
            c = ws.cell(tr, col, f"=SUM({L(col)}{ini}:{L(col)}{fim})")
            c.number_format = REAL
            c.font = Font(bold=True, color=BRANCO)
    cartao(ws, top, 1, "Próxima fatura (todos)", f"=E{tl}", REAL, 2)
    cartao(ws, top, 3, "Limite já usado", f"=F{tl}", REAL, 2)
    cartao(ws, top, 5, "Ainda livre", f"=G{tl}", REAL, 2)
    cartao(ws, top, 7, "% do limite", f"=H{tl}", PCT, 2)
    ws.conditional_formatting.add(f"G{top+1}", CellIsRule(operator="greaterThan", formula=["0.7"],
                                  font=Font(color="B91C1C", bold=True, size=16)))
    ws.merge_cells(start_row=top + 1, start_column=9, end_row=top + 1, end_column=19)
    ws.cell(top + 1, 9, f'=IF(G{top+1}>0.7,"⚠ Mais de 70% do limite comprometido. Segure as compras.",'
                        f'"✔ Limite sob controle.")').font = Font(bold=True, color=OURO, size=11)
    ws.freeze_panes = None
    wb.save(pasta / "04-Cartao-de-Credito.xlsx")


# ---------------------------------------------------------------- 5. Veículo
def veiculo(pasta):
    from datetime import date
    wb = Workbook()
    ws = wb.active
    ws.title = "Abastecimentos"
    n = base(ws, [13, 12, 11, 13, 12, 12])
    r = topo(ws, n, "Controle do Veículo",
             "Quanto o carro (ou a moto) custa de verdade, e quando fazer a manutenção.",
             ["Sempre que abastecer: data, km do painel, litros e valor pago.",
              "Na aba 'Manutenção', anote trocas de óleo, pneus, revisões e quando fazer a próxima.",
              "A aba 'Resumo' mostra o gasto do ano e o custo por km."])
    ex = [(date(2027, 1, 3), 45200, 30, 180), (date(2027, 1, 14), 45560, 28, 168),
          (date(2027, 1, 26), 45910, 27, 165)]
    ini, fim = tabela(ws, r, ["Data", "Km no painel", "Litros", "Valor pago", "Km rodados", "Km por litro"], 200,
                      [("in", None, DATA), ("in", None, "#,##0"), ("in", None, "0.0"), ("in", None, REAL),
                       ("auto", lambda x: f'=IF(OR(B{x}="",B{x-1}="",ISTEXT(B{x-1})),"",B{x}-B{x-1})', "#,##0"),
                       ("auto", lambda x: f'=IF(OR(E{x}="",C{x}=""),"",E{x}/C{x})', "0.0")],
                      [e + (None, None) for e in ex])
    mt = wb.create_sheet("Manutenção")
    n = base(mt, [13, 28, 12, 13, 15, 18])
    r2 = topo(mt, n, "Manutenção", "Para não esquecer a próxima troca de óleo nem a revisão.",
              ["Anote o serviço, o km do painel e quanto pagou.",
               "Em 'Próxima em (km)' coloque quando fazer de novo (ex.: óleo a cada 5.000 km)."])
    i2, f2 = tabela(mt, r2, ["Data", "Serviço", "Km no painel", "Valor", "Próxima em (km)", "Situação"], 100,
                    [("in", None, DATA), ("in",), ("in", None, "#,##0"), ("in", None, REAL), ("in", None, "#,##0"),
                     ("auto", lambda x: f'=IF(E{x}="","",IF(MAX(Abastecimentos!$B${ini}:$B${fim})>=E{x},"⚠ Já passou",'
                                         f'"Faltam "&TEXT(E{x}-MAX(Abastecimentos!$B${ini}:$B${fim}),"#,##0")&" km"))')],
                    [(date(2026, 12, 1), "Troca de óleo", 44000, 220, 49000, None)])
    lista(mt, f"B{i2}:B{f2}", ["Troca de óleo", "Pneus", "Revisão", "Freios", "Bateria", "Alinhamento", "Lavagem", "Outro"])
    rs = wb.create_sheet("Resumo", 0)
    n = base(rs, [24, 16, 16, 16, 4])
    r3 = topo(rs, n, "Resumo do veículo", "Os custos fixos do ano e o que você gastou rodando.",
              ["Preencha só as caixas amarelas com os custos do ano.",
               "O resto vem sozinho das outras abas."])
    fixos = ["IPVA", "Licenciamento", "Seguro", "Estacionamento / garagem (ano)", "Multas"]
    for k, f in enumerate(fixos):
        rotulo(rs, r3 + k, 1, f, "1C1917", 11, False)
        entrada(rs, r3 + k, 2, None, REAL)
    rs.cell(r3, 2).value = 1200
    rs.cell(r3 + 2, 2).value = 2400
    rr = r3 + len(fixos) + 1
    cartao(rs, rr, 1, "Combustível", f"=SUM(Abastecimentos!D{ini}:D{fim})")
    cartao(rs, rr, 2, "Manutenção", f"=SUM('Manutenção'!D{i2}:D{f2})")
    cartao(rs, rr, 3, "Custos fixos", f"=SUM(B{r3}:B{r3+len(fixos)-1})")
    cartao(rs, rr, 4, "Total", f"=SUM(A{rr+1}:C{rr+1})")
    rr += 3
    cartao(rs, rr, 1, "Km rodados", f"=IFERROR(MAX(Abastecimentos!B{ini}:B{fim})-MIN(Abastecimentos!B{ini}:B{fim}),0)", "#,##0")
    cartao(rs, rr, 2, "Custo por km", f"=IFERROR(D{rr-2}/A{rr+1},0)", '"R$" #,##0.00')
    cartao(rs, rr, 3, "Média km/litro", f'=IFERROR(AVERAGE(Abastecimentos!F{ini}:F{fim}),0)', "0.0")
    cartao(rs, rr, 4, "Custo por mês", f"=D{rr-2}/12")
    wb.active = 0
    wb.save(pasta / "05-Controle-do-Veiculo.xlsx")


# ---------------------------------------------------------------- 6. Reserva e investimentos
def reserva(pasta):
    from datetime import date
    wb = Workbook()
    ws = wb.active
    ws.title = "Reserva e investimentos"
    n = base(ws, [13, 22, 16, 15, 15, 13])
    r = topo(ws, n, "Reserva e Investimentos",
             "Primeiro a reserva de emergência. Depois, o dinheiro trabalhando por você.",
             ["Em cima, diga quanto a casa custa por mês e quantos meses quer guardar (6 é um bom começo).",
              "Cada vez que guardar dinheiro: data, onde guardou e quanto.",
              "De vez em quando, atualize 'Valor hoje' olhando o app do banco. A planilha mostra quanto rendeu."])
    rotulo(ws, r, 1, "A CASA CUSTA POR MÊS:", VERDE, 10)
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=2)
    entrada(ws, r, 3, 2500, REAL)
    rotulo(ws, r, 4, "MESES DE RESERVA:", VERDE, 10)
    entrada(ws, r, 5, 6, "0")
    custo, meses = f"$C${r}", f"$E${r}"
    top = r + 2
    r = top + 5
    onde = ["Conta que rende 100% do CDI", "Tesouro Selic", "CDB com liquidez diária", "Poupança",
            "Tesouro IPCA+", "LCI / LCA", "Fundos imobiliários", "Ações", "ETFs", "Criptomoedas", "Outro"]
    ini, fim = tabela(ws, r, ["Data", "Onde guardei", "Valor guardado", "Valor hoje", "Rendeu", "Rendeu %"], 150,
                      [("in", None, DATA), ("in",), ("in", None, REAL), ("in", None, REAL),
                       ("auto", lambda x: f'=IF(OR(C{x}="",D{x}=""),"",D{x}-C{x})', REAL),
                       ("auto", lambda x: f'=IF(OR(C{x}="",D{x}=""),"",D{x}/C{x}-1)', "0.0%")],
                      [(date(2027, 1, 10), "Tesouro Selic", 300, 302.4), (date(2027, 2, 10), "Tesouro Selic", 300, None)])
    lista(ws, f"B{ini}:B{fim}", onde)
    cartao(ws, top, 1, "Meta da reserva", f"={custo}*{meses}", REAL, 2)
    cartao(ws, top, 3, "Já guardei", f"=SUM(C{ini}:C{fim})")
    cartao(ws, top, 4, "Vale hoje", f'=SUMPRODUCT((D{ini}:D{fim}<>"")*D{ini}:D{fim})+SUMPRODUCT((D{ini}:D{fim}="")*C{ini}:C{fim})')
    cartao(ws, top, 5, "Da meta", f"=IFERROR(D{top+1}/A{top+1},0)", PCT, 2)
    ws.merge_cells(start_row=top + 2, start_column=1, end_row=top + 2, end_column=6)
    p = ws.cell(top + 2, 1, progresso_texto(f"E{top+1}"))
    p.font = Font(size=14, color="16A34A", bold=True)
    p.alignment = Alignment(horizontal="center")
    ws.merge_cells(start_row=top + 3, start_column=1, end_row=top + 3, end_column=6)
    ws.cell(top + 3, 1, f'=IF(E{top+1}>=1,"✔ Reserva completa! Agora dá para pensar em investir para o longo prazo.",'
                        f'"Faltam "&TEXT(A{top+1}-D{top+1},"R$ #.##0")&" para a reserva ficar completa.")'
            ).font = Font(bold=True, color=OURO)
    ws.cell(top + 3, 1).alignment = Alignment(horizontal="center")
    ws.merge_cells(start_row=fim + 2, start_column=1, end_row=fim + 2, end_column=6)
    a = ws.cell(fim + 2, 1, "Reserva de emergência fica em lugar seguro e que você saca no mesmo dia. "
                "Esta planilha não é recomendação de investimento: ela só organiza o que você já decidiu.")
    a.font = Font(italic=True, size=9, color=CINZA)
    a.alignment = Alignment(wrap_text=True)
    ws.row_dimensions[fim + 2].height = 30
    wb.save(pasta / "06-Reserva-e-Investimentos.xlsx")


# ---------------------------------------------------------------- 7. Meta de economia
def meta(pasta):
    from datetime import date
    wb = Workbook()
    ws = wb.active
    ws.title = "Minha meta"
    n = base(ws, [16, 15, 15, 16, 14, 4])
    r = topo(ws, n, "Planejador de Meta",
             "Quer juntar um valor? A planilha diz quanto guardar por mês, semana e dia.",
             ["Escreva o sonho, o valor e em quantos meses quer chegar lá.",
              "A cada depósito, anote o valor na coluna 'Depositei'.",
              "Acompanhe a barra encher. Atrasou um mês? Ela recalcula quanto falta."])
    rotulo(ws, r, 1, "MEU SONHO:", VERDE, 11)
    ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=5)
    entrada(ws, r, 2, "Viagem em família")
    rotulo(ws, r + 1, 1, "VALOR (R$):", VERDE, 11)
    entrada(ws, r + 1, 2, 5000, REAL)
    rotulo(ws, r + 1, 3, "EM QUANTOS MESES:", VERDE, 10)
    ws.merge_cells(start_row=r + 1, start_column=3, end_row=r + 1, end_column=4)
    entrada(ws, r + 1, 5, 12, "0")
    rotulo(ws, r + 2, 1, "COMEÇO EM:", VERDE, 11)
    entrada(ws, r + 2, 2, date(2027, 1, 1), "MMM/YY")
    val, prazo, inicio = f"$B${r+1}", f"$E${r+1}", f"$B${r+2}"
    top = r + 4
    cartao(ws, top, 1, "Por mês", f"=IFERROR({val}/{prazo},0)")
    cartao(ws, top, 2, "Por semana", f"=IFERROR({val}/({prazo}*4.345),0)")
    cartao(ws, top, 3, "Por dia", f"=IFERROR({val}/({prazo}*30.4),0)")
    cartao(ws, top, 4, "Já juntei", "=0")
    cartao(ws, top, 5, "Da meta", f"=IFERROR(D{top+1}/{val},0)", PCT)
    ws.merge_cells(start_row=top + 2, start_column=1, end_row=top + 2, end_column=5)
    p = ws.cell(top + 2, 1, progresso_texto(f"E{top+1}"))
    p.font = Font(size=14, color="16A34A", bold=True)
    p.alignment = Alignment(horizontal="center")
    ws.merge_cells(start_row=top + 3, start_column=1, end_row=top + 3, end_column=5)
    r = top + 5
    ini, fim = tabela(ws, r, ["Mês", "Devia guardar", "Depositei", "Total juntado", "Situação"], 60,
                      [("auto", lambda x: f'=IF(ROW()-{r}>{prazo},"",EDATE({inicio},ROW()-{r}-1))', "MMM/YY"),
                       ("auto", lambda x: f'=IF(A{x}="","",{val}/{prazo})', REAL),
                       ("in", None, REAL),
                       ("auto", lambda x: f'=IF(A{x}="","",SUM(C${r+1}:C{x}))', REAL),
                       ("auto", lambda x: f'=IF(OR(A{x}="",C{x}=""),"",IF(D{x}>=B{x}*(ROW()-{r}),"✔ Em dia","Abaixo do plano"))')],
                      [(None, None, 420), (None, None, 420)])
    ws.cell(top + 1, 4).value = f"=SUM(C{ini}:C{fim})"
    ws.cell(top + 3, 1, f'=IF(D{top+1}>={val},"🎉 Meta batida! Parabéns!",'
                        f'"Faltam "&TEXT({val}-D{top+1},"R$ #.##0")&" para: "&B{top-4})').font = Font(bold=True, color=OURO)
    ws.cell(top + 3, 1).alignment = Alignment(horizontal="center")
    ws.conditional_formatting.add(f"A{ini}:E{fim}", FormulaRule(formula=[f'$A{ini}=""'], fill=fill(CREME),
                                  border=Border()))
    wb.save(pasta / "07-Planejador-de-Meta.xlsx")


if __name__ == "__main__":
    pasta = Path(sys.argv[1])
    pasta.mkdir(parents=True, exist_ok=True)
    for f in (controle_mensal, gastos_casa, dividas, cartao_credito, veiculo, reserva, meta):
        f(pasta)
        print("ok", f.__name__)
