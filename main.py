import random
import smtplib
from email.message import EmailMessage
from html import escape

from credentials import smtp_host, smtp_port, smtp_user, smtp_password, planilha

PARTICIPANTES = {
    "nome1": "email1@etc.com",
    "nome2": "email2@etc.com"
}

DRY_RUN = True #Caso True, não envia e-mails, apenas imprime no console. Sete para False para enviar.

def assign(names):
    shuffled = names[:] # Cria uma cópia da lista de nomes
    random.shuffle(shuffled) # Embaralha a cópia da lista de nomes
    return {giver: shuffled[(i+1) % len(shuffled)] for i, giver in enumerate(shuffled)} # Cria um dicionário que mapeia cada nome para o próximo na lista embaralhada, com o último nome mapeando para o primeiro.

def message(giver, receiver, planilha):
    msg = EmailMessage()
    msg["Subject"] = "Seu amigo secreto!"
    msg["From"] = smtp_user
    msg["To"] = PARTICIPANTES[giver]
    msg.set_content(
        f"Seu amigo secreto está pronto, {giver}! Abra o e-mail para descobrir.\n\n"
        f"Olá {giver},\n\n"
        "Está pronto para descobrir seu amigo secreto???"
        "🥁\n🥁\n🥁\n🥁\n🥁\n"
        "🥁\n🥁\n🥁\n🥁\n🥁\n"
        f"Seu amigo secreto ééééé: *{receiver}* !!!!\n\n"
        "🎅🎅Ho ho ho 🎅🎅"
        f"Aqui está a planilha de sugestões de presente: {planilha}\n\n"
        "Boas festas!"
    )#a alternativa abaixo possui html para esconder o nome do amigo secreto no snippet, o provedor de e-mail escolhe qual mandar
    msg.add_alternative(
        f"""\
        <html>
            <body>
                <div style="display:none; max-height:0; overflow:hidden; opacity:0; color:transparent;">
                    Seu amigo secreto está pronto, {escape(giver)}! Abra o e-mail para descobrir.
                    &#8204;&nbsp;&#8204;&nbsp;&#8204;&nbsp;&#8204;&nbsp;&#8204;&nbsp;
                </div>
                <p>Olá {escape(giver)},</p>
                <p>Está pronto para descobrir seu amigo secreto???</p>
                <p>🥁<br>🥁<br>🥁<br>🥁<br>🥁<br>🥁<br>🥁<br>🥁<br>🥁<br>🥁</p>
                <p>Seu amigo secreto ééééé: <strong>{escape(receiver)}</strong> !!!!</p>
                <p>🎅🎅Ho ho ho 🎅🎅</p>
                <p>Aqui está a planilha de sugestões de presente:
                    <a href="{escape(planilha, quote=True)}">{escape(planilha)}</a>
                </p>
                <p>Boas festas!</p>
            </body>
        </html>
        """,
        subtype="html",
        )
    return msg

def main():
    if len(PARTICIPANTES) < 2:
        raise SystemExit("Precisa de ao menos duas pessoas. Faça mais amigos!")

    pares = assign(list(PARTICIPANTES))

    if DRY_RUN:
        for giver in pares:
            print(f"Mandaria um e-mail para {giver} dizendo que tirou {pares[giver]}.")
        return

    if not smtp_user or not smtp_password:
        raise SystemExit("Credenciais de e-mail não configuradas. Configure smtp_user e smtp_password no arquivo credentials.py.")
    #o smtp_password é uma senha de app do gmail, não uma senha da conta.

    with smtplib.SMTP(smtp_host, smtp_port) as server:
        server.starttls()
        server.login(smtp_user, smtp_password)
        print("Conectado ao servidor SMTP. Enviando e-mails...")
        for giver, receiver in pares.items():
            server.send_message(message(giver, receiver, planilha))
    print("Todos os e-mails foram enviados com sucesso.")

if __name__ == "__main__":
    main()

    