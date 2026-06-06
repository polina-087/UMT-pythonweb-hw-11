import os
from fastapi_mail import FastMail, MessageSchema, ConnectionConfig, MessageType
from fastapi_mail.errors import ConnectionErrors
from pydantic import EmailStr
from dotenv import load_dotenv
import auth

load_dotenv()

conf = ConnectionConfig(
    MAIL_USERNAME=os.getenv("MAIL_USERNAME"),
    MAIL_PASSWORD=os.getenv("MAIL_PASSWORD"),
    MAIL_FROM=os.getenv("MAIL_FROM"),
    MAIL_PORT=int(os.getenv("MAIL_PORT")),
    MAIL_SERVER=os.getenv("MAIL_SERVER"),
    MAIL_FROM_NAME="Contacts API",
    MAIL_STARTTLS=False,
    MAIL_SSL_TLS=True,
    USE_CREDENTIALS=True,
    VALIDATE_CERTS=True
)

async def send_email(email: EmailStr, username: str, host: str):
    try:
        token_verification = auth.create_email_token({"sub": email})
        
        html_content = f"""
        <html>
    <body>
        <p>Hi, {username}!</p>
        <p>Thank you for registering. Please confirm your email by clicking the link below:</p>
        <p><a href="{host}verify/{token_verification}">Confirm your email address</a></p>
    </body>
</html>
        """
        
        message = MessageSchema(
subject="Email Confirmation",
            recipients=[email],
            body=html_content,
            subtype=MessageType.html
        )

        fm = FastMail(conf)
        await fm.send_message(message)
    except ConnectionErrors as err:
        print(err)