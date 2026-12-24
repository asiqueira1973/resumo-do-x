#!/usr/bin/env python3
"""Notícias Tech do X — edição para Kindle.

Lê a edição em Markdown (latest.md ou AAAA-MM-DD.md), diagrama como jornal
e gera um PDF no tamanho da tela do Kindle (proporção 3:4).

Uso:
    python kindle/jornal.py                 # usa latest.md, grava em kindle/out/
    python kindle/jornal.py 2026-12-18.md   # edição específica
"""
import html
import re
import sys
from datetime import date
from pathlib import Path

from weasyprint import HTML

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


def capitular(t: str) -> str:
    return f'<span class="cap">{e(t[:1])}</span>{e(t[1:])}' if t else ""


def chamada_vice(sec, p, curta=False) -> str:
    """Chamada de "Também hoje"; a curta leva só o chapéu e a manchete."""
    if not p:
        return ""
    tit, _ = titulo_corpo(p, limite=110)
    teto = 90 if curta else 120
    if len(tit) > teto:
        tit = tit[:teto - 5].rsplit(" ", 1)[0] + "…"
    assina = ("" if curta else
              f'<p class="assina">{e(p["autor"])} · @{e(p["handle"])} · {e(p["curtidas"])}</p>')
    return f"""
      <div class="vice{' curta' if curta else ''}">
        <p class="chapeu">Também hoje · {e(sec)}</p>
        <h3>{e(tit)}</h3>
        {assina}
      </div>"""


def link_curto(url: str) -> str:
    return re.sub(r"^https?://(www\.)?", "", url).split("/status/")[0]


def bloco_post(p, classe="post"):
    tit, corpo = titulo_corpo(p)
    corpo_html = f'<p class="corpo">{e(corpo)}</p>' if corpo else ""
    link = (f'<a class="link" href="{e(p["link"])}">{e(link_curto(p["link"]))} ›</a>'
            if p["link"] else "")
    return f"""
    <article class="{classe}">
      <h3>{e(tit)}</h3>
      <p class="assina">{e(p["autor"])} · @{e(p["handle"])} · {e(p["curtidas"])}</p>
      {corpo_html}
      {link}
    </article>"""


# ---------------------------------------------------------------- página
# Capa: primeiro aperta até caber numa página (NIVEIS), depois devolve
# conteúdo aos poucos (DEGRAUS) enquanto continuar cabendo.
# teto = tamanho máx. do texto principal; cheias/curtas = chamadas de
# "Também hoje" com e sem assinatura; rank = itens de "Mais curtidos".
NIVEIS = [(360, 2), (360, 1), (220, 1), (220, 0), (120, 0)]
DEGRAUS = [("cheias", 1, 4), ("curtas", 1, 3), ("teto", 40, 640), ("rank", 1, 8)]


def config_inicial(nivel: int) -> dict:
    teto, cheias = NIVEIS[nivel]
    return {"teto": teto, "cheias": cheias, "curtas": 0, "rank": 5}


def montar_html(arquivo: Path, cfg: dict | None = None, so_capa: bool = False) -> tuple[str, date]:
    cfg = cfg or config_inicial(0)
    titulo, intro, secoes, rodape = carregar(arquivo)
    d = data_da_edicao(titulo, arquivo)
    num = numero_da_edicao(d)
    data_ext = f"{DIAS[d.weekday()]}, {d.day} de {MESES[d.month - 1]} de {d.year}"

    todos = [(s["nome"], p) for s in secoes for p in s["posts"]]
    if not todos:
        raise SystemExit("Nenhum post encontrado na edição.")
    sec_lider, lider = max(todos, key=lambda x: x[1]["peso"])
    tit_lider, corpo_lider = titulo_corpo(lider, limite=170)
    lider_inteiro = True
    longa = len(tit_lider) > 100
    teto = cfg["teto"]
    if len(corpo_lider) > teto:
        corpo_lider = corpo_lider[:teto - 20].rsplit(" ", 1)[0].rstrip(",;:") + "… (continua na pág. 2)"
        lider_inteiro = False
    ordem = sorted(todos, key=lambda x: -x[1]["peso"])
    chamadas = ordem[1:1 + cfg["cheias"]]
    curtas = ordem[1 + cfg["cheias"]:1 + cfg["cheias"] + cfg["curtas"]]

    # coluna lateral da capa
    na_capa = [lider] + [p for _, p in chamadas + curtas]
    ranking = sorted((p for _, p in todos if all(p is not q for q in na_capa)),
                     key=lambda p: -p["peso"])[:cfg["rank"]]
    lista_rank = "".join(
        f'<li><b>{e(p["autor"])}</b><span>{e(p["curtidas"].replace(" curtidas", ""))}</span></li>'
        for p in ranking)
    indice = "".join(
        f'<li>{e(s["nome"])}<span>{len(s["posts"])}</span></li>'
        for s in secoes if s["posts"])
    total = len(todos)

    # miolo
    miolo = []
    for s in secoes:
        posts = [p for p in s["posts"]
                 if p is not lider or not lider_inteiro]
        if not posts:
            continue
        posts.sort(key=lambda p: -p["peso"])
        miolo.append(f'<h2 class="secao">{e(s["nome"])}</h2>')
        miolo.extend(bloco_post(p) for p in posts)

    link_lider = (f'<a class="link" href="{e(lider["link"])}">'
                  f'{e(link_curto(lider["link"]))} ›</a>' if lider["link"] else "")

    css = (AQUI / "jornal.css").read_text(encoding="utf-8")
    doc = f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<title>{e(NOME)} · {d.strftime('%d/%m/%Y')}</title>
<meta name="author" content="{e(NOME)}">
<style>{css}</style></head>
<body>
<section class="capa">
  <header class="cabeca">
    <div class="topo"><span>Edição matinal</span><span>Vol. I · Nº {num}</span></div>
    <h1>{e(NOME)}</h1>
    <div class="data"><span>{e(data_ext)}</span><span>{total} notas · 24 h</span></div>
  </header>

  <div class="manchete{' longa' if longa else ''}">
    <p class="chapeu">{e(sec_lider)}</p>
    <h2>{e(tit_lider)}</h2>
    {f'<p class="linha-fina">{e(lider["linha_fina"])}</p>' if lider.get("linha_fina") else ""}
  </div>

  <div class="capa-grade">
    <div class="principal">
      <p class="assina">{e(lider["autor"])} · @{e(lider["handle"])} · {e(lider["curtidas"])}</p>
      <p class="corpo">{e(corpo_lider or lider["texto"])}</p>
      {link_lider}
      {"".join(chamada_vice(sec, p) for sec, p in chamadas)}
      {"".join(chamada_vice(sec, p, curta=True) for sec, p in curtas)}
    </div>
    <aside class="lateral">
      <h4>Mais curtidos</h4>
      <ol class="rank">{lista_rank}</ol>
      <h4>Nesta edição</h4>
      <ul class="indice">{indice}</ul>
    </aside>
  </div>
</section>

<section class="miolo" style="{'display:none' if so_capa else ''}">
  {''.join(miolo)}
  <p class="fim">■</p>
  <p class="nota">{e(intro)} {e(rodape)}</p>
</section>
</body></html>"""
    return doc, d


def main():
    arq = Path(sys.argv[1]) if len(sys.argv) > 1 else RAIZ / "latest.md"
    if not arq.is_absolute():
        arq = (RAIZ / arq) if (RAIZ / arq).exists() else arq.resolve()
    def cabe(cfg):
        capa, _ = montar_html(arq, cfg, so_capa=True)
        return capa, len(HTML(string=capa, base_url=str(AQUI)).render().pages) == 1

    # 1) aperta a capa até ela caber numa página só
    for nivel in range(len(NIVEIS)):
        cfg = config_inicial(nivel)
        atual, ok = cabe(cfg)
        if ok:
            break
    # 2) preenche o espaço que sobrou, um degrau de cada vez
    melhorou = ok
    while melhorou:
        melhorou = False
        for chave, passo, maximo in DEGRAUS:
            if cfg[chave] + passo > maximo:
                continue
            teste = dict(cfg, **{chave: cfg[chave] + passo})
            capa, ok = cabe(teste)
            if ok and capa != atual:
                cfg, atual, melhorou = teste, capa, True
                break
    print(f"[capa] {cfg}", file=sys.stderr)
    doc, d = montar_html(arq, cfg)
    saida = AQUI / "out"
    saida.mkdir(exist_ok=True)
    nome = f"Noticias-Tech-do-X-{d.isoformat()}"
    (saida / f"{nome}.html").write_text(doc, encoding="utf-8")
    HTML(string=doc, base_url=str(AQUI)).write_pdf(saida / f"{nome}.pdf")
    print(saida / f"{nome}.pdf")


if __name__ == "__main__":
    main()
