"""Monta o HTML dos e-books e dos desafios do kit Dinheiro em Ordem.

Uso: python3 gerar_pdfs.py   (gera ../build/*.html; depois rode node imprimir.cjs)
Os textos dos e-books ficam em ../ebooks/textos/*.md (cabeçalho com titulo/subtitulo/tempo).
"""
import html
import re
from pathlib import Path

import markdown

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
BUILD = RAIZ / "build"
TEXTOS = RAIZ / "ebooks" / "textos"

FONTES = ('<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,700;9..144,900'
          '&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">')

MARCA = ('<svg viewBox="0 0 64 64" width="{w}" height="{w}"><circle cx="32" cy="32" r="29" fill="none" '
         'stroke="#f5b83d" stroke-width="4"/><rect x="18" y="34" width="7" height="13" rx="2" fill="#22c55e"/>'
         '<rect x="29" y="26" width="7" height="21" rx="2" fill="#22c55e"/><rect x="40" y="18" width="7" '
         'height="29" rx="2" fill="#f5b83d"/></svg>')

CSS_BASE = """
:root{--fundo:#071f14;--fundo2:#0d3322;--verde:#14532d;--verde2:#166534;--vivo:#22c55e;--ouro:#d99a1e;--ouro2:#f5b83d;
--creme:#fbf7ef;--tinta:#1c1917;--cinza:#57534e;--linha:#e7dfcf}
*{margin:0;padding:0;box-sizing:border-box}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font-family:Inter,sans-serif;color:var(--tinta);background:#fff}
.serif{font-family:Fraunces,Georgia,serif}
"""

CSS_EBOOK = CSS_BASE + """
@page{size:148mm 210mm;margin:16mm 14mm 18mm}
@page :first{margin:0}
body{font-size:10.6pt;line-height:1.62}
.capa{width:148mm;height:210mm;position:relative;overflow:hidden;color:var(--creme);padding:22mm 14mm 16mm;
  display:flex;flex-direction:column;page-break-after:always;
  background:radial-gradient(ellipse at 85% 12%,rgba(245,184,61,.28),transparent 55%),
  radial-gradient(ellipse at 0% 100%,rgba(34,197,94,.2),transparent 55%),linear-gradient(160deg,var(--fundo2),var(--fundo) 70%)}
.capa:before{content:"";position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.04) 1px,transparent 1px),
  linear-gradient(90deg,rgba(255,255,255,.04) 1px,transparent 1px);background-size:9mm 9mm;
  -webkit-mask-image:linear-gradient(180deg,#000,transparent 70%)}
.capa>*{position:relative}
.capa .topo{display:flex;align-items:center;gap:3mm;font-weight:800;letter-spacing:.18em;font-size:7.5pt;color:#cfe3d6}
.capa .topo b{color:var(--ouro2)}
.capa .num{margin-top:30mm;font-weight:700;letter-spacing:.4em;font-size:8pt;color:var(--ouro2)}
.capa h1{font-family:Fraunces,serif;font-weight:900;font-size:34pt;line-height:1.02;margin-top:5mm;letter-spacing:-.01em}
.capa .sub{margin-top:7mm;font-size:12pt;line-height:1.45;color:#d7e8dd;max-width:105mm}
.capa .tempo{margin-top:auto;display:inline-flex;align-self:flex-start;border:1px solid rgba(245,184,61,.7);color:var(--ouro2);
  border-radius:99px;padding:2mm 4.5mm;font-weight:700;font-size:8.5pt}
.capa .rodape{margin-top:6mm;font-size:7.5pt;color:#9fbcab;letter-spacing:.12em}
.cap{margin-top:9mm}
.cap:first-of-type{margin-top:0}
.junto{break-inside:avoid;page-break-inside:avoid}
.cap .rot{font-weight:800;font-size:7.5pt;letter-spacing:.3em;color:var(--ouro)}
h1.t{font-family:Fraunces,serif;font-weight:900;font-size:21pt;line-height:1.12;color:var(--verde);margin:2mm 0 5mm;
  padding-bottom:3mm;border-bottom:2.5px solid var(--ouro2)}
h2{font-family:Inter;font-weight:800;font-size:12pt;color:var(--verde2);margin:5mm 0 2mm}
h3{font-size:10.6pt;margin:4mm 0 1.5mm}
p{margin:0 0 3mm}
ul,ol{margin:0 0 3.5mm 5mm}
li{margin:0 0 1.4mm;padding-left:1mm}
li::marker{color:var(--ouro)}
strong{color:#0f3d22}
blockquote{margin:5mm 0 2mm;padding:3.5mm 4mm 3.5mm 4mm;background:#fff7e0;border:1.5px solid var(--ouro2);border-radius:3mm;
  page-break-inside:avoid}
blockquote p{margin:0}
blockquote strong{color:#9a5b00}
table{width:100%;border-collapse:collapse;margin:3mm 0 4mm;font-size:9pt;page-break-inside:avoid}
th{background:var(--verde);color:#fff;text-align:left;padding:1.8mm 2mm}
td{border-bottom:1px solid var(--linha);padding:1.6mm 2mm}
tr:nth-child(even) td{background:#f7f3ea}
li.check{list-style:none;margin-left:-5mm;padding-left:7mm;position:relative}
li.check:before{content:"";position:absolute;left:0;top:1.2mm;width:3.6mm;height:3.6mm;border:1.6px solid var(--verde2);border-radius:1mm}
.fim{page-break-before:always;text-align:center;padding-top:40mm}
.fim h2{font-family:Fraunces,serif;font-size:20pt;color:var(--verde)}
.fim p{color:var(--cinza);margin-top:3mm}
"""


def cabecalho(texto):
    meta = {}
    m = re.match(r"^---\n(.*?)\n---\n", texto, re.S)
    if m:
        for linha in m.group(1).splitlines():
            if ":" in linha:
                k, v = linha.split(":", 1)
                meta[k.strip()] = v.strip().strip("\"'")
        texto = texto[m.end():]
    return meta, texto


def ebook(md_path, numero, rotulo):
    meta, corpo = cabecalho(md_path.read_text(encoding="utf-8"))
    corpo = re.sub(r"^- \[ \] ", "- ☐CHK ", corpo, flags=re.M)
    partes = re.split(r"^# (.+)$", corpo, flags=re.M)
    caps = []
    n = 0
    for i in range(1, len(partes), 2):
        titulo, txt = partes[i].strip(), partes[i + 1]
        corpo_html = markdown.markdown(txt, extensions=["tables", "sane_lists"])
        corpo_html = corpo_html.replace("<li>☐CHK ", '<li class="check">')
        corpo_html = re.sub(r"(<h[23]>.*?</h[23]>\s*<(p|ul|ol)>.*?</\2>)", r'<div class="junto">\1</div>',
                            corpo_html, flags=re.S)
        rot = "" if (titulo.lower().startswith(("antes de", "dia ")) or titulo[:1].isdigit()) else f'<div class="rot">CAPÍTULO {n + 1}</div>'
        if rot:
            n += 1
        m1 = re.match(r"\s*(<(\w+)[^>]*>.*?</\2>)", corpo_html, re.S)
        primeiro, resto = (m1.group(1), corpo_html[m1.end():]) if m1 else ("", corpo_html)
        caps.append(f'<section class="cap"><div class="junto">{rot}<h1 class="t">{html.escape(titulo)}</h1>'
                    f'{primeiro}</div>{resto}</section>')
    t = html.escape(meta.get("titulo", md_path.stem))
    capa = f"""<div class="capa">
  <div class="topo">{MARCA.format(w=26)}<span>DINHEIRO <b>EM ORDEM</b></span></div>
  <div class="num">{rotulo}</div>
  <h1>{t}</h1>
  <div class="sub">{html.escape(meta.get('subtitulo', ''))}</div>
  <div class="tempo">{html.escape(meta.get('tempo', ''))}</div>
  <div class="rodape">VIDA EM MÉTODO · vidaemmetodo.com.br</div>
</div>"""
    fim = ('<section class="fim">' + MARCA.format(w=60) +
           '<h2>Um passo de cada vez.</h2><p>Volte às suas planilhas e marque o que você já fez hoje.</p>'
           '<p style="font-size:8pt;margin-top:12mm">Dinheiro em Ordem · Vida em Método<br>'
           'Material de uso pessoal. Proibida a revenda ou distribuição.</p></section>')
    return f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>{t}</title>{FONTES}
<style>{CSS_EBOOK}</style></head><body>{capa}{''.join(caps)}{fim}</body></html>""", meta


# ------------------------------------------------------------- desafios (A4 para imprimir)
CSS_A4 = CSS_BASE + """
@page{size:A4;margin:0}
.folha{width:210mm;height:297mm;padding:13mm 12mm 11mm;display:flex;flex-direction:column;page-break-after:always;overflow:hidden}
.cab{display:flex;align-items:center;justify-content:space-between;border-bottom:2.5px solid var(--ouro2);padding-bottom:4mm}
.cab .m{display:flex;gap:2.5mm;align-items:center;font-weight:800;letter-spacing:.16em;font-size:8pt;color:var(--verde)}
.cab .m b{color:var(--ouro)}
.cab .nome{font-size:8.5pt;color:var(--cinza)}
.cab .nome i{display:inline-block;width:52mm;border-bottom:1px solid #b9ae98;margin-left:2mm}
h1{font-family:Fraunces,serif;font-weight:900;color:var(--verde);font-size:30pt;line-height:1;margin-top:6mm}
h1 span{color:var(--ouro)}
.inst{font-size:10pt;color:var(--cinza);margin-top:2.5mm;line-height:1.45}
.inst b{color:var(--tinta)}
.grade{display:grid;gap:1.6mm;margin-top:5mm;flex:1}
.cx{border:1.3px solid #cdbf9f;border-radius:2mm;display:flex;align-items:center;justify-content:center;
  font-weight:800;color:var(--verde);background:#fffdf7}
.cx small{font-weight:600;font-size:.62em;margin-right:.6mm;color:var(--cinza)}
.barra{display:flex;gap:4mm;align-items:center;margin-top:5mm;font-size:9pt;color:var(--cinza)}
.barra .trilho{flex:1;height:7mm;border:1.3px solid #cdbf9f;border-radius:99px;display:flex;overflow:hidden}
.barra .trilho i{flex:1;border-right:1px dashed #e1d6bd}
.barra .trilho i:last-child{border:0}
.pe{margin-top:4mm;font-size:7.5pt;color:#9a9286;text-align:center}
.dias{display:grid;grid-template-columns:repeat(2,1fr);gap:2.2mm 4mm;margin-top:5mm;flex:1}
.dia{display:flex;gap:3mm;align-items:flex-start;border:1.2px solid #e1d6bd;border-radius:2.2mm;padding:2mm 2.6mm;background:#fffdf7}
.dia .n{flex:none;width:9mm;height:9mm;border-radius:50%;background:var(--verde);color:#fff;font-weight:800;
  display:grid;place-items:center;font-size:9pt}
.dia p{font-size:8.6pt;line-height:1.32;flex:1}
.dia .ok{flex:none;width:5mm;height:5mm;border:1.5px solid var(--verde2);border-radius:1.2mm;margin-top:1mm}
"""


def cab_a4():
    return (f'<div class="cab"><div class="m">{MARCA.format(w=22)}<span>DINHEIRO <b>EM ORDEM</b></span></div>'
            '<div class="nome">Nome:<i></i></div></div>')


def desafio_valores(titulo_html, meta_txt, valores, colunas):
    caixas = "".join(f'<div class="cx"><small>R$</small>{v}</div>' for v in valores)
    linhas = -(-len(valores) // colunas)
    fonte = "12pt" if len(valores) <= 100 else "9.5pt"
    return f"""<div class="folha">{cab_a4()}
<h1>{titulo_html}</h1>
<p class="inst">Escolha <b>qualquer valor</b> da tabela, guarde esse dinheiro (no cofrinho ou numa conta separada) e <b>risque a caixinha</b>.
Pode ser na ordem que quiser: no aperto, faça os pequenos; num mês bom, os grandes. Quando todas estiverem riscadas, você terá <b>{meta_txt}</b>.</p>
<div class="grade" style="grid-template-columns:repeat({colunas},1fr);grid-template-rows:repeat({linhas},1fr);font-size:{fonte}">{caixas}</div>
<div class="barra">Já juntei:<div class="trilho">{'<i></i>' * 10}</div>{meta_txt}</div>
<div class="pe">Dinheiro em Ordem · Vida em Método · Material de uso pessoal</div></div>"""


DESAFIO_30 = [
    "Anote tudo o que você gastou ontem, até o cafezinho.",
    "Separe todas as contas da casa num lugar só (gaveta, pasta ou foto no celular).",
    "Abra a planilha Controle Financeiro Mensal e lance o que entrou este mês.",
    "Lance os gastos fixos: aluguel, luz, água, internet, celular.",
    "Liste todas as dívidas na planilha Controle de Dívidas, sem esconder nenhuma.",
    "Olhe a fatura do cartão e marque o que foi compra por impulso.",
    "Dia sem gastar nada que não seja essencial.",
    "Cancele uma assinatura ou serviço que você quase não usa.",
    "Compare o preço de 5 itens do mercado em outro lugar ou aplicativo.",
    "Escolha um sonho e coloque no Planejador de Meta.",
    "Guarde qualquer valor hoje, mesmo R$ 5. O que importa é começar.",
    "Faça a lista de mercado antes de sair de casa e siga só ela.",
    "Converse com a família sobre o plano do mês, sem brigar.",
    "Revise a semana: quanto entrou, quanto saiu e o que dá para melhorar.",
    "Dia sem gastar nada que não seja essencial.",
    "Venda algo parado em casa (roupa, móvel, eletrônico).",
    "Ligue ou mande mensagem para negociar a dívida nº 1 da sua lista.",
    "Desligue da tomada os aparelhos em stand-by e acompanhe a conta de luz.",
    "Planeje as refeições da semana para não pedir comida fora.",
    "Defina quanto pode gastar com lazer no mês, e respeite.",
    "Revise a semana e compare com a semana anterior.",
    "Separe um envelope ou conta só para a reserva de emergência.",
    "Leia um capítulo de um dos e-books do kit.",
    "Dia sem gastar nada que não seja essencial.",
    "Pense numa forma de ganhar um extra com o que você já sabe fazer.",
    "Confira se alguma conta está vindo mais cara que o normal.",
    "Atualize a planilha Reserva e Investimentos com o que já guardou.",
    "Revise a semana: o que deu certo? O que ficou difícil?",
    "Escreva 3 decisões de dinheiro para o próximo mês.",
    "Comemore sem gastar: você chegou ao fim. Olhe o quanto mudou.",
]


def desafio_30():
    dias = "".join(f'<div class="dia"><div class="n">{i}</div><p>{html.escape(t)}</p><div class="ok"></div></div>'
                   for i, t in enumerate(DESAFIO_30, start=1))
    return f"""<div class="folha">{cab_a4()}
<h1>Desafio <span>30 dias</span></h1>
<p class="inst">Uma tarefa pequena por dia. Fez? <b>Marque o quadradinho.</b> Perdeu um dia? Sem culpa: faça no dia seguinte e continue.
Cole na geladeira, onde você vai ver todo dia.</p>
<div class="dias">{dias}</div>
<div class="pe">Dinheiro em Ordem · Vida em Método · Material de uso pessoal</div></div>"""


def pagina_a4(corpo, titulo):
    return f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>{titulo}</title>{FONTES}
<style>{CSS_A4}</style></head><body>{corpo}</body></html>"""


EBOOKS = [
    ("00-comece-aqui.md", "COMECE AQUI"),
    ("guia-desafio-30-dias.md", "DESAFIO 30 DIAS"),
    ("01-mentalidade.md", "E-BOOK 1"),
    ("02-habitos-de-patrimonio.md", "E-BOOK 2"),
    ("03-vender-sem-vergonha.md", "E-BOOK 3"),
    ("04-renda-extra-online.md", "E-BOOK 4"),
    ("05-dinheiro-e-cabeca-leve.md", "E-BOOK 5"),
    ("bonus-checklist-7-dias.md", "BÔNUS 1"),
    ("bonus-guia-sair-das-dividas.md", "BÔNUS 2"),
]

if __name__ == "__main__":
    BUILD.mkdir(exist_ok=True)
    import random
    random.seed(7)
    v5 = list(range(1, 100)) + [50]
    v10 = list(range(1, 100)) * 2 + [50, 50]
    assert sum(v5) == 5000 and len(v5) == 100 and sum(v10) == 10000 and len(v10) == 200
    random.shuffle(v5)
    random.shuffle(v10)
    (BUILD / "desafio-5-mil.html").write_text(pagina_a4(desafio_valores(
        "R$ 5 mil em <span>100 depósitos</span>", "R$ 5.000", v5, 10), "Desafio R$ 5 mil"), encoding="utf-8")
    (BUILD / "desafio-10-mil.html").write_text(pagina_a4(desafio_valores(
        "R$ 10 mil em <span>200 depósitos</span>", "R$ 10.000", v10, 10), "Desafio R$ 10 mil"), encoding="utf-8")
    (BUILD / "desafio-30-dias.html").write_text(pagina_a4(desafio_30(), "Desafio 30 dias"), encoding="utf-8")
    for nome, rot in EBOOKS:
        p = TEXTOS / nome
        if p.exists():
            doc, meta = ebook(p, nome, rot)
            (BUILD / (p.stem + ".html")).write_text(doc, encoding="utf-8")
            print("ok", nome, "-", meta.get("titulo"))
        else:
            print("falta", nome)


# ------------------------------------------------------------- planner (A4 para imprimir)
CSS_PLANNER = """
.pl h2{font-family:Inter;font-weight:800;font-size:11pt;color:var(--verde2);margin:5mm 0 2mm;letter-spacing:.04em}
.caixa{border:1.3px solid #d8cdb3;border-radius:2.5mm;background:#fffdf7;padding:3mm 3.5mm}
.lin{border-bottom:1px solid #e3d9c2;height:7.4mm}
.g2{display:grid;grid-template-columns:1fr 1fr;gap:4mm}
.g3{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm}
.ck{display:flex;align-items:center;gap:2.5mm;height:7.4mm;border-bottom:1px solid #e3d9c2}
.ck:before{content:"";width:3.8mm;height:3.8mm;border:1.5px solid var(--verde2);border-radius:1mm;flex:none}
.cal{display:grid;grid-template-columns:repeat(7,1fr);gap:1.4mm;margin-top:3mm;flex:1}
.cal div{border:1.2px solid #ddd2b8;border-radius:1.8mm;background:#fffdf7;font-size:7pt;color:#a19a8d;padding:1mm 1.5mm}
.cal .dsem{border:0;background:none;text-align:center;font-weight:800;color:var(--verde);font-size:8pt}
.semana{display:grid;grid-template-columns:repeat(2,1fr);gap:3mm;flex:1;margin-top:3mm}
.semana .d{border:1.2px solid #ddd2b8;border-radius:2.2mm;background:#fffdf7;padding:2mm 3mm;display:flex;flex-direction:column}
.semana .d b{font-size:9pt;color:var(--verde);letter-spacing:.06em}
.semana .d .lin{height:6.2mm}
.hab{width:100%;border-collapse:collapse;font-size:8.5pt;margin-top:2mm}
.hab td,.hab th{border:1px solid #ddd2b8;height:7mm;text-align:center}
.hab th{background:var(--verde);color:#fff;font-weight:700}
.hab td:first-child{text-align:left;padding-left:2mm;width:42%}
.h30{table-layout:fixed}
.h30 td,.h30 th{height:13mm;font-size:6.5pt;padding:0}
.h30 th{height:7mm}
.h30 td:first-child,.h30 th:first-child{width:28%;font-size:7.5pt}
.nota{font-size:8.5pt;color:var(--cinza);line-height:1.45}
.big-num{font-family:Fraunces,serif;font-weight:900;color:var(--ouro);font-size:40pt;line-height:1}
"""


def _linhas(n):
    return '<div class="lin"></div>' * n


def _cks(n):
    return '<div class="ck"></div>' * n


def planner():
    pe = '<div class="pe">Planner Semana em Ordem · Dinheiro em Ordem · Vida em Método · uso pessoal</div>'
    capa = f"""<div class="folha" style="justify-content:center;align-items:flex-start;padding:24mm 20mm">
{MARCA.format(w=54)}
<div style="font-weight:800;letter-spacing:.3em;font-size:9pt;color:var(--ouro);margin-top:16mm">E-BOOK 6 · PARA IMPRIMIR</div>
<h1 style="font-size:52pt;margin-top:4mm">Planner<br><span>Semana em Ordem</span></h1>
<p class="inst" style="font-size:13pt;max-width:140mm;margin-top:8mm">Um jeito simples de organizar a semana, as metas e o dinheiro
na mesma folha. Imprima quantas vezes quiser.</p>
<div class="caixa" style="margin-top:14mm;max-width:150mm"><p class="nota"><b>Como usar:</b> no domingo, preencha a página da semana
(10 minutos). Todo dia, marque o que fez. No fim do mês, faça a revisão. Use a página de metas uma vez por ano, ou quando quiser recomeçar.</p></div>
<div style="margin-top:auto"></div>{pe}</div>"""
    metas = f"""<div class="folha pl">{cab_a4()}
<h1>Minhas <span>metas</span></h1>
<p class="inst">Poucas metas, bem escritas. Uma meta boa diz <b>o quê</b>, <b>quanto</b> e <b>até quando</b>. Ex.: "Juntar R$ 3.000 de reserva até dezembro".</p>
<div class="g2" style="margin-top:4mm">
 <div><h2>DINHEIRO</h2><div class="caixa">{_linhas(5)}</div></div>
 <div><h2>CASA E FAMÍLIA</h2><div class="caixa">{_linhas(5)}</div></div>
 <div><h2>TRABALHO E RENDA</h2><div class="caixa">{_linhas(5)}</div></div>
 <div><h2>SAÚDE E EU</h2><div class="caixa">{_linhas(5)}</div></div>
</div>
<h2>A META MAIS IMPORTANTE AGORA</h2><div class="caixa">{_linhas(2)}</div>
<h2>O PRIMEIRO PASSO, ESTA SEMANA</h2><div class="caixa">{_linhas(2)}</div>
<div style="margin-top:auto"></div>{pe}</div>"""
    dsem = "".join(f'<div class="dsem">{d}</div>' for d in ["SEG", "TER", "QUA", "QUI", "SEX", "SÁB", "DOM"])
    mes = f"""<div class="folha pl">{cab_a4()}
<h1>Mês de <span style="display:inline-block;width:80mm;border-bottom:2px solid var(--ouro2)"></span></h1>
<p class="inst">Escreva o número do dia no canto de cada quadrado e anote contas a vencer, aniversários e compromissos.</p>
<div class="cal" style="grid-template-rows:7mm repeat(6,1fr)">{dsem}{'<div></div>' * 42}</div>
<div class="g3" style="margin-top:4mm">
 <div><h2>CONTAS DO MÊS</h2><div class="caixa">{_cks(4)}</div></div>
 <div><h2>META DO MÊS</h2><div class="caixa">{_linhas(4)}</div></div>
 <div><h2>NÃO ESQUECER</h2><div class="caixa">{_linhas(4)}</div></div>
</div>{pe}</div>"""
    dias = "".join(f'<div class="d"><b>{d}</b>{_linhas(4)}</div>'
                   for d in ["SEGUNDA", "TERÇA", "QUARTA", "QUINTA", "SEXTA", "SÁBADO", "DOMINGO"])
    semana = f"""<div class="folha pl">{cab_a4()}
<h1>Minha <span>semana</span> <small style="font-family:Inter;font-size:11pt;color:var(--cinza);font-weight:600">de ____/____ a ____/____</small></h1>
<div class="semana">
 <div class="d" style="background:#fff7e0;border-color:var(--ouro2)"><b>3 PRIORIDADES</b>{_cks(4)}</div>
 {dias}
</div>{pe}</div>"""
    habitos = ["Anotei os gastos do dia", "Não comprei por impulso", "Bebi água", "Me movimentei 20 min",
               "Dormi antes das 23h", "Li 10 minutos", "Guardei algum valor"]
    linhas_hab = "".join(f'<tr><td>{h}</td>' + '<td></td>' * 7 + '</tr>' for h in habitos)
    linhas_vaz = ('<tr><td></td>' + '<td></td>' * 7 + '</tr>') * 2
    dinheiro = f"""<div class="folha pl">{cab_a4()}
<h1>Hábitos e <span>dinheiro</span> da semana</h1>
<h2>HÁBITOS: MARQUE UM X NO DIA QUE CUMPRIU</h2>
<table class="hab"><tr><th>Hábito</th><th>S</th><th>T</th><th>Q</th><th>Q</th><th>S</th><th>S</th><th>D</th></tr>{linhas_hab}{linhas_vaz}</table>
<div class="g2" style="margin-top:2mm">
 <div><h2>QUANTO POSSO GASTAR NA SEMANA</h2><div class="caixa" style="height:20mm"><span class="nota">R$</span></div></div>
 <div><h2>QUANTO GASTEI</h2><div class="caixa" style="height:20mm"><span class="nota">R$</span></div></div>
</div>
<h2>GASTOS QUE FUGIRAM DO PLANO</h2><div class="caixa">{_linhas(4)}</div>
<h2>UMA COISA BOA DESTA SEMANA</h2><div class="caixa">{_linhas(2)}</div>
<div style="margin-top:auto"></div>{pe}</div>"""
    revisao = f"""<div class="folha pl">{cab_a4()}
<h1>Revisão do <span>mês</span></h1>
<p class="inst">Leve 15 minutos, com a planilha Controle Financeiro Mensal aberta. Sem culpa: a ideia é aprender com o mês.</p>
<div class="g3" style="margin-top:4mm">
 <div class="caixa" style="text-align:center"><div class="nota">ENTROU</div><div style="height:14mm"></div></div>
 <div class="caixa" style="text-align:center"><div class="nota">SAIU</div><div style="height:14mm"></div></div>
 <div class="caixa" style="text-align:center"><div class="nota">SOBROU</div><div style="height:14mm"></div></div>
</div>
<div class="g2">
 <div><h2>O QUE DEU CERTO</h2><div class="caixa">{_linhas(5)}</div></div>
 <div><h2>O QUE FICOU DIFÍCIL</h2><div class="caixa">{_linhas(5)}</div></div>
</div>
<h2>A CATEGORIA QUE MAIS PESOU, E O QUE VOU FAZER</h2><div class="caixa">{_linhas(3)}</div>
<h2>PARA O PRÓXIMO MÊS EU VOU…</h2><div class="caixa">{_cks(4)}</div>
<h2>DE 0 A 10, COMO ME SINTO COM O MEU DINHEIRO?</h2>
<div style="display:flex;gap:2mm">{''.join(f'<div class="caixa" style="flex:1;text-align:center;padding:2mm 0;font-weight:800;color:var(--verde)">{i}</div>' for i in range(11))}</div>
<div style="margin-top:auto"></div>{pe}</div>"""
    hab30 = ["Anotei todos os gastos", "Não comprei por impulso", "Guardei algum valor", "Bebi água",
             "Me movimentei 20 min", "Dormi antes das 23h", "Li 10 minutos"]
    cab_d = "".join(f"<th>{d}</th>" for d in range(1, 31))
    lin30 = "".join(f'<tr><td>{h}</td>' + '<td></td>' * 30 + '</tr>' for h in hab30)
    lin30 += ('<tr><td></td>' + '<td></td>' * 30 + '</tr>') * 3
    trinta = f"""<div class="folha pl">{cab_a4()}
<h1>30 dias de <span>hábitos</span></h1>
<p class="inst">Escolha os hábitos (pode trocar os da lista nas linhas em branco). Fez no dia? <b>Pinte o quadradinho.</b>
Não precisa fazer tudo todo dia: o objetivo é ver a corrente crescer.</p>
<table class="hab h30"><tr><th>Hábito</th>{cab_d}</tr>{lin30}</table>
<div class="g2" style="margin-top:4mm">
 <div><h2>O HÁBITO MAIS FÁCIL FOI…</h2><div class="caixa">{_linhas(2)}</div></div>
 <div><h2>O MAIS DIFÍCIL FOI…</h2><div class="caixa">{_linhas(2)}</div></div>
</div>
<div style="margin-top:auto"></div>{pe}</div>"""
    corpo = capa + metas + mes + semana + dinheiro + trinta + revisao
    return f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Planner Semana em Ordem</title>{FONTES}
<style>{CSS_A4}{CSS_PLANNER}</style></head><body>{corpo}</body></html>"""


if __name__ == "__main__":
    (BUILD / "06-planner-semana-em-ordem.html").write_text(planner(), encoding="utf-8")
    print("ok planner")
