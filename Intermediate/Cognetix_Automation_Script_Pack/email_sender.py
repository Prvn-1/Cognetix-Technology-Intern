import smtplib
from email.message import EmailMessage

def send_email(sender, password, receiver, subject, message):
    try:
        msg = EmailMessage()
        msg["From"] = sender
        msg["To"] = receiver
        msg["Subject"] = subject
        msg.set_content(message)

        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender, password)
        server.send_message(msg)
        server.quit()

        print("Email sent successfully.")

    except Exception as e:
        print("Failed to send email:", e)


def main():
    sender = input("Enter sender email: ").strip()
    password = input("Enter app password: ").strip()
    receiver = input("Enter receiver email: ").strip()
    subject = input("Enter subject: ").strip()
    message = input("Enter message: ").strip()

    send_email(sender, password, receiver, subject, message)


if __name__ == "__main__":
    main()

