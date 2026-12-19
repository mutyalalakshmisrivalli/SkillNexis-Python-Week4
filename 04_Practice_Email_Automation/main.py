# Email Automation using smtplib
import smtplib
from email.message import EmailMessage

SENDER_EMAIL = "your_email@gmail.com"
APP_PASSWORD = "your_gmail_app_password"

def main():
    if SENDER_EMAIL == "your_email@gmail.com" or APP_PASSWORD == "your_gmail_app_password":
        print("Set your sender email and Gmail App Password in main.py first.")
        return

    recipient = input("Recipient email: ").strip()
    recipient_name = input("Recipient name: ").strip()
    subject = input("Email subject: ").strip()
    body = input("Email message: ").strip()

    message = EmailMessage()
    message["From"] = SENDER_EMAIL
    message["To"] = recipient
    message["Subject"] = subject
    message.set_content(f"Hello {recipient_name},\n\n{body}\n\nRegards")

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(SENDER_EMAIL, APP_PASSWORD)
            server.send_message(message)
        print("Email sent successfully.")
    except Exception as error:
        print("Email could not be sent:", error)

if __name__ == "__main__":
    main()
