import smtplib as smtp
import dotenv
import os
dotenv.load_dotenv()

EMAIL = os.getenv("EMAIL") or input("Enter your email: ")
PASSWORD = os.getenv("EMAIL_PASSWORD") or input("Enter your app password: ")

subject = ""
body = ""
recipients = []

def send_email():
    if not subject or not body or not recipients:
        print("❌ Please set subject, body, and at least one recipient.")
        return

    try:
        s = smtp.SMTP('smtp.gmail.com', 587)
        s.ehlo()
        s.starttls()
        s.login(EMAIL, PASSWORD)

        message = f"Subject: {subject}\n\n{body}"
        s.sendmail(EMAIL, recipients, message)

        print("✅ Emails sent successfully!")
        s.quit()

    except Exception as e:
        print("❌ Error:", e)


while True:
    print("\n===== EMAIL AUTOMATION MENU =====")
    print("1. Set Subject")
    print("2. Set Body")
    print("3. Add Recipient Email")
    print("4. View Recipients")
    print("5. Send Email")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        subject = input("Enter subject: ")

    elif choice == "2":
        print("Enter body (end with a single line 'END'):")
        lines = []
        while True:
            line = input()
            if line == "END":
                break
            lines.append(line)
        body = "\n".join(lines)

    elif choice == "3":
        email = input("Enter recipient email: ")
        recipients.append(email)
        print("✅ Added!")

    elif choice == "4":
        print("Recipients:")
        for r in recipients:
            print("-", r)

    elif choice == "5":
        send_email()

    elif choice == "6":
        print("Exiting...")
        break

    else:
        print("❌ Invalid choice")