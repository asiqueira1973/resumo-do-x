#!/usr/bin/env python3
"""Notícias Tech do X — edição para Kindle.

Lê a edição em Markdown (latest.md ou AAAA-MM-DD.md), diagrama como jornal
e gera um PDF no tamanho da tela do Kindle (proporção 3:4), com capa e
páginas internas diagramadas no estilo da primeira página de O Globo.

Uso:
    python kindle/jornal.py                 # usa latest.md, grava em kindle/out/
    python kindle/jornal.py 2026-12-18.md   # edição específica
"""
import html
import re
import sys
from datetime import date
from pathlib import Path

from pypdf import PdfReader, PdfWriter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import editor  # noqa: E402

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
NOME = "Notícias Tech do X"

DIAS = ["Segunda-feira", "Terça-feira", "Quarta-feira", "Quinta-feira",
        "Sexta-feira", "Sábado", "Domingo"]
MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho",
         "agosto", "setembro", "outubro", "novembro", "dezembro"]

CAB_POST = re.compile(r"^(?:\d+\.\s*)?\*\*(.+?)\*\*\s*·\s*@(\S+)\s*·\s*(.+?)\s*curtidas?\s*$")


# ---------------------------------------------------------------- leitura
def curtidas_num(txt: str) -> float:
    """'12,5 mil' -> 12500 ; '537' -> 537"""
    t = txt.strip().lower().replace(".", "").replace(",", ".")
    mult = 1
    if "mil" in t:
        mult, t = 1_000, t.replace("mil", "")
    elif "mi" in t:
        mult, t = 1_000_000, t.replace("mi", "")
    try:
        return float(t.strip()) * mult
    except ValueError:
        return 0


def ler_edicao(texto: str):
    linhas = texto.splitlines()
    titulo, intro, rodape = "", [], ""
    secoes, atual, post = [], None, None

    def fecha_post():
        nonlocal post
        if post and atual is not None:
            post["texto"] = " ".join(post["texto"]).strip()
            post["secao"] = atual["nome"]
            atual["posts"].append(post)
        post = None

    for ln in linhas:
        s = ln.strip()
        if s.startswith("# "):
            titulo = s[2:]
        elif s.startswith("## "):
            fecha_post()
            atual = {"nome": s[3:].strip(), "posts": []}
            secoes.append(atual)
        elif (m := CAB_POST.match(s)):
            fecha_post()
            post = {"autor": m[1], "handle": m[2], "curtidas": m[3] + " curtidas",
                    "peso": curtidas_num(m[3]), "texto": [], "link": ""}
        elif s.startswith("https://") and post:
            post["link"] = s
        elif s and post and post["link"]:
            rodape = s
        elif s and post:
            post["texto"].append(s)
        elif s and atual is None:
            intro.append(s)
        elif s and atual is not None and not post:
            rodape = s
    fecha_post()
    # rodapé costuma ficar colado ao último post
    if secoes and secoes[-1]["posts"]:
        ult = secoes[-1]["posts"][-1]
        if ult["link"] == "" and ult["texto"].startswith("Posts pessoais"):
            rodape = ult["texto"]
            secoes[-1]["posts"].pop()
    return titulo, " ".join(intro), secoes, rodape


_CACHE: dict = {}


def carregar(arquivo: Path):
    """Lê a edição e passa pelo editor (Claude) uma vez só por arquivo."""
    chave = str(arquivo)
    if chave not in _CACHE:
        dados = ler_edicao(arquivo.read_text(encoding="utf-8"))
        editor.editar([p for s in dados[2] for p in s["posts"]])
        _CACHE[chave] = dados
    return _CACHE[chave]


def data_da_edicao(titulo: str, arquivo: Path) -> date:
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", arquivo.name)
    if m:
        return date(int(m[1]), int(m[2]), int(m[3]))
    m = re.search(r"(\d{1,2})/(\d{1,2})", titulo)
    hoje = date.today()
    if m:
        d, mes = int(m[1]), int(m[2])
        ano = hoje.year - (1 if mes > hoje.month else 0)
        return date(ano, mes, d)
    return hoje


def numero_da_edicao(d: date) -> int:
    datas = sorted(p.stem for p in RAIZ.glob("????-??-??.md"))
    return sum(1 for x in datas if x <= d.isoformat()) or len(datas)


# ---------------------------------------------------------------- texto
EMOJI = re.compile("[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F]")
ABREV = {"dr", "dra", "sr", "sra", "prof", "eng", "vs", "etc", "eua", "st", "mr", "ms"}


def limpa(t: str) -> str:
    return re.sub(r"\s{2,}", " ", EMOJI.sub("", t)).strip()


def manchete_e_corpo(texto: str, limite=150):
    """Primeira frase vira manchete; o resto vira o corpo (sem repetir)."""
    texto = limpa(texto)
    for m in re.finditer(r"[.!?…](?=\s+[A-ZÀ-Ú\"“(]|\s*$)", texto):
        palavra = re.findall(r"(\w+)$", texto[:m.start()])
        if palavra and (palavra[0].lower() in ABREV or len(palavra[0]) == 1):
            continue
        fim = m.end()
        if fim < 25:
            continue
        if fim <= limite or len(texto) <= limite + 60:
            return texto[:fim].rstrip("."), texto[fim:].strip()
        break
    if len(texto) <= limite + 60:
        return texto.rstrip("."), ""
    # frase longa: corta num sinal de pausa ou numa palavra
    m = re.search(r"^(.{40,%d}?)[:;—]\s" % limite, texto)
    if m:
        return m[1], texto[m.end():].strip()
    corte = texto[:limite].rsplit(" ", 1)[0].rstrip(",;:—-")
    return corte + "…", "…" + texto[len(corte):].strip()


def titulo_corpo(p: dict, limite=150):
    """Manchete do editor (Claude) se houver; senão, a primeira frase do post."""
    if p.get("manchete"):
        return p["manchete"], limpa(p["texto"])
    return manchete_e_corpo(p["texto"], limite)


def e(t: str) -> str:
    return html.escape(t, quote=True)


def link_curto(url: str) -> str:
    return re.sub(r"^https?://(www\.)?", "", url).split("/status/")[0]


def corta(t: str, n: int) -> str:
    t = limpa(t)
    if len(t) <= n:
        return t
    return t[:n].rsplit(" ", 1)[0].rstrip(",;:—-") + "…"


PAGINAS: dict = {}  # id do post -> página onde ele começa (preenchido na 1ª passada)


def pagina(p) -> str:
    """Chamada "PÁGINA n" para a página interna onde está o texto completo."""
    # 1ª passada (páginas ainda desconhecidas): reserva o espaço com "PÁGINA 0",
    # para a capa medir o mesmo tamanho que terá no fim; depois, sem página, some
    n = PAGINAS.get(p["id"], 0 if not PAGINAS else None)
    return f'<span class="pg">PÁGINA {n}</span>' if n is not None else ""


def paragrafos(texto: str) -> str:
    """Posts longos viram parágrafos de ~380 caracteres; curtos, um só."""
    frases = re.split(r"(?<=[.!?])\s+(?=[A-ZÀ-Ú\"“(])", limpa(texto))
    grupos, atual = [], ""
    for f in frases:
        atual = (atual + " " + f).strip()
        if len(atual) > 380:
            grupos.append(atual)
            atual = ""
    if atual:
        grupos.append(atual)
    return "".join(f"<p>{e(g)}</p>" for g in grupos)


def artigo(p) -> str:
    tit, corpo = titulo_corpo(p)
    fina = f'<p class="fina">{e(p["linha_fina"])}</p>' if p.get("linha_fina") else ""
    link = (f'<a class="src" href="{e(p["link"])}">{e(link_curto(p["link"]))} ›</a>'
            if p["link"] else "")
    return f"""
    <article id="{p['id']}" class="art{' curto' if len(p['texto']) < 250 else ''}">
      <p class="kick"><span class="mk">§{p['id']}§</span>{e(p["autor"])}</p>
      <h3>{e(tit)}</h3>
      <p class="by">@{e(p["handle"])} · {e(p["curtidas"])}</p>
      {fina}{paragrafos(corpo) if corpo else ""}{link}
    </article>"""


# ---------------------------------------------------------------- página
# Capa: começa cheia e vai tirando conteúdo (NIVEIS) até caber numa página.
# chamadas = notas da faixa do topo; notas = notas em colunas abaixo da
# manchete; resumo = tamanho do texto de cada nota; rank = itens de "Mais curtidos".
NIVEIS = [
    {"chamadas": 3, "notas": 3, "resumo": 110, "rank": 5, "destaque": True},
    {"chamadas": 3, "notas": 3, "resumo": 90, "rank": 4, "destaque": True},
    {"chamadas": 3, "notas": 3, "resumo": 70, "rank": 3, "destaque": True},
    {"chamadas": 3, "notas": 2, "resumo": 70, "rank": 3, "destaque": True},
    {"chamadas": 2, "notas": 2, "resumo": 60, "rank": 3, "destaque": False},
]


def config_inicial(nivel: int) -> dict:
    return dict(NIVEIS[nivel])


def montar_html(arquivo: Path, cfg: dict | None = None, parte: str = "capa") -> tuple[str, date]:
    """Monta o HTML de uma parte do jornal: "capa" ou "miolo" (páginas internas).

    O miolo começa com uma página em branco, que sai na montagem final: assim a
    numeração e o cabeçalho do Chromium já começam certos na página 2."""
    cfg = cfg or config_inicial(0)
    titulo, intro, secoes, rodape = carregar(arquivo)
    d = data_da_edicao(titulo, arquivo)
    num = numero_da_edicao(d)
    data_ext = f"{DIAS[d.weekday()]}, {d.day} de {MESES[d.month - 1]} de {d.year}"
    data_curta = f"{DIAS[d.weekday()]} {d.strftime('%d.%m.%Y')}"

    todos = [(s["nome"], p) for s in secoes for p in s["posts"]]
    if not todos:
        raise SystemExit("Nenhum post encontrado na edição.")
    for i, (_, p) in enumerate(todos):
        p["id"] = f"n{i + 1}"
    total = len(todos)
    ordem = sorted(todos, key=lambda x: -x[1]["peso"])
    usados: list = []

    def proximos(n, filtro=lambda p: True):
        sel = [x for x in ordem if all(x[1] is not u for u in usados) and filtro(x[1])][:n]
        usados.extend(p for _, p in sel)
        return sel

    # manchete: o post mais curtido
    (sec_lider, lider), = proximos(1)
    tit_lider, _ = titulo_corpo(lider, limite=150)
    fina_lider = lider.get("linha_fina") or corta(titulo_corpo(lider)[1] or lider["texto"], 150)
    # bloco escuro (no lugar da foto): frase de um post com texto longo
    destaque = proximos(1, lambda p: len(p["texto"]) >= 200) if cfg["destaque"] else []
    # rodapé da capa: o post mais longo que sobrou
    restantes = [x for x in todos if all(x[1] is not u for u in usados)]
    rodape_capa = max(restantes, key=lambda x: len(x[1]["texto"])) if restantes else None
    if rodape_capa:
        usados.append(rodape_capa[1])
    chamadas = proximos(cfg["chamadas"])
    notas = proximos(cfg["notas"])
    ranking = proximos(cfg["rank"])

    def chamada(sec, p):
        tit, _ = titulo_corpo(p, limite=90)
        return (f'<div class="teaser"><p class="tk">{e(sec)}:</p>'
                f'<p class="tt">{e(corta(tit, 75))}</p>{pagina(p)}</div>')

    def nota(sec, p):
        tit, corpo = titulo_corpo(p, limite=90)
        return (f'<div class="brief"><p class="kick">{e(sec)}</p><h3>{e(corta(tit, 80))}</h3>'
                f'<p>{e(corta(corpo or p["texto"], cfg["resumo"]))}</p>{pagina(p)}</div>')

    bloco = ""
    if destaque:
        sec_d, pd = destaque[0]
        frase, _ = manchete_e_corpo(pd["texto"], limite=130)
        bloco = (f'<div class="photo"><p class="q">“{e(corta(frase, 140))}”</p>'
                 f'<p class="qa">{e(pd["autor"].upper())} · {e(sec_d)} '
                 f'{pagina(pd)}</p></div>')
    lista_rank = "".join(
        f'<li><b>{e(p["autor"])}</b><span>{e(p["curtidas"].replace(" curtidas", ""))}</span></li>'
        for _, p in ranking)
    indice = "".join(
        f'<li>{e(s["nome"])}<span>{len(s["posts"])}</span></li>' for s in secoes if s["posts"])

    feature = ""
    if rodape_capa:
        sec_f, pf = rodape_capa
        tit_f, corpo_f = titulo_corpo(pf, limite=90)
        palavras = corta(tit_f, 70).upper().split()
        meio = max(1, len(palavras) // 2)
        feature = f"""
  <div class="feature">
    <p class="fk">{e(sec_f)} · {e(pf["autor"])}</p>
    <p class="fh"><span>{e(" ".join(palavras[:meio]))}</span> {e(" ".join(palavras[meio:]))}</p>
    <p class="ft">{e(corta(pf.get("linha_fina") or corpo_f or pf["texto"], 150))} {pagina(pf)}</p>
  </div>"""

    capa = f"""
<section class="capa">
  <div class="topstrip">{"".join(chamada(s, p) for s, p in chamadas)}</div>
  <header class="mast">
    <h1 class="logo">{e(NOME.upper())}</h1>
    <p class="dateline"><b>{e(data_ext)}</b> · Edição nº {num} · {total} notas · Os perfis que eu sigo, nas últimas 24 horas</p>
  </header>
  <div class="leadrow{'' if bloco else ' sem-foto'}">
    {bloco}
    <aside class="side">
      <p class="sidek">Mais curtidos</p>
      <ol class="rank">{lista_rank}</ol>
    </aside>
  </div>
  <p class="kick big">{e(sec_lider)} · {e(lider["autor"])}</p>
  <h2 class="manchete">{e(tit_lider)}</h2>
  <p class="linhafina">{e(fina_lider)} {pagina(lider)}</p>
  <div class="briefs n{len(notas)}">
    <div class="rail"><p class="railh">Nesta edição</p><ul>{indice}</ul></div>
    {"".join(nota(s, p) for s, p in notas)}
  </div>
  {feature}
</section>"""

    miolo = []
    for s in secoes:
        if not s["posts"]:
            continue
        miolo.append(f'<div class="ih"><span class="ihl">{e(NOME.upper())}</span>'
                     f'<span class="ihd">{e(data_curta)}</span></div>'
                     f'<h2 class="sec">{e(s["nome"])}</h2><div class="cols">'
                     + "".join(artigo(p) for p in s["posts"]) + "</div>")

    # página em branco do miolo (sai na montagem): links para cada artigo, que viram
    # destinos nomeados no PDF e dizem a página de cada post (localizar_posts)
    branca = ('<div class="branca">'
              + "".join(f'<a href="#{p["id"]}">.</a>' for _, p in todos) + "</div>")
    css = (AQUI / "jornal.css").read_text(encoding="utf-8")
    doc = f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<title>{e(NOME)} · {d.strftime('%d/%m/%Y')}</title>
<meta name="author" content="{e(NOME)}">
<style>{css}</style></head>
<body>
{capa if parte == "capa" else branca}
<section class="miolo" style="{'display:none' if parte == "capa" else ''}">
  {''.join(miolo)}
  <p class="nota">{e(intro)} {e(rodape)}</p>
</section>
</body></html>"""
    return doc, d


# ---------------------------------------------------------------- PDF (Chromium)
RODAPE = """<div style="width:100%;margin:0 .18in .1in;text-align:right;font:800 6pt sans-serif">
<span class="pageNumber"></span></div>"""


MARGEM_MIOLO = {"top": "0.16in", "bottom": "0.32in", "left": "0.18in", "right": "0.18in"}


class Grafica:
    """Gera PDFs com o Chromium (Playwright), que quebra bem colunas entre páginas."""

    def __enter__(self):
        from playwright.sync_api import sync_playwright
        self._pw = sync_playwright().start()
        self._b = self._pw.chromium.launch()
        self._page = self._b.new_page()
        return self

    def __exit__(self, *a):
        self._b.close()
        self._pw.stop()

    def pdf(self, doc: str, destino: Path, data_curta: str | None = None) -> int:
        """Sem data_curta: capa (margem zero). Com: miolo (margens e número da página)."""
        tmp = AQUI / "_render.html"
        tmp.write_text(doc, encoding="utf-8")
        self._page.goto(tmp.as_uri(), wait_until="load")
        self._page.evaluate("document.fonts.ready")
        opcoes = dict(path=str(destino), width="4.5in", height="6in", print_background=True)
        if data_curta is None:
            opcoes["margin"] = {"top": "0", "bottom": "0", "left": "0", "right": "0"}
        else:
            opcoes.update(margin=MARGEM_MIOLO, display_header_footer=True,
                          header_template="<span></span>", footer_template=RODAPE)
        self._page.pdf(**opcoes)
        tmp.unlink()
        return len(PdfReader(destino).pages)


def localizar_posts(pdf: Path) -> dict:
    """Acha em que página cada post começa.

    Cada artigo do miolo tem id="nX", e a página em branco do início aponta para
    ele com <a href="#nX">; o Chromium grava isso como destino nomeado no PDF,
    com a página. Para o que faltar, procura as marcas §nX§ invisíveis no texto."""
    leitor = PdfReader(pdf)
    achados = {}
    for nome, destino in leitor.named_destinations.items():
        m = re.fullmatch(r"/?(n\d+)", str(nome))
        if m and destino.page is not None:
            achados[m[1]] = leitor.get_page_number(destino.page.get_object()) + 1
    for n, pg in enumerate(leitor.pages, start=1):
        for m in re.finditer(r"§\s*n\s*(\d+)\s*§", pg.extract_text() or "", re.I):
            achados.setdefault(f"n{m[1]}", n)
    return achados


def juntar(capa: Path, miolo: Path, destino: Path, titulo: str) -> None:
    w = PdfWriter()
    w.append(str(capa))
    w.append(str(miolo), pages=(1, len(PdfReader(miolo).pages)))  # sem a página em branco
    w.add_metadata({"/Title": titulo, "/Author": NOME})
    with open(destino, "wb") as f:
        w.write(f)


def main():
    arq = Path(sys.argv[1]) if len(sys.argv) > 1 else RAIZ / "latest.md"
    if not arq.is_absolute():
        arq = (RAIZ / arq) if (RAIZ / arq).exists() else arq.resolve()
    saida = AQUI / "out"
    saida.mkdir(exist_ok=True)
    capa_pdf, miolo_pdf = saida / "_capa.pdf", saida / "_miolo.pdf"

    with Grafica() as g:
        # 1) a capa precisa caber numa página: tira conteúdo, nível a nível, até caber
        for nivel in range(len(NIVEIS)):
            cfg = config_inicial(nivel)
            capa, d = montar_html(arq, cfg, "capa")
            if g.pdf(capa, capa_pdf) == 1:
                break
        print(f"[capa] {cfg}", file=sys.stderr)
        data_curta = f"{DIAS[d.weekday()]} {d.strftime('%d.%m.%Y')}"
        # 2) o miolo diz em que página cada post começa; 3) a capa sai com esses números
        miolo, _ = montar_html(arq, cfg, "miolo")
        g.pdf(miolo, miolo_pdf, data_curta)
        PAGINAS.update(localizar_posts(miolo_pdf))
        capa, _ = montar_html(arq, cfg, "capa")
        # se o número real da página deixar a capa maior que uma página, tira mais um nível
        while g.pdf(capa, capa_pdf) > 1 and nivel + 1 < len(NIVEIS):
            nivel += 1
            cfg = config_inicial(nivel)
            capa, _ = montar_html(arq, cfg, "capa")
            print(f"[capa] reduzida para {cfg}", file=sys.stderr)
    nome = f"Noticias-Tech-do-X-{d.isoformat()}"
    (saida / f"{nome}.html").write_text(capa + miolo, encoding="utf-8")
    juntar(capa_pdf, miolo_pdf, saida / f"{nome}.pdf", f"{NOME} · {d.strftime('%d/%m/%Y')}")
    capa_pdf.unlink()
    miolo_pdf.unlink()
    print(saida / f"{nome}.pdf")


if __name__ == "__main__":
    main()
