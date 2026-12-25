# Resumo do X

Contingência do resumo diário de tecnologia do X (Notícias de Tech do X).

- `latest.md` → sempre a edição do dia (atualizada pela automação)
- Arquivos `YYYY-MM-DD.md` → histórico

URL pública fixa para o Claude:
https://raw.githubusercontent.com/asiqueira1973/resumo-do-x/main/latest.md

## Edição para o Kindle

`kindle/jornal.py` transforma a edição em um jornal em PDF no tamanho da tela do Kindle,
e `.github/workflows/kindle.yml` envia o PDF para o e-mail do Kindle sempre que o
`latest.md` é atualizado (de segunda a sexta). Secrets necessários: `GMAIL_USER`,
`GMAIL_APP_PASSWORD` e `KINDLE_EMAIL`. Opcional: `ANTHROPIC_API_KEY`, para o Claude reescrever
as manchetes e traduzir posts em inglês (`kindle/editor.py`); sem ela, a manchete é a primeira frase do post. Para testar à mão: aba Actions → "Edição para o Kindle" → Run workflow.

O jornal é diagramado no estilo da primeira página de O Globo: a capa traz a manchete, as chamadas
e um "PÁGINA n" indicando onde cada texto continua, e o miolo tem três colunas por tema. O PDF é
gerado pelo Chromium (Playwright), e as fontes ficam em `kindle/fonts`.
