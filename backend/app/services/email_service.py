import smtplib
from email.mime.text import MIMEText
from app.core.config import settings


def send_email_verification(to_email: str, verify_url: str) -> None:
    html = f"""
    <h3>Verify your email</h3>
    <p>Click the link below to verify:</p>
    <p><a href="{verify_url}">{verify_url}</a></p>
    """

    msg = MIMEText(html, "html", "utf-8")
    msg["Subject"] = "Verify your email"
    msg["From"] = settings.MAIL_FROM
    msg["To"] = to_email

    with smtplib.SMTP(settings.SMTP_HOST, settings.SMTP_PORT) as server:
        server.starttls()
        server.login(settings.SMTP_USERNAME, settings.SMTP_PASSWORD)
        server.send_message(msg)