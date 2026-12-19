"""Editor do jornal: o Claude reescreve as manchetes em estilo de jornal.

Recebe os posts da edição e devolve, para cada um, uma manchete curta,
uma linha fina e (só para posts em inglês) o texto traduzido.

Se não houver ANTHROPIC_API_KEY ou a chamada falhar, nada muda: o jornal
sai com as manchetes automáticas (primeira frase de cada post). A entrega
no Kindle nunca depende do Claude.
"""
import json
import os
import sys

MODELO = "claude-opus-5-5"

INSTRUCOES = """Você é o editor-chefe do "Notícias Tech do X", um jornal matinal \
em português do Brasil com os destaques de tecnologia publicados no X nas últimas 24 horas.

Para cada post recebido, escreva:
- "manchete": título de jornal impresso, em português, com no máximo 70 caracteres. \
Informativo e direto: diga quem fez o quê. Verbo no presente ("Anthropic lança…", \
"Mistral libera…"). Sem clickbait, sem ponto final, sem emoji, sem aspas desnecessárias. \
Não invente fatos nem números que não estejam no post. Quando o post é opinião de uma \
pessoa, deixe isso claro ("Para Boris Cherny, …", "Levie: …").
- "linha_fina": uma frase de apoio com no máximo 140 caracteres que complementa a \
manchete sem repeti-la.
- "texto_pt": se o texto do post estiver em outro idioma, a tradução fiel para o \
português; se já estiver em português, deixe vazio.

Mantenha nomes de produtos, empresas e termos técnicos consagrados como estão \
(open weights, PR, harness etc.). Responda um item para cada id recebido."""

ESQUEMA = {
    "type": "object",
    "properties": {
        "itens": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "id": {"type": "integer"},
                    "manchete": {"type": "string"},
                    "linha_fina": {"type": "string"},
                    "texto_pt": {"type": "string"},
                },
                "required": ["id", "manchete", "linha_fina", "texto_pt"],
                "additionalProperties": False,
            },
        }
    },
    "required": ["itens"],
    "additionalProperties": False,
}


def _aviso(msg: str) -> None:
    print(f"[editor] {msg}", file=sys.stderr)


def editar(posts: list[dict]) -> int:
    """Preenche manchete/linha_fina/texto_pt nos posts. Devolve quantos editou."""
    if not posts:
        return 0
    if not os.environ.get("ANTHROPIC_API_KEY"):
        _aviso("sem ANTHROPIC_API_KEY: usando manchetes automáticas")
        return 0
    try:
        import anthropic
    except ImportError:
        _aviso("pacote anthropic não instalado: usando manchetes automáticas")
        return 0

    entrada = [
        {"id": i, "secao": p["secao"], "autor": f'{p["autor"]} (@{p["handle"]})',
         "texto": p["texto"]}
        for i, p in enumerate(posts)
    ]
    client = anthropic.Anthropic()
    try:
        resp = client.beta.messages.create(
            model=MODELO,
            max_tokens=16000,
            betas=["server-side-fallback-2026-07-01"],
            fallbacks="default",
            output_config={
                "effort": "low",
                "format": {"type": "json_schema", "schema": ESQUEMA},
            },
            system=INSTRUCOES,
            messages=[{
                "role": "user",
                "content": "Posts da edição de hoje:\n\n"
                           + json.dumps(entrada, ensure_ascii=False, indent=1),
            }],
        )
    except anthropic.AuthenticationError:
        _aviso("ANTHROPIC_API_KEY inválida: usando manchetes automáticas")
        return 0
    except anthropic.RateLimitError:
        _aviso("limite de uso da API atingido: usando manchetes automáticas")
        return 0
    except anthropic.APIStatusError as e:
        _aviso(f"erro da API ({e.status_code}): {e.message}")
        return 0
    except anthropic.APIConnectionError:
        _aviso("sem conexão com a API: usando manchetes automáticas")
        return 0

    if resp.stop_reason != "end_turn":
        _aviso(f"resposta incompleta (stop_reason={resp.stop_reason}): usando manchetes automáticas")
        return 0
    texto = next((b.text for b in resp.content if b.type == "text"), "")
    try:
        itens = json.loads(texto)["itens"]
    except (json.JSONDecodeError, KeyError, TypeError):
        _aviso("resposta fora do formato: usando manchetes automáticas")
        return 0

    editados = 0
    for it in itens:
        i = it.get("id")
        if not isinstance(i, int) or not 0 <= i < len(posts):
            continue
        manchete = (it.get("manchete") or "").strip().rstrip(".")
        if not manchete or len(manchete) > 120:
            continue
        p = posts[i]
        p["manchete"] = manchete
        p["linha_fina"] = (it.get("linha_fina") or "").strip()
        if (it.get("texto_pt") or "").strip():
            p["texto"] = it["texto_pt"].strip()
        editados += 1
    u = resp.usage
    _aviso(f"{editados}/{len(posts)} manchetes reescritas por {resp.model} "
           f"({u.input_tokens} tokens de entrada, {u.output_tokens} de saída)")
    return editados
