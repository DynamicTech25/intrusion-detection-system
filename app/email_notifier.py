import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# ⚠️ use app password (Gmail or SMTP provider), NOT your real password
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

SENDER_EMAIL = "dammyb36@gmail.com"
SENDER_PASSWORD = "umwe xxid daxk ankb"
RECEIVER_EMAIL = "damilolabalogun0407@gmail.com"


def send_email_alert(subject, message):
    try:
        msg = MIMEMultipart()
        msg["From"] = SENDER_EMAIL
        msg["To"] = RECEIVER_EMAIL
        msg["Subject"] = subject

        msg.attach(MIMEText(message, "plain"))

        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.send_message(msg)
        server.quit()

        print("[EMAIL ALERT SENT]")
    except Exception as e:
        print(f"[EMAIL ERROR] {e}")
