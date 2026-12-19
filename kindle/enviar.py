#!/usr/bin/env python3
"""Envia o PDF da edição para o e-mail do Kindle (Send to Kindle) via Gmail SMTP.

Variáveis de ambiente: GMAIL_USER, GMAIL_APP_PASSWORD, KINDLE_EMAIL
Uso: python kindle/enviar.py caminho/do/arquivo.pdf
"""
import os
import smtplib
import sys
from email.message import EmailMessage
from pathlib import Path

pdf = Path(sys.argv[1])
msg = EmailMessage()
msg["From"] = os.environ["GMAIL_USER"]
msg["To"] = os.environ["KINDLE_EMAIL"]
msg["Subject"] = pdf.stem.replace("-", " ")
msg.set_content("Edição de hoje do Notícias Tech do X.")
msg.add_attachment(pdf.read_bytes(), maintype="application", subtype="pdf",
                   filename=pdf.name)
with smtplib.SMTP_SSL("smtp.gmail.com", 465) as s:
    s.login(os.environ["GMAIL_USER"], os.environ["GMAIL_APP_PASSWORD"])
    s.send_message(msg)
print("enviado:", pdf.name, "->", "Kindle")
