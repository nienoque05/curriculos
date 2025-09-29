import smtplib
import ssl
import csv
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email.mime.text import MIMEText
from email.utils import formataddr
from email import encoders
import config

def carregar_emails(arquivo_csv):
    emails = []
    with open(arquivo_csv, newline='', encoding='utf-8') as csvfile:
        reader = csv.reader(csvfile)
        for row in reader:
            if row:  # ignora linhas vazias
                emails.append(row[0].strip())
    return emails

def enviar_emails():
    destinatarios = carregar_emails("emails.csv")

    context = ssl.create_default_context()
    with smtplib.SMTP_SSL(config.SMTP_SERVER, config.SMTP_PORT, context=context) as server:
        server.login(config.EMAIL_REMETENTE, config.SENHA)

        for destinatario in destinatarios:
            msg = MIMEMultipart()
            msg["From"] = formataddr((config.NOME_REMETENTE, config.EMAIL_REMETENTE))
            msg["To"] = destinatario
            msg["Subject"] = config.ASSUNTO_EMAIL

            # corpo do email
            msg.attach(MIMEText(config.MENSAGEM_CORPO, "plain"))

            # anexo
            with open(config.ANEXO, "rb") as f:
                parte = MIMEBase("application", "octet-stream")
                parte.set_payload(f.read())
            encoders.encode_base64(parte)
            parte.add_header("Content-Disposition", f"attachment; filename={config.ANEXO}")
            msg.attach(parte)

            # envio (aqui usamos o destinatário)
            server.sendmail(config.EMAIL_REMETENTE, destinatario, msg.as_string())
            print(f"✅ Email enviado para {destinatario}")

if __name__ == "__main__":
    enviar_emails()
